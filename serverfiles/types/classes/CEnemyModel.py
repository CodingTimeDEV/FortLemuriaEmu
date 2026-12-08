from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CPlayerSkillModel import CPlayerSkillModel
from serverfiles.types.classes.CEnemyAiModel import CEnemyAiModel
from serverfiles.types.classes.CEnemyActionModel import CEnemyActionModel

from serverfiles.types.enums.EMonsterType import EMonsterType
from serverfiles.types.enums.EPushBackType import EPushBackType
from serverfiles.types.enums.EEnemyBlowCondition import EEnemyBlowCondition
from serverfiles.types.enums.EMonsterSpecies import EMonsterSpecies
from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.EEnemyImpression import EEnemyImpression
from serverfiles.types.enums.EAttackType import EAttackType
from serverfiles.types.enums.EMountType import EMountType
from serverfiles.types.enums.EComboCommandType import EComboCommandType
from serverfiles.types.enums.EEnemyPerformanceSkipBehavior import EEnemyPerformanceSkipBehavior

class CEnemyModel(CModel):
    m_iEnemyId: int
    m_szName: str
    m_iMonsterId: int
    m_iOriginalMonsterId: int
    m_eMonsterType: EMonsterType
    m_flScaleFactor: float
    m_flPlayerTargetScaleFactor: float
    m_bBreakable: bool
    m_iWince: int
    m_ePushBackType: EPushBackType
    m_eBlowCondition: EEnemyBlowCondition
    m_iHateId: int
    m_iEnemyAiId: int
    m_arrControlTargetMonsterSpecies: list[EMonsterSpecies]
    m_eElementalType: EElementalType
    m_iIconId: int
    m_iWeakPointHp: int
    m_eImpression: EEnemyImpression
    m_iPoisonResistance: int
    m_iHighPoisonResistance: int
    m_iDeadlyPoisonResistance: int
    m_iAdhesionResistance: int
    m_iParalysisResistance: int
    m_iFreezeResistance: int
    m_iSleepResistance: int
    m_iOblivionResistance: int
    m_iFearResistance: int
    m_iAngerResistance: int
    m_iIncinerationResistance: int
    m_iEasyBreakPower: int
    m_eEasyBreakAttackType: EAttackType
    m_eEasyBreakMountType: EMountType
    m_eEasyBreakElementalType: EElementalType
    m_eEasyBreakCommandType: EComboCommandType
    m_EasyBreakPlayerSkill: CPlayerSkillModel
    m_EnemyAi: CEnemyAiModel
    m_arrEnemyActions: list[CEnemyActionModel]
    m_arrBreakAdditionalEffectIds: list[int]
    m_szPerformanceName: str
    m_ePerformanceSkipBehavior: EEnemyPerformanceSkipBehavior
    m_szDefeatedPerformanceName: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "enemyId": self.m_iEnemyId,
            "name": self.m_szName,
            "monsterId": self.m_iMonsterId,
            "originalMonsterId": self.m_iOriginalMonsterId,
            "monsterType": self.m_eMonsterType.value,
            "scaleFactor": self.m_flScaleFactor,
            "playerTargetScaleFactor": self.m_flPlayerTargetScaleFactor,
            "breakable": self.m_bBreakable,
            "wince": self.m_iWince,
            "pushBackType": self.m_ePushBackType.value,
            "blowCondition": self.m_eBlowCondition.value,
            "hateId": self.m_iHateId,
            "enemyAiId": self.m_iEnemyAiId,
            "controlTargetMonsterSpecies": [species.value for species in self.m_arrControlTargetMonsterSpecies],
            "elementalType": self.m_eElementalType.value,
            "iconId": self.m_iIconId,
            "weakPointHp": self.m_iWeakPointHp,
            "impression": self.m_eImpression.value,
            "poisonResistance": self.m_iPoisonResistance,
            "highPoisonResistance": self.m_iHighPoisonResistance,
            "deadlyPoisonResistance": self.m_iDeadlyPoisonResistance,
            "adhesionResistance": self.m_iAdhesionResistance,
            "paralysisResistance": self.m_iParalysisResistance,
            "freezeResistance": self.m_iFreezeResistance,
            "sleepResistance": self.m_iSleepResistance,
            "oblivionResistance": self.m_iOblivionResistance,
            "fearResistance": self.m_iFearResistance,
            "angerResistance": self.m_iAngerResistance,
            "incinerationResistance": self.m_iIncinerationResistance,
            "easyBreakPower": self.m_iEasyBreakPower,
            "easyBreakAttackType": self.m_eEasyBreakAttackType.value,
            "easyBreakMountType": self.m_eEasyBreakMountType.value,
            "easyBreakElementalType": self.m_eEasyBreakElementalType.value,
            "easyBreakCommandType": self.m_eEasyBreakCommandType.value,
            "easyBreakPlayerSkill": self.m_EasyBreakPlayerSkill.toJSON(),
            "enemyAi": self.m_EnemyAi.toJSON(),
            "enemyActions": [action.toJSON() for action in self.m_arrEnemyActions],
            "breakAdditionalEffectIds": self.m_arrBreakAdditionalEffectIds,
            "performanceName": self.m_szPerformanceName,
            "performanceSkipBehavior": self.m_ePerformanceSkipBehavior.value,
            "defeatedPerformanceName": self.m_szDefeatedPerformanceName,
        }
