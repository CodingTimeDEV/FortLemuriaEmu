"""Handlers for /api/quest/* and /api/tutorial/* endpoints.

Pure request plumbing: everything quest related comes from the QuestManager.
"""
from ..quests import quest_manager
from ..users import (
    idempotency_key,
    request_hash,
    set_current_user,
    set_verified_user,
    verified_user,
)
from . import register

from ..utils import MockApiError

# ── /api/quest/enter  &  /api/tutorial/quest-enter ────────────────────────────
def _quest_enter(q, b):
    user = verified_user()
    if not user:
        raise MockApiError(401, "Quest enter requires an authenticated account")

    questId = quest_manager.quest_id_from_request(b)
    if questId is -1:
        raise MockApiError(400, "Quest enter requires a valid quest ID")

    quest = quest_manager.get_quest(questId)
    if not quest:
        raise MockApiError(400, "Quest enter requires a valid quest ID")
    else:
        if not user:
            raise MockApiError(401, "Quest requires an authenticated account")
        if not quest_manager.unlocked(quest, user):
            raise MockApiError(403, "Quest is not unlocked")

    questEnterResponse = quest_manager.quest_enter(quest, user)
    questEnterResponse["movingPath"] = None
    return questEnterResponse

# ── /api/quest/clear ──────────────────────────────────────────────────────────
def _quest_clear(q, b):
    user = verified_user()
    if not user:
        raise MockApiError(401, "Quest clear requires an authenticated account")

    idempotencyKey = idempotency_key()
    if not idempotencyKey:
        raise MockApiError(400, "Quest clear requires an idempotency key")
    
    outcome = quest_manager.quest_clear(user, idempotencyKey, request_hash())
    set_current_user(outcome.user)
    return quest_manager.clear_response(outcome)

# ── /api/tutorial/complete ────────────────────────────────────────────────────
def _tutorial_complete(q, b):
    user = verified_user()
    if not user:
        raise MockApiError(401, "Tutorial complete requires an authenticated account")

    if quest_manager.is_tutorial_complete():
        raise MockApiError(400, "Tutorial can only be completed once")
    
    outcome = quest_manager.complete_tutorial(user, b)
    if outcome.user is not None:
        set_current_user(dict(outcome.user))
        set_verified_user(dict(outcome.user))

    return quest_manager.tutorial_complete_response(outcome)

register("/api/quest/enter", _quest_enter)
register("/api/quest/clear", _quest_clear)
register("/api/tutorial/quest-enter", _quest_enter)
register("/api/tutorial/complete", _tutorial_complete)
