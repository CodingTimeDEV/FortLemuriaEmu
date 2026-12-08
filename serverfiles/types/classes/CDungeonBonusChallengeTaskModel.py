from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.EDungeonBonusChallengeTaskType import EDungeonBonusChallengeTaskType

class CDungeonBonusChallengeTaskModel(CModel):
    m_TaskType: EDungeonBonusChallengeTaskType
    m_iTaskValue: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "taskType": self.m_TaskType.value,
            "taskValue": self.m_iTaskValue
        }