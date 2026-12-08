from typing import Any

class CCurrentGoldModel:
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