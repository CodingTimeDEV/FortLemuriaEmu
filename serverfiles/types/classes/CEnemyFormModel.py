from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EElementalType import EElementalType

class CEnemyFormModel(CModel):
    m_iPhysicalDefense: int 
    m_iMagicalDefense: int 
    m_iBreakHp: int 
    m_iBreakHpRegen: int 
    m_flBreakTime: float 
    m_iWeakPointBreakDamage: int 
    m_eElementalType: EElementalType
    m_iFireElement: int 
    m_iWindElement: int 
    m_iWaterElement: int 
    m_iThunderElement: int 
    m_iLightElement: int 
    m_iDarkElement: int 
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

    def toJSON(self) -> dict[str, Any]:
        return {
            "physicalDefense": self.m_iPhysicalDefense,
            "magicalDefense": self.m_iMagicalDefense,
            "breakHp": self.m_iBreakHp,
            "breakHpRegen": self.m_iBreakHpRegen,
            "breakTime": self.m_flBreakTime,
            "weakPointBreakDamage": self.m_iWeakPointBreakDamage,
            "elementalType": self.m_eElementalType.value,
            "fireElement": self.m_iFireElement,
            "windElement": self.m_iWindElement,
            "waterElement": self.m_iWaterElement,
            "thunderElement": self.m_iThunderElement,
            "lightElement": self.m_iLightElement,
            "darkElement": self.m_iDarkElement,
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
            "incinerationResistance": self.m_iIncinerationResistance
        }