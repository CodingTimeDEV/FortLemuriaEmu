from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CVector3 import CVector3
from serverfiles.types.classes.CEnemyUnitModel import CEnemyUnitModel

class CMapEnemyPopPointModel(CModel):
    m_iNo: int
    m_vecRelativePosition: CVector3 
    m_flRelativeAngleY: float
    m_flRadius: float
    m_arrEnemyUnits: list[CEnemyUnitModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "no": self.m_iNo,
            "relativePosition": self.m_vecRelativePosition.toJSON(),
            "relativeAngleY": self.m_flRelativeAngleY,
            "radius": self.m_flRadius,
            "enemyUnits": [enemyUnit.toJSON() for enemyUnit in self.m_arrEnemyUnits],
        }
