from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserUpgradeMaterialModel(CModel):
    m_szUserId: str
    m_szUserUpgradeMaterialId: str
    m_iUpgradeMaterialId: int
    m_iCount: int
    m_bIsNew: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userUpgradeMaterialId": self.m_szUserUpgradeMaterialId,
            "upgradeMaterialId": self.m_iUpgradeMaterialId,
            "count": self.m_iCount,
            "isNew": self.m_bIsNew,
        }