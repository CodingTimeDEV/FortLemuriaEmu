from typing import Any

from serverfiles.types.classes.CModel import CModel

class CQuestEnemyWaveModel(CModel):
    m_arrEnemyGroupNos: list[int]
    m_iTime: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "enemyGroupNos": self.m_arrEnemyGroupNos,
            "time": self.m_iTime,
        }
