from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CGimmickModel import CGimmickModel

from serverfiles.types.enums.EMapType import EMapType
from serverfiles.types.enums.EBuildingType import EBuildingType

class CQuestEnteringMapModel(CModel):
    m_iMapSceneId: int
    m_eMapType: EMapType
    m_iMapLocationId: int
    m_szMapName: str
    m_iBgmId: int
    m_EnteringMapGimmick: CGimmickModel
    m_eBuildingType: EBuildingType

    def toJSON(self) -> dict[str, Any]:
        return {
            "mapSceneId": self.m_iMapSceneId,
            "mapType": self.m_eMapType.value,
            "mapLocationId": self.m_iMapLocationId,
            "mapName": self.m_szMapName,
            "bgmId": self.m_iBgmId,
            "enteringMapGimmick": self.m_EnteringMapGimmick.toJSON(),
            "buildingType": self.m_eBuildingType.value
        }
    