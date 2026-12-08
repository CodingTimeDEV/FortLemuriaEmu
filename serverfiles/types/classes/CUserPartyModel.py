from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserPartyModel(CModel):
    m_szUserId: str
    m_szUserPartyId: str
    m_iNo: int
    m_szName: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userPartyId": self.m_szUserPartyId,
            "no": self.m_iNo,
            "name": self.m_szName
        }