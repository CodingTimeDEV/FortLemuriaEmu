from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EAttackType import EAttackType
from serverfiles.types.enums.EElementalType import EElementalType

class CEnemyActionModel(CModel):
    m_iEnemyActionId: int
    m_szName: str
    m_szDescription: str
    m_eAttackType: EAttackType
    m_iRange: int
    m_iAttackPower: int
    m_eElementalType1: EElementalType
    m_iElementalPower1: int
    m_eElementalType2: EElementalType
    m_iElementalPower2: int
    m_eElementalType3: EElementalType
    m_iElementalPower3: int
    m_iDamageReductionToOptionMonster: int
    m_bIsAttackSpeedUpEnable: bool
    m_iAttackId: int
    m_arrAttackActionIds: list[int]
    m_arrAdditionalEffectIds: list[int]
    m_arrBulletIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "ids": [],
            "index": 0,
            "enemyActionId": self.m_iEnemyActionId,
            "attackId": self.m_iAttackId,
            "attackActionIds": self.m_arrAttackActionIds,
            "additionalEffectIds": self.m_arrAdditionalEffectIds,
            "bulletIds": self.m_arrBulletIds,
            "name": self.m_szName,
            "description": self.m_szDescription,
            "attackType": self.m_eAttackType.value,
            "range": self.m_iRange,
            "attackPower": self.m_iAttackPower,
            "elementalType1": self.m_eElementalType1.value,
            "elementalPower1": self.m_iElementalPower1,
            "elementalType2": self.m_eElementalType2.value,
            "elementalPower2": self.m_iElementalPower2,
            "elementalType3": self.m_eElementalType3.value,
            "elementalPower3": self.m_iElementalPower3,
            "damageReductionToOptionMonster": self.m_iDamageReductionToOptionMonster,
            "isAttackSpeedUpEnable": self.m_bIsAttackSpeedUpEnable,
        }
