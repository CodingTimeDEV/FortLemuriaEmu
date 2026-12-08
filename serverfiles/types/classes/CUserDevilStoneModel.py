from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserDevilStoneModel(CModel):
    m_szUserId: str
    m_szUserDevilStoneId: str
    m_iDevilStoneId: int
    m_iCount: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userDevilStoneId": self.m_szUserDevilStoneId,
            "devilStoneId": self.m_iDevilStoneId,
            "count": self.m_iCount,
        }