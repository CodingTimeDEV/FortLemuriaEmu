from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserMaterialModel(CModel):
    m_szUserId: str
    m_szUserMaterialId: str
    m_iMaterialId: int
    m_iCount: int
    m_bIsNew: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userMaterialId": self.m_szUserMaterialId,
            "materialId": self.m_iMaterialId,
            "count": self.m_iCount,
            "isNew": self.m_bIsNew,
        }