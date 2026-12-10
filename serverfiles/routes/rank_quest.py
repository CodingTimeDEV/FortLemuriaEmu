"""Handlers for /api/rank-quest/* endpoints (only active when a quest file defines a rankGroup)."""
from urllib.parse import parse_qs

from . import register
from ..utils import MockApiError
from ..quests import quest_manager
from ..users import verified_user

def _rank_quest_list(q, b):
    group = (b or {}).get("questGroupId") if isinstance(b, dict) else None
    if group is None:
        group = (parse_qs(q).get("questGroupId") or parse_qs(q).get("QuestGroupId") or [None])[0]

    if group is None:
        raise MockApiError(400, "questGroupId is required")

    user = verified_user()
    if not user:
        raise MockApiError(401, "Rank quest list requires an authenticated account")

    return quest_manager.rank_quest_list_response(user, group)


# Without a rankGroup quest the path stays unregistered -> generic skel fallback, as before
if quest_manager.rank_list_enabled:
    register("/api/rank-quest/list", _rank_quest_list)
