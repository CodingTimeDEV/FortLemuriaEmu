from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserLimitBreakMaterialModel(CModel):
    m_szUserId: str
    m_szUserLimitBreakMaterialId: str
    m_iLimitBreakMaterialId: int
    m_iCount: int
    m_bIsNew: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userLimitBreakMaterialId": self.m_szUserLimitBreakMaterialId,
            "limitBreakMaterialId": self.m_iLimitBreakMaterialId,
            "count": self.m_iCount,
            "isNew": self.m_bIsNew,
        }