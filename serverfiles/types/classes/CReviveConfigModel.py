from typing import Any

from serverfiles.types.classes.CModel import CModel

class CReviveConfigModel(CModel):
    m_iUtilityTicketId: int
    m_iMaxReviveCount: int
    m_iMaxRescueCount: int
    m_arrNeedNums: list[int]
    m_iTimeLimitSec: int
    m_bIsUnlimited: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "utilityTicketId": self.m_iUtilityTicketId,
            "maxReviveCount": self.m_iMaxReviveCount,
            "maxRescueCount": self.m_iMaxRescueCount,
            "needNums": self.m_arrNeedNums,
            "timeLimitSec": self.m_iTimeLimitSec,
            "isUnlimited": self.m_bIsUnlimited,
        }
