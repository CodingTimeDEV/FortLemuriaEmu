from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.ESearchOperationType import ESearchOperationType

class CEnemyAiModel(CModel):
    m_iEnemyAiId: int
    m_iAiId: int
    m_iBattleRange: int
    m_iSearchRange: int
    m_iPersonalSpace: int
    m_iFieldOfView: int
    m_eSearchOperationType: ESearchOperationType
    m_bIsLeadable: bool
    m_bIgnoresStatusHolderObject: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "enemyAiId": self.m_iEnemyAiId,
            "aiId": self.m_iAiId,
            "battleRange": self.m_iBattleRange,
            "searchRange": self.m_iSearchRange,
            "personalSpace": self.m_iPersonalSpace,
            "fieldOfView": self.m_iFieldOfView,
            "searchOperationType": self.m_eSearchOperationType.value,
            "isLeadable": self.m_bIsLeadable,
            "ignoresStatusHolderObject": self.m_bIgnoresStatusHolderObject,
        }
