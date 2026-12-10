"""
QuestBuilder – static class that turns the content of a quest file into a ``Quest``.

It knows nothing about files or caching (that is the QuestManager's job) and nothing about
individual quests: every typed model from ``types/`` is filled generically from its
annotations, so a new quest (or a new member of a type) needs no code.

Quest file layout (JSON)::

    {
      "extends":          "name",   # optional template (see QuestManager), deep-merged below this file
      "server":           { ... },  # progression / unlock rules, see Quest
      "questStage":       { ... },  # CQuestStageModel
      "questCurrentFloor":{ ... },  # CQuestCurrentFloorModel
      "questListEntry":   { ... }   # CQuestModel, only for quests shown in the rank quest list
    }

Keys of a model are the keys of its JSON as the client sees it ("questName", "mapEnemyGroups" ...),
read from the type's toJSON() (fallback: derived from the member name, m_szQuestName -> questName;
the exact member name works too).
Unknown keys raise an error naming the valid ones. Members that are not given keep the
default of the type. Values:
  * enum         name ("Field") or number
  * Vector3      [x, y, z]
  * string param a JSON object/array is serialised to a string (gimmick / event ``param``)
  * Timestamp    ISO string ("2020-01-01T00:00:00Z") or seconds
  * null         sets the member to None
"""
import copy
import datetime
import enum
import inspect
import json
import re
import types
from functools import lru_cache
from typing import Annotated, Any, Union, get_args, get_origin

import msgpack

from serverfiles.types.classes.CTypeImplBaseClass import CsRef, CTypeImplBaseClass, _resolve_python_class
from serverfiles.types.classes.CVector3 import CVector3
from serverfiles.types.classes.CMonsterModel import CMonsterModel
from serverfiles.types.classes.CQuestCurrentFloorModel import CQuestCurrentFloorModel
from serverfiles.types.classes.CQuestModel import CQuestModel
from serverfiles.types.classes.CQuestStageModel import CQuestStageModel
from serverfiles.types.enums.EQuestState import EQuestState

from .models import Quest

_SECTIONS = {"extends", "server", "questStage", "questCurrentFloor", "questListEntry"}
_SERVER_KEYS = {"nextQuestId", "tracked", "requires", "clearedState", "firstClearFlag",
                "onClear", "rankGroup", "requiredMonsters"}
_HUNGARIAN = re.compile(r"^m_[a-z]*(?=[A-Z])")
_WIRE_KEY = re.compile(r'"(\w+)"\s*:[^\n]*?\bself\.(m_\w+)')


@lru_cache(maxsize=None)
def _wire_keys(cls: type) -> dict:
    """{member: key of the member in the class' toJSON()} read from its source."""
    try:
        source = inspect.getsource(cls.toJSON)
    except (OSError, TypeError):
        return {}
    keys = {}
    for key, member in _WIRE_KEY.findall(source):
        keys.setdefault(member, key)
    return keys


