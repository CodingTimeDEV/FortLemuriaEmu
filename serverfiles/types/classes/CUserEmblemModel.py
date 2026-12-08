from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserEmblemModel(CModel):
    m_szUserId: str
    m_szUserEmblemId: str
    m_iEmblemId: int
    m_bIsNew: bool
    m_bIsOpen: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userEmblemId": self.m_szUserEmblemId,
            "emblemId": self.m_iEmblemId,
            "isNew": self.m_bIsNew,
            "isOpen": self.m_bIsOpen,
        }