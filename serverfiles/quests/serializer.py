"""
Quest -> response dicts. The ONLY place that knows the wire format of quest responses.

Quest content is already held in the typed models (``Quest.stage`` / ``Quest.floor``), so
the enter response just wraps them in ``CQuestEnterResponse``. skel is only the fallback for
responses that have no (complete) typed class yet:
  * QuestOtherData            (CUserGeneralItemDataSetModel / CCurrentGoldModel are unfinished)
  * clear / tutorial / current-quest / rank-list responses
"""
from typing import Any

from .. import skel
from .models import Quest

from serverfiles.types.classes.CQuestModel import CQuestModel
from serverfiles.types.classes.CQuestEnterResponse import CQuestEnterResponse
from serverfiles.types.enums.EQuestState import EQuestState

# ── /api/quest/enter ──────────────────────────────────────────────────────────
def enter_response(quest: Quest, state: int) -> CQuestEnterResponse:
    response = CQuestEnterResponse()
    response.m_QuestStage = quest.stage
    response.m_QuestCurrentFloor = quest.floor
    # response.m_QuestOtherData = None
    response.m_QuestStage.m_eState = EQuestState(state)
    return response

# ── quest list entry (/api/rank-quest/list) ───────────────────────────────────
def rank_quest_list(title: str, entries: list) -> dict[str, Any]:
    """entries: [(Quest, state)]"""
    d = skel.default("RankQuestListResponse")
    d.update(title=title, questProgressPercentage=0.0,
             quests=[_quest_model(q, state).toJSON() for q, state in entries])
    return d

def _quest_model(quest: Quest, state: int) -> CQuestModel:
    m = quest.list_entry # CQuestModel from the quest file
    m.m_eQuestState = EQuestState(state)
    return m

# ── current quest / account ───────────────────────────────────────────────────
def current_quest(model: dict, user: dict, quest_id: int, ranked: Quest | None) -> None:
    """Fill a UserCurrentQuestModel dict; ``ranked`` (first unlocked quest of a rank group) adds the rank info."""
    model.update(userId=user["userId"])
    model.update(questId=quest_id)
    if ranked is not None:
        difficulty = ranked.list_entry.m_eDifficulty.value
        rank = skel.default("QuestRankModel")
        rank.update(difficulty=difficulty, rank=1, currentRankQuestGroupId=ranked.rank_group)
        model.update(selectedDifficulty=difficulty, ranks=[rank])

# ── /api/quest/clear ──────────────────────────────────────────────────────────
def clear_response(user: dict[str, Any], next_quest_id: int, rewards: list, kept: dict[str, Any]) -> dict[str, Any]:
    """``kept``: userAttribute values of the rewards kept per account (money, characterExp)."""
    d = skel.default("QuestClearResponse")
    d["movingPath"] = None
    d["questReward"]["characterQuestCompleteReward"] = None
    d["questReward"]["rankingQuestTargetTimeClearReward"] = None
    d["questReward"]["userGeneralItemDataSet"] = None
    if rewards:
        d["questReward"]["stageFirstClearRewards"] = [r.m_ClearReward.toJSON() for r in rewards]
        items = skel.default("UserGeneralItemDataSetModel")
        items["currentGold"] = None
        items["userAttribute"].update(
            userId=user["userId"], userAttributeId=user["userId"], name=user["name"],
            personalCode=user["personalCode"], currentPartyNo=1, **kept,
        )
        d["questReward"]["userGeneralItemDataSet"] = items
    d["questResult"]["rankingQuestClearResult"] = None
    d["questResult"]["specialResult"] = None
    d["questResult"]["nextQuest"]["questId"] = next_quest_id
    return d

# ── /api/tutorial/complete ────────────────────────────────────────────────────
def tutorial_complete_response() -> dict:
    return skel.default("TutorialCompleteResponse")
