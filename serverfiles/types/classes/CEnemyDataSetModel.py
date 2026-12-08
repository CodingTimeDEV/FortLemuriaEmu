from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CEnemyModel import CEnemyModel
from serverfiles.types.classes.CAttackActionModel import CAttackActionModel
from serverfiles.types.classes.CAdditionalEffectModel import CAdditionalEffectModel
from serverfiles.types.classes.CNewMountMonsterEncounterModel import CNewMountMonsterEncounterModel
from serverfiles.types.classes.CMountMonsterEnemyModel import CMountMonsterEnemyModel

class CEnemyDataSetModel(CModel):
    m_arrEnemies: list[CEnemyModel]
    m_arrAttackActions: list[CAttackActionModel]
    m_arrAdditionalEffects: list[CAdditionalEffectModel]
    m_arrNewMountMonsterEncounters: list[CNewMountMonsterEncounterModel]
    m_arrMountMonsterEnemies: list[CMountMonsterEnemyModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "enemies": [enemy.toJSON() for enemy in self.m_arrEnemies],
            "attackActions": [action.toJSON() for action in self.m_arrAttackActions],
            "additionalEffects": [effect.toJSON() for effect in self.m_arrAdditionalEffects],
            "newMountMonsterEncounters": [encounter.toJSON() for encounter in self.m_arrNewMountMonsterEncounters],
            "mountMonsterEnemies": [enemy.toJSON() for enemy in self.m_arrMountMonsterEnemies],
        }
