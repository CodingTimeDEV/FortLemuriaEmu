from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CVector3 import CVector3

from serverfiles.types.enums.EGimmickType import EGimmickType

class CGimmickModel(CModel):
    m_iGimmickId: int
    m_iAreaId: int
    m_eGimmickType: EGimmickType
    m_vecRelativePosition: CVector3
    m_vecRelativeRotation: CVector3
    m_arrAdditionalEffectIds: list[int]
    m_szParam: str
    m_iMapId: int
    m_bDefaultEnabled: bool
    m_szDescription: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "gimmickId": self.m_iGimmickId,
            "areaId": self.m_iAreaId,
            "gimmickType": self.m_eGimmickType.value,
            "relativePosition": self.m_vecRelativePosition.toJSON(),
            "relativeRotation": self.m_vecRelativeRotation.toJSON(),
            "additionalEffectIds": self.m_arrAdditionalEffectIds,
            "param": self.m_szParam,
            "mapId": self.m_iMapId,
            "defaultEnabled": self.m_bDefaultEnabled,
            "description": self.m_szDescription
        }