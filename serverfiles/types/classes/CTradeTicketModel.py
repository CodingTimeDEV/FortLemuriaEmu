from typing import Any

from serverfiles.types.classes.CModel import CModel

class CTradeTicketModel(CModel):
    m_iTradeTicketId: int
    m_szName: str
    m_szDescription: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "tradeTicketId": self.m_iTradeTicketId,
            "name": self.m_szName,
            "description": self.m_szDescription
        }