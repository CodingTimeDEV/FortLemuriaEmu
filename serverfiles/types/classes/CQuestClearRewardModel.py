from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CGeneralItemModel import CGeneralItemModel

class CQuestClearRewardModel(CModel):
    m_ClearReward: CGeneralItemModel
    m_bIsHidden: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "clearReward": self.m_ClearReward.toJSON(),
            "isHidden": self.m_bIsHidden
        }
