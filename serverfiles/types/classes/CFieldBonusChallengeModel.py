from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.EFieldBonusChallengeTaskType import EFieldBonusChallengeTaskType

class CFieldBonusChallengeModel(CModel):
    m_iFieldBonusChallengeId: int
    m_iAreaId: int
    m_szName: str
    m_iTimeLimit: int
    m_eTaskType: EFieldBonusChallengeTaskType
    m_iTaskType: int
    m_arrEnemyIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "challengeId": self.m_iFieldBonusChallengeId,
            "areaId": self.m_iAreaId,
            "name": self.m_szName,
            "timeLimit": self.m_iTimeLimit,
            "taskType": self.m_eTaskType.value,
            "taskTypeId": self.m_iTaskType,
            "enemyIds": self.m_arrEnemyIds
        }