class QuestBuilder:
    """Static helpers, never instantiated."""

    def __new__(cls, *args, **kwargs):
        raise TypeError("QuestBuilder is a static class")

    # ── quest ─────────────────────────────────────────────────────────────────
    @staticmethod
    def build(quest_id, data: dict, source: str = "") -> Quest:
        """``data`` = quest file content with templates already merged (see ``resolve``)."""
        try:
            unknown = set(data) - _SECTIONS
            if unknown:
                raise ValueError("unknown section(s) %s (valid: %s)" % (sorted(unknown), sorted(_SECTIONS)))
            server = data.get("server") or {}
            unknown = set(server) - _SERVER_KEYS
            if unknown:
                raise ValueError("server: unknown key(s) %s (valid: %s)" % (sorted(unknown), sorted(_SERVER_KEYS)))

            stage_data = dict(data.get("questStage") or {})
            if "questId" not in stage_data:
                stage_data["questId"] = quest_id or 1       # the client sends 0 for "no quest"
            floor_data = copy.deepcopy(data.get("questCurrentFloor") or {})
            for event in (floor_data.get("questEventDataSet") or {}).get("questEvents") or []:
                event.setdefault("questId", quest_id)

            stage = QuestBuilder.model(CQuestStageModel, stage_data, "questStage")
            floor = QuestBuilder.model(CQuestCurrentFloorModel, floor_data, "questCurrentFloor")
            entry = None
            if data.get("questListEntry") is not None:
                entry_data = dict(data["questListEntry"])
                entry_data.setdefault("questId", quest_id)
                entry_data.setdefault("name", stage_data.get("questName", ""))
                for key in ("episodes", "clearAction", "firstClearRewards", "clearCondition"):
                    if key in stage_data:                   # same content as the stage unless overridden
                        entry_data.setdefault(key, stage_data[key])
                entry = QuestBuilder.model(CQuestModel, entry_data, "questListEntry")

            if server.get("rankGroup") is not None and entry is None:
                raise ValueError("server.rankGroup needs a questListEntry")
            next_id = server.get("nextQuestId")
            cleared = server.get("clearedState")
            return Quest(
                quest_id=quest_id, stage=stage, floor=floor, list_entry=entry, source=source,
                next_quest_id=next_id,
                tracked=bool(server.get("tracked", next_id is not None)),
                requires=server.get("requires"),
                cleared_state=None if cleared is None else QuestBuilder._convert(EQuestState, cleared, "server.clearedState"),
                first_clear_flag=server.get("firstClearFlag"),
                on_clear=dict(server.get("onClear") or {}),
                rank_group=server.get("rankGroup"),
                required_monsters=[QuestBuilder.model(CMonsterModel, m, "server.requiredMonsters[%d]" % i)
                                   for i, m in enumerate(server.get("requiredMonsters") or [])],
            )
        except (ValueError, TypeError) as e:
            raise ValueError("quest %s%s: %s" % (quest_id, " (%s)" % source if source else "", e)) from None

    # ── templates ─────────────────────────────────────────────────────────────
    @staticmethod
    def resolve(data: dict, load_template, _seen: tuple = ()) -> dict:
        """Merge the ``extends`` chain: template first, the quest's own values win."""
        name = data.get("extends")
        if name is None or '':
            return data
        if name in _seen:
            raise ValueError("template cycle: %s" % " -> ".join(_seen + (name,)))
        base = QuestBuilder.resolve(load_template(name), load_template, _seen + (name,))
        merged = QuestBuilder.merge(base, data)
        merged.pop("extends", None)
        return merged

    @staticmethod
    def merge(base: dict, override: dict) -> dict:
        """Deep merge: objects are merged key by key, everything else (incl. lists) is replaced."""
        result = copy.deepcopy(base)
        for key, value in override.items():
            if isinstance(value, dict) and isinstance(result.get(key), dict):
                result[key] = QuestBuilder.merge(result[key], value)
            else:
                result[key] = copy.deepcopy(value)
        return result

    # ── generic typed model filling ───────────────────────────────────────────
    @staticmethod
    def json_key(member: str) -> str:
        """m_szQuestName -> questName, m_EnteringMap -> enteringMap."""
        stripped = _HUNGARIAN.sub("", member)
        return stripped[:1].lower() + stripped[1:]

    @staticmethod
    def model(cls: type, data: dict, path: str = "") -> Any:
        if not isinstance(data, dict):
            raise TypeError("%s: expected an object for %s, got %r" % (path, cls.__name__, data))
        members, wire = {}, _wire_keys(cls)
        for annotation, name in cls.fields():
            for key in (wire.get(name), QuestBuilder.json_key(name), name, name[2:]):
                if key:
                    members.setdefault(key, (annotation, name))
        obj = cls()
        for key, value in data.items():
            if key not in members:
                valid = sorted({wire.get(n) or QuestBuilder.json_key(n) for _, n in cls.fields()})
                raise ValueError("%s: unknown key %r for %s (valid: %s)" % (path, key, cls.__name__, ", ".join(valid)))
            annotation, name = members[key]
            setattr(obj, name, QuestBuilder._convert(annotation, value, "%s.%s" % (path, key)))
        return obj

    @staticmethod
    def _convert(tp: Any, value: Any, path: str) -> Any:
        if value is None:
            return None
        origin = get_origin(tp)
        if origin is Annotated:
            base, *meta = get_args(tp)
            for m in meta:
                if isinstance(m, CsRef):                      # CsType["Name"]: class resolved lazily
                    resolved = _resolve_python_class(m.name)
                    if resolved is None:
                        raise ValueError("%s: no Python class for C%s" % (path, m.name))
                    return QuestBuilder._convert(resolved, value, path)
            return QuestBuilder._convert(base, value, path)
        if origin in (Union, types.UnionType):
            args = [a for a in get_args(tp) if a is not type(None)]
            return QuestBuilder._convert(args[0], value, path)
        if origin is list:
            if not isinstance(value, list):
                raise TypeError("%s: expected a list" % path)
            (item,) = get_args(tp) or (Any,)
            return [QuestBuilder._convert(item, v, "%s[%d]" % (path, i)) for i, v in enumerate(value)]
        if origin is not None:
            return value

        if isinstance(tp, type):
            if issubclass(tp, CVector3):
                if isinstance(value, dict):
                    value = [value.get(k, 0) for k in ("x", "y", "z")]
                if not isinstance(value, (list, tuple)) or len(value) != 3:
                    raise TypeError("%s: Vector3 must be [x, y, z]" % path)
                vec = CVector3()
                vec.m_flX, vec.m_flY, vec.m_flZ = (float(v) for v in value)
                return vec
            if issubclass(tp, CTypeImplBaseClass):
                return QuestBuilder.model(tp, value, path)
            if issubclass(tp, enum.Enum):
                return QuestBuilder._enum(tp, value, path)
            if tp is msgpack.Timestamp:
                if isinstance(value, str):
                    value = datetime.datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
                return msgpack.Timestamp(seconds=int(value))
            if tp is bool:
                if not isinstance(value, bool):
                    raise TypeError("%s: expected true/false, got %r" % (path, value))
                return value
            if tp is int:
                if isinstance(value, bool) or not isinstance(value, int):
                    raise TypeError("%s: expected an integer, got %r" % (path, value))
                return value
            if tp is float:
                if isinstance(value, bool) or not isinstance(value, (int, float)):
                    raise TypeError("%s: expected a number, got %r" % (path, value))
                return float(value)
            if tp is str:
                if isinstance(value, (dict, list)):
                    return json.dumps(value)                  # param blobs are JSON strings
                if not isinstance(value, str):
                    raise TypeError("%s: expected a string, got %r" % (path, value))
                return value
        return value

    @staticmethod
    def _enum(tp: type, value: Any, path: str) -> Any:
        try:
            if isinstance(value, str):
                for candidate in (value, value + "_"):        # "None" is declared as None_
                    if candidate in tp.__members__:
                        return tp[candidate]
                raise KeyError(value)
            return tp(value)
        except (KeyError, ValueError):
            raise ValueError("%s: %r is not a %s (valid: %s)" % (
                path, value, tp.__name__, ", ".join(m.name for m in tp))) from None
