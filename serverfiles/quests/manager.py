"""
QuestManager – single entry point for everything quest related.

    quest = quest_manager.get_quest(quest_id)          # all data for a quest
    quest_manager.enter_response(quest_id, user)       # /api/quest/enter
    quest_manager.clear(...) / clear_response(...)     # /api/quest/clear
    quest_manager.rank_quest_list_response(...)        # /api/rank-quest/list
    quest_manager.complete_tutorial(...)               # /api/tutorial/complete

Endpoint handlers only parse the request and call the manager.

Quest content lives in files (``quests/data``, see data/README.md), one per quest:

    data/<questId>.json          the quest (file name = questId)
    data/_templates/<name>.json  shared parts, pulled in with  "extends": "<name>"

An id without a file falls back to the ``default`` template, so every quest id works.
Files are turned into typed models by QuestBuilder, the wire format is written by the
serializer, per-account progress (users.json ``questProgress``) is handled here.
Quests that are running (entered, not yet closed) stay in the QuestCache.
"""
import json
import os
import re
import threading
import time
from typing import Any
from dataclasses import dataclass, field

from serverfiles.types.enums.EGeneralItemType import EGeneralItemType

from ..config import QUESTS_DIR
from ..users import _lock, _load_users, _save_users, cur
from ..utils import MockApiError, log_event
from . import serializer
from .builder import QuestBuilder
from .cache import QuestCache
from .models import Quest

DEFAULT_QUEST_ID = 1            # used when a request carries no questId
DEFAULT_TEMPLATE = "default"    # template every quest id without a file falls back to
HOME_TUTORIAL_TYPE = 14         # tutorial that is run once after the first quest
_QUEST_FILE = re.compile(r"^(\d+)\.json$")
_CATALOG_REFRESH = 5.0          # seconds between directory scans

# questProgress keys (persisted in users.json)
P_CURRENT_QUEST = "currentQuestId"
P_CLEAR_REQUESTS = "clearRequests"
P_HOME_UNLOCKED = "homeUnlocked"                # quests with "requires": "homeUnlocked" open up
P_HOME_TUTORIAL_PENDING = "homeTutorialPending"
_REWARD_ATTRIBUTES = {                          # first-clear rewards that are kept per account: item type -> (progress key, userAttribute key)
    EGeneralItemType.Money: ("storyMoney", "money"),
    EGeneralItemType.CharacterExp: ("storyCharacterExp", "characterExp"),
}

@dataclass
class ClearOutcome:
    user: dict[str, Any]                        # account after the clear (fresh from users.json)
    next_quest_id: int
    rewards: list = field(default_factory=list) # first-clear rewards granted by this clear

@dataclass
class TutorialOutcome:
    user: dict[str, Any] = field(default_factory=dict)  # set when the account state was refreshed
    current_quest_id: int = 0

