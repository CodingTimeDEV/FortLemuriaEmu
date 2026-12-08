from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserStampModel(CModel):
    m_szUserId: str
    m_szUserStampId: str
    m_iStampId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userStampId": self.m_szUserStampId,
            "stampId": self.m_iStampId,
        }