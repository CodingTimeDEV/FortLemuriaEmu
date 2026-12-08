from typing import Any

from serverfiles.types.classes.CModel import CModel

class CDungeonGateConnectionModel(CModel):
    m_iGateNo: int
    m_iPartnerAreaId: int
    m_iPartnerGateNo: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "gateNo": self.m_iGateNo,
            "partnerAreaId": self.m_iPartnerAreaId,
            "partnerGateNo": self.m_iPartnerGateNo
        }
