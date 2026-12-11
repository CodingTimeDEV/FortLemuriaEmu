"""Handlers for /api/farm/* endpoints."""
from .. import skel
from ..responses import mock_user_flags, mock_character, mock_character_profile
from ..users import cur, uid, uname, verified_user
from . import register

from ..quests import quest_manager

def _farm_top(q, b):
    d = skel.default("FarmTopResponse")
    d["userAttribute"].update(
        userId=uid(),
        userAttributeId=uid(),
        name=uname(),
        personalCode=cur()["personalCode"],
    )
    d["userAttribute"].update(quest_manager.account_attributes(cur()))
    d["userFlags"] = mock_user_flags()
    tutorial_types = quest_manager.home_tutorial_types(verified_user())
    if tutorial_types:
        d["tutorialTypes"] = tutorial_types
    d["userGeneralItemDataSet"]["currentGold"].update(
        userId=uid(), gold=0, paidGold=0, freeGold=0
    )

    m = d["mapGenerateInfo"]
    map_id, stage_type = quest_manager.default_map()
    m['map'].update(mapId=map_id, type=stage_type)

    h = d["homeDataSet"]
    h.update(
        farmCharacter=mock_character().toJSON(),
        farmCharacterProfile=mock_character_profile().toJSON(),
        questCharacter=mock_character().toJSON(),
        questCharacterProfile=mock_character_profile().toJSON(),
    )
    return d


register("/api/farm/top", _farm_top)