class QuestManager:
    def __init__(self, data_dir: str = QUESTS_DIR):
        self._dir = data_dir
        self._cache = QuestCache(self._load)
        self._active: dict = {}     # steamId -> questId currently entered (tracked quests, memory only)
        self._catalog: dict = {}    # every quest file, see _quests()
        self._catalog_key = None
        self._catalog_checked = 0.0
        self._catalog_lock = threading.Lock()

    # ── files ─────────────────────────────────────────────────────────────────
    def _read(self, path: str) -> dict[str, Any]:
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)

        except json.JSONDecodeError as e:
            raise ValueError("%s: invalid JSON (%s)" % (path, e)) from None
        
        if not isinstance(data, dict):
            raise ValueError("%s: a quest file must contain a JSON object" % path)
        
        return data

    def _template_path(self, name: str) -> str:
        if not re.fullmatch(r"[\w.-]+", str(name)):
            raise ValueError("invalid template name %r" % (name,))
        
        for candidate in (os.path.join(self._dir, "_templates", name + ".json"),
                          os.path.join(self._dir, name + ".json")):
            if os.path.isfile(candidate):
                return candidate
            
        raise ValueError("template %r not found in %s" % (name, self._dir))

    def _load(self, quest_id: int) -> tuple[Quest, list[tuple[str, int | None]]]:
        """Read + build one quest. Returns (quest, [(path, mtime_ns)]) for the cache."""
        own = os.path.join(self._dir, "%s.json" % quest_id)
        has_file = isinstance(quest_id, int) and quest_id > 0 and os.path.isfile(own)
        stamps = [(own, os.stat(own).st_mtime_ns if has_file else None)]   # a new file is noticed too

        def template(name):
            template_path = self._template_path(name)
            stamps.append((template_path, os.stat(template_path).st_mtime_ns))
            return self._read(template_path)

        # no file for this id -> the default quest
        data = self._read(own) if has_file else {"extends": DEFAULT_TEMPLATE}
        quest = QuestBuilder.build(quest_id, QuestBuilder.resolve(data, template),
                                   own if has_file else self._template_path(DEFAULT_TEMPLATE))
        return quest, stamps

    def _quests(self) -> dict[str, Quest]:
        """{questId: Quest} for every quest file (rebuilt when the folder changed)."""
        with self._catalog_lock:
            if time.monotonic() - self._catalog_checked < _CATALOG_REFRESH and self._catalog_key is not None:
                return self._catalog
            
            self._catalog_checked = time.monotonic()
            files = {}
            if not os.path.isdir(self._dir):
                return self._catalog
            
            for folder in (self._dir, os.path.join(self._dir, "_templates")):
                if os.path.isdir(folder):
                    for name in os.listdir(folder):
                        if name.endswith(".json"):
                            files[os.path.join(folder, name)] = os.stat(os.path.join(folder, name)).st_mtime_ns

            key = tuple(sorted(files.items()))
            if key != self._catalog_key:
                ids = sorted(int(m.group(1)) for name in os.listdir(self._dir)
                             if (m := _QUEST_FILE.match(name)))
                catalog = {}
                for qid in ids:
                    try:
                        catalog[qid] = self._load(qid)[0]

                    except (ValueError, OSError) as e:     # one broken file must not take the server down
                        log_event({"quest_file_error": str(e)})

                self._catalog, self._catalog_key = catalog, key

            return self._catalog

    # ── lookup ────────────────────────────────────────────────────────────────
    def get_quest(self, quest_id: int) -> Quest:
        return self._cache.get(quest_id)

    def all_quests(self) -> list[Quest]:
        """Every quest that has its own file."""
        return list(self._quests().values())

    def quest_id_from_request(self, body) -> int:
        return (body or {}).get("questId", -1) if isinstance(body, dict) else -1

    def running_quests(self) -> dict[int, int]:
        """{questId: number of players} of the quests currently held in the running cache."""
        return self._cache.running()

    def default_map(self) -> tuple:
        """(map scene id, stage type) of the default quest (home screen map info)."""
        default = self.get_quest(0)
        return default.stage.m_EnteringMap.m_iMapSceneId, default.stage.m_eStageType.value

    def required_monsters(self) -> list:
        """Monster master data needed by the quests (/api/data/load Type=19)."""
        seen, result = set(), []
        for quest in self.all_quests():
            for monster in quest.required_monsters:
                if monster.m_iMonsterId not in seen:
                    seen.add(monster.m_iMonsterId)
                    result.append(monster)

        return result

    # ── what the quest files switch on ────────────────────────────────────────
    @property
    def tracking_enabled(self) -> bool:
        """Some quest can be cleared -> accounts get a quest token and progress is stored."""
        return any(q.tracked for q in self.all_quests())

    @property
    def rank_list_enabled(self) -> bool:
        return any(q.rank_group is not None for q in self.all_quests())

    @property
    def tutorial_flow_enabled(self) -> bool:
        return any(q.on_clear.get(P_HOME_TUTORIAL_PENDING) for q in self.all_quests())

    # ── account state ─────────────────────────────────────────────────────────
    @staticmethod
    def _progress(user: dict[str, Any]) -> dict:
        return user.get("questProgress", {})

    def unlocked(self, quest: Quest, user: dict[str, Any]) -> bool:
        return quest.requires is None or bool(user and self._progress(user).get(quest.requires) is True)

    def account_attributes(self, user: dict[str, Any]) -> dict:
        """Extra userAttribute values (kept rewards) once the home was unlocked."""
        progress = self._progress(user)
        if not (self.tutorial_flow_enabled and progress.get(P_HOME_UNLOCKED) is True):
            return {}
        
        return {attr: progress.get(key, 0) for key, attr in _REWARD_ATTRIBUTES.values()}

    def home_tutorial_types(self, user: dict[str, Any]) -> list:
        """tutorialTypes the client has to run (farm/top)."""
        if self.tutorial_flow_enabled and self._progress(user).get(P_HOME_TUTORIAL_PENDING) is True:
            return [HOME_TUTORIAL_TYPE]
        
        return []

    def _rank_quests(self, user: dict[str, Any], group_id: int = -1) -> list:
        return [q for q in self.all_quests()
                if q.rank_group is not None and self.unlocked(q, user)
                and (group_id == -1 or str(q.rank_group) == str(group_id))]

    def fill_current_quest(self, model: dict, user: dict[str, Any], quest_id: int = -1) -> None:
        """Fill a UserCurrentQuestModel (quest_id None keeps the questId untouched)."""
        ranked = self._rank_quests(user, -1)
        serializer.current_quest(model, user, quest_id, ranked[0] if ranked else None)

    # ── /api/quest/enter ──────────────────────────────────────────────────────
    def quest_enter(self, quest: Quest, user: dict[str, Any]) -> dict:
        response = serializer.enter_response(quest, self._state(quest, user))
        if quest.tracked:
            if not user:
                raise MockApiError(401, "Configured quest requires an authenticated account")
            self._set_active(user, quest)

        self._cache.pin(quest, user["steamId"] if user else None)    # running until closed
        return response.toJSON()

    # ── /api/quest/clear ──────────────────────────────────────────────────────
    def quest_clear(self, user: dict[str, Any], idempotency_key: str, request_hash: str) -> ClearOutcome:
        steam_id = user["steamId"]
        with _lock:
            users = _load_users()
            u = users[steam_id]
            progress = u.setdefault("questProgress", {})
            clears = progress.setdefault(P_CLEAR_REQUESTS, {})
            previous = clears.get(idempotency_key)
            if previous is not None:                       # replay of an earlier request
                if previous["requestHash"] != request_hash:
                    raise MockApiError(409, "Idempotency key was reused with a different request")
                
                next_id = previous["nextQuestId"]
                rewards = (self.get_quest(previous["questId"]).first_clear_rewards
                           if previous.get("storyFirstClear", False) else [])
                
            else:
                active = self._active.get(steam_id)
                if active is None:
                    raise MockApiError(409, "No configured active quest to clear")
                
                quest = self.get_quest(active)
                if quest.next_quest_id is None or not self.unlocked(quest, u):
                    raise MockApiError(409, "No configured active quest to clear")
                
                next_id = quest.next_quest_id
                rewards = self._grant_first_clear(quest, progress)
                progress[P_CURRENT_QUEST] = next_id
                progress.update(quest.on_clear)
                clears[idempotency_key] = {"requestHash": request_hash, "nextQuestId": next_id}
                if rewards:
                    clears[idempotency_key].update(storyFirstClear=True, questId=quest.quest_id)

                _save_users(users)
                self._active.pop(steam_id, None)
                self._cache.release(steam_id)               # closed: the quest may leave the running cache

            return ClearOutcome(user=dict(u), next_quest_id=next_id, rewards=rewards)

    def clear_response(self, outcome: ClearOutcome) -> dict:
        progress = self._progress(outcome.user)
        response = serializer.clear_response(
            outcome.user, outcome.next_quest_id, outcome.rewards,
            {attr: progress.get(key, 0) for key, attr in _REWARD_ATTRIBUTES.values()},
        )
        self.fill_current_quest(response["questResult"]["userCurrentQuest"],
                                outcome.user, outcome.next_quest_id)
        return response

    # ── /api/rank-quest/list ──────────────────────────────────────────────────
    def rank_quest_list_response(self, user: dict[str, Any], group_id: int) -> dict:        
        if not self._rank_quests(user):
            raise MockApiError(404, "Rank quest list is not configured for this account")
        
        quests = self._rank_quests(user, group_id)
        if not quests:
            raise MockApiError(404, "Unknown rank quest group")
        
        entries = [(q, self._state(q, user)) for q in quests]
        return serializer.rank_quest_list(quests[0].group_name, entries)

    # ── /api/tutorial/complete ────────────────────────────────────────────────
    def complete_tutorial(self, user: dict[str, Any] | None, body) -> TutorialOutcome:
        if not self.tutorial_flow_enabled:
            return TutorialOutcome()
        
        if not isinstance(body, dict) or not isinstance(body.get("tutorialTypes"), list):
            raise MockApiError(400, "tutorialTypes must be an array")
        
        if HOME_TUTORIAL_TYPE not in body["tutorialTypes"]:
            return TutorialOutcome()
        
        if not user:
            raise MockApiError(401, "Tutorial completion requires an authenticated account")
        
        with _lock:
            users = _load_users()
            u = users[user["steamId"]]
            progress = u.get("questProgress", {})
            if progress.get(P_HOME_TUTORIAL_PENDING) is True:
                progress[P_HOME_TUTORIAL_PENDING] = False
                _save_users(users)

            return TutorialOutcome(user=dict(u), current_quest_id=progress.get(P_CURRENT_QUEST, 0))

    def tutorial_complete_response(self, outcome: TutorialOutcome) -> dict:
        response = serializer.tutorial_complete_response()
        if outcome.user is not None:
            self.fill_current_quest(response["userCurrentQuest"], outcome.user, outcome.current_quest_id)
            return response
        
        return response

    # ── internals ─────────────────────────────────────────────────────────────
    def _state(self, quest: Quest, user: dict[str, Any] | None) -> int:
        cleared = bool(quest.first_clear_flag and user and
                       self._progress(user).get(quest.first_clear_flag) is True)
        return quest.state_for(cleared)

    def _set_active(self, user: dict[str, Any], quest_id) -> None:
        with _lock:
            active = self._active.get(user["steamId"])
            if active is not None and active != quest_id:
                raise MockApiError(409, "Another configured quest is already active")
            
            self._active[user["steamId"]] = quest_id

    @staticmethod
    def _grant_first_clear(quest: Quest, progress: dict) -> list:
        """Apply the first-clear rewards once per account; returns the rewards granted now."""
        flag = quest.first_clear_flag
        if not flag or progress.get(flag, False):
            return []
        
        progress[flag] = True
        for reward in quest.first_clear_rewards:
            item = reward.m_ClearReward
            kept = _REWARD_ATTRIBUTES.get(item.m_eGeneralItemType)
            if kept:
                progress[kept[0]] = progress.get(kept[0], 0) + item.m_iCount

        return list(quest.first_clear_rewards)

    def is_tutorial_complete(self) -> bool:
        return self._progress(cur()).get(P_HOME_TUTORIAL_PENDING) is False

quest_manager = QuestManager()
