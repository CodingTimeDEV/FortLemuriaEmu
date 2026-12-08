from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CDropItemModel import CDropItemModel
from serverfiles.types.classes.CEnemyWeakPointModel import CEnemyWeakPointModel
from serverfiles.types.classes.CEnemyFormModel import CEnemyFormModel
from serverfiles.types.classes.CEnemyBodyPartModel import CEnemyBodyPartModel
from serverfiles.types.classes.CSummonModel import CSummonModel
from serverfiles.types.classes.CMonsterDesignModel import CMonsterDesignModel

from serverfiles.types.enums.EMonsterCategory import EMonsterCategory
from serverfiles.types.enums.EEnemyImpression import EEnemyImpression
from serverfiles.types.enums.EPushBackType import EPushBackType
from serverfiles.types.enums.EEnemyBlowCondition import EEnemyBlowCondition
from serverfiles.types.enums.EEnemySize import EEnemySize

class CEnemyUnitModel(CModel):
    m_iMapEnemyId: int 
    m_arrEnemyUniqueIds: list[int]
    m_arrDefeatDropItems: list[CDropItemModel]
    m_arrBreakDropItems: list[CDropItemModel]
    m_arrPairingDropItems: list[CDropItemModel]
    m_iExp: int 
    m_iEnemyId: int 
    m_iGroupNo: int 
    m_iPopCount: int 
    m_szName: str 
    m_iLevel: int 
    m_iHp: int 
    m_iPhysicalAttack: int 
    m_iPhysicalDefense: int 
    m_iMagicalAttack: int 
    m_iMagicalDefense: int 
    m_bBreakable: bool 
    m_iBreakHp: int 
    m_iBreakHpRegen: int 
    m_flBreakTime: float 
    m_iWeakPointBreakDamage: int 
    m_arrWeakPoints: list[CEnemyWeakPointModel]
    m_iFireElement: int 
    m_iWindElement: int 
    m_iWaterElement: int 
    m_iThunderElement: int 
    m_iLightElement: int 
    m_iDarkElement: int 
    m_iTapSkillFullComboCountHp: int 
    m_arrForms: list[CEnemyFormModel]
    m_arrBodyParts: list[CEnemyBodyPartModel]
    m_arrSummons: list[CSummonModel]
    m_iWince: int 
    m_eImpression: EEnemyImpression 
    m_ePushBackType: EPushBackType 
    m_eBlowCondition: EEnemyBlowCondition 
    m_iBlowRate: int 
    m_flScaleFactor: float 
    m_eEnemySize: EEnemySize
    m_iModelId: int 
    m_iShaderId: int 
    m_iMotionId: int 
    m_iSequenceId: int 
    m_iHateId: int 
    m_eMonsterCategory: EMonsterCategory 
    m_bHasMergePotential: bool 
    m_Design: CMonsterDesignModel 

    def toJSON(self) -> dict[str, Any]:
        return {
            "mapEnemyId": self.m_iMapEnemyId,
            "enemyUniqueIds": self.m_arrEnemyUniqueIds,
            "defeatDropItems": [x.toJSON() for x in self.m_arrDefeatDropItems],
            "breakDropItems": [x.toJSON() for x in self.m_arrBreakDropItems],
            "pairingDropItems": [x.toJSON() for x in self.m_arrPairingDropItems],
            "exp": self.m_iExp,
            "enemyId": self.m_iEnemyId,
            "groupNo": self.m_iGroupNo,
            "popCount": self.m_iPopCount,
            "name": self.m_szName,
            "level": self.m_iLevel,
            "hp": self.m_iHp,
            "physicalAttack": self.m_iPhysicalAttack,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicalAttack": self.m_iMagicalAttack,
            "magicalDefense": self.m_iMagicalDefense,
            "breakable": self.m_bBreakable,
            "breakHp": self.m_iBreakHp,
            "breakHpRegen": self.m_iBreakHpRegen,
            "breakTime": self.m_flBreakTime,
            "weakPointBreakDamage": self.m_iWeakPointBreakDamage,
            "weakPoints": [x.toJSON() for x in self.m_arrWeakPoints],
            "fireElement": self.m_iFireElement,
            "windElement": self.m_iWindElement,
            "waterElement": self.m_iWaterElement,
            "thunderElement": self.m_iThunderElement,
            "lightElement": self.m_iLightElement,
            "darkElement": self.m_iDarkElement,
            "tapSkillFullComboCountHp": self.m_iTapSkillFullComboCountHp,
            "forms": [x.toJSON() for x in self.m_arrForms],
            "bodyParts": [x.toJSON() for x in self.m_arrBodyParts],
            "summons": [x.toJSON() for x in self.m_arrSummons],
            "wince": self.m_iWince,
            "impression": self.m_eImpression.value,
            "pushBackType": self.m_ePushBackType.value,
            "blowCondition": self.m_eBlowCondition.value,
            "blowRate": self.m_iBlowRate,
            "scaleFactor": self.m_flScaleFactor,
            "enemySize": self.m_eEnemySize.value,
            "modelId": self.m_iModelId,
            "shaderId": self.m_iShaderId,
            "motionId": self.m_iMotionId,
            "sequenceId": self.m_iSequenceId,
            "hateId": self.m_iHateId,
            "monsterCategory": self.m_eMonsterCategory.value,
            "hasMergePotential": self.m_bHasMergePotential,
            "design": self.m_Design.toJSON(),
        }
