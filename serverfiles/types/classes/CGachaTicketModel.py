from typing import Any

from serverfiles.types.classes.CModel import CModel

class CGachaTicketModel(CModel):
    m_iGachaTicketId: int
    m_szName: str
    m_iImageId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "gachaTicketId": self.m_iGachaTicketId,
            "name": self.m_szName,
            "imageId": self.m_iImageId
        }