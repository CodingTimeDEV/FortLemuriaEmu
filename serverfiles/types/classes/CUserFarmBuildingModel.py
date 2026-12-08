from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserFarmBuildingModel(CModel):
    m_szUserFarmBuildingId: str
    m_iFarmBuildingId: int
    m_iLevel: int
    m_bIsAssigned: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "userFarmBuildingId": self.m_szUserFarmBuildingId,
            "farmBuildingId": self.m_iFarmBuildingId,
            "level": self.m_iLevel,
            "isAssigned": self.m_bIsAssigned,
        }