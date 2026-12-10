from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CGeneralItemModel import CGeneralItemModel
from serverfiles.types.classes.CQuestEnemyWaveModel import CQuestEnemyWaveModel

class CQuestClearActionDetailModel(CModel):
    m_arrEnemyIds: list[int]
    m_iEnemyCount: int
    m_arrGeneralItems: list[CGeneralItemModel]
    m_iGimmickId: int
    m_arrEnemyWaves: list[CQuestEnemyWaveModel]
    m_iFailBrokenCount: int
    
    def toJSON(self) -> dict[str, Any]:
        return {
            "enemyIds": self.m_arrEnemyIds,
            "enemyCount": self.m_iEnemyCount,
            "generalItems": [item.toJSON() for item in self.m_arrGeneralItems],
            "gimmickId": self.m_iGimmickId,
            "enemyWaves": [wave.toJSON() for wave in self.m_arrEnemyWaves],
            "failBrokenCount": self.m_iFailBrokenCount,
        }
