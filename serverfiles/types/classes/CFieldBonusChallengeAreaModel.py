from typing import Any

from serverfiles.types.classes.CModel import CModel

class CFieldBonusChallengeAreaModel(CModel):
    m_iAreaId: int
    m_flX: float
    m_flY: float
    m_flWidth: float
    m_flHeight: float

    def toJSON(self) -> dict[str, Any]:
        return {
            "areaId": self.m_iAreaId,
            "x": self.m_flX,
            "y": self.m_flY,
            "width": self.m_flWidth,
            "height": self.m_flHeight
        }