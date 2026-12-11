from typing import Any
from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CTypeImplBaseClass import CsType
from serverfiles.types.classes.CVector3 import CVector3

class CSummonModel(CModel):
    m_iNo: int
    m_flPopInterval: float
    m_arrEnemyUnits: list[CsType["EnemyUnitModel"]]  # lazy: CEnemyUnitModel imports CSummonModel
    m_arrOffsetPositions: CVector3

    def toJSON(self) -> dict[str, Any]:
        return {
            "no": self.m_iNo,
            "popInterval": self.m_flPopInterval,
            "enemyUnits": [enemyUnit.toJSON() for enemyUnit in self.m_arrEnemyUnits],
            "offsetPositions": self.m_arrOffsetPositions.toJSON()
        }
