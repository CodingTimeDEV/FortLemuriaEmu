from typing import Any

from serverfiles.types.classes.CModel import CModel

class CMountMonsterEnemyModel(CModel):
    m_iMonsterId: int
    m_iGrade: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "monsterId": self.m_iMonsterId,
            "grade": self.m_iGrade,
        }
