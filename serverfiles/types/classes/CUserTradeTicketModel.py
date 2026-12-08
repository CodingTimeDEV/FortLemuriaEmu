from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserTradeTicketModel(CModel):
    m_szUserId: str
    m_szUserTradeTicketId: str
    m_iTradeTicketId: int
    m_iCount: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userTradeTicketId": self.m_szUserTradeTicketId,
            "tradeTicketId": self.m_iTradeTicketId,
            "count": self.m_iCount,
        }