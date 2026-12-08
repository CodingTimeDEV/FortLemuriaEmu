from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CMapEnemyPopPointModel import CMapEnemyPopPointModel

from serverfiles.types.enums.EEnemyGroupPopType import EEnemyGroupPopType
from serverfiles.types.enums.EEnemyGroupBehavior import EEnemyGroupBehavior
from serverfiles.types.enums.EEnemyGroupPerformanceType import EEnemyGroupPerformanceType

class CMapEnemyGroupModel(CModel):
    m_iAreaId: int
    m_iNo: int
    m_ePopType: EEnemyGroupPopType
    m_eBehavior: EEnemyGroupBehavior
    m_ePerformanceType: EEnemyGroupPerformanceType
    m_iDefeatCount: int
    m_iPopTriggerNo: int
    m_flPopTime: float
    m_flRepopTime: float
    m_bCanRunAway: bool
    m_arrMapEnemyPopPoints: list[CMapEnemyPopPointModel]
    m_iLeaderEnemyUniqueId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "areaId": self.m_iAreaId,
            "no": self.m_iNo,
            "popType": self.m_ePopType.value,
            "behavior": self.m_eBehavior.value,
            "performanceType": self.m_ePerformanceType.value,
            "defeatCount": self.m_iDefeatCount,
            "popTriggerNo": self.m_iPopTriggerNo,
            "popTime": self.m_flPopTime,
            "repopTime": self.m_flRepopTime,
            "canRunAway": self.m_bCanRunAway,
            "mapEnemyPopPoints": [x.toJSON() for x in self.m_arrMapEnemyPopPoints],
            "leaderEnemyUniqueId": self.m_iLeaderEnemyUniqueId,
        }
