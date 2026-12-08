from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CDungeonBonusChallengeTaskModel import CDungeonBonusChallengeTaskModel

class CDungeonBonusChallengeModel(CModel):
    m_iDungeonBonusChallengeId: int
    m_szDescription: str
    m_arrTasks: list[CDungeonBonusChallengeTaskModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "dungeonBonusChallengeId": self.m_iDungeonBonusChallengeId,
            "description": self.m_szDescription,
            "tasks": [x.toJSON() for x in self.m_arrTasks]
        }