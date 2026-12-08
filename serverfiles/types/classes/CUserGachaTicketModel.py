from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel

class CUserGachaTicketModel(CModel):
    m_szUserId: str
    m_szUserGachaTicketId: str
    m_iGachaTicketId: int
    m_ExpireAt: Timestamp
    m_iCount: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userGachaTicketId": self.m_szUserGachaTicketId,
            "gachaTicketId": self.m_iGachaTicketId,
            "expireAt": self.m_ExpireAt,
            "count": self.m_iCount,
        }