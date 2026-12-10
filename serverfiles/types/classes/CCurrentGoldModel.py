from typing import Any

from serverfiles.types.classes.CModel import CModel

class CCurrentGoldModel(CModel):
    m_szUserId: str
    m_iGold: int
    m_iPaidGold: int
    m_iFreeGold: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "gold": self.m_iGold,
            "paidGold": self.m_iPaidGold,
            "freeGold": self.m_iFreeGold
        }
