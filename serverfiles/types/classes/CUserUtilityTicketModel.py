from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserUtilityTicketModel(CModel):
    m_szUserId: str
    m_szUserUtilityTicketId: str
    m_iUtilityTicketId: int
    m_iCount: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userUtilityTicketId": self.m_szUserUtilityTicketId,
            "utilityTicketId": self.m_iUtilityTicketId,
            "count": self.m_iCount,
        }