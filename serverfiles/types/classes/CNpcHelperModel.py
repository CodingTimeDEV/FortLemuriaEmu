from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EElementalType import EElementalType

class CNpcHelperModel(CModel):
    m_iNpcHelperId: int
    m_szName: str
    m_bIsDefaultPop: bool
    m_iPopFloor: int
    m_iBlowRate: int
    m_iModelId: int
    m_iMotionId: int
    m_iSequenceId: int
    m_flScaleFactor: float
    m_iLevel: int
    m_iHp: int
    m_iPhysicalAttack: int
    m_iPhysicalDefense: int
    m_iMagicAttack: int
    m_iMagicDefense: int
    m_iAiId: int
    m_eElementalType: EElementalType
    m_iElementalPoint: int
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
    m_arrActionIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "npcHelperId": self.m_iNpcHelperId,
            "name": self.m_szName,
            "isDefaultPop": self.m_bIsDefaultPop,
            "popFloor": self.m_iPopFloor,
            "blowRate": self.m_iBlowRate,
            "modelId": self.m_iModelId,
            "motionId": self.m_iMotionId,
            "sequenceId": self.m_iSequenceId,
            "scaleFactor": self.m_flScaleFactor,
            "level": self.m_iLevel,
            "hp": self.m_iHp,
            "physicalAttack": self.m_iPhysicalAttack,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicAttack": self.m_iMagicAttack,
            "magicDefense": self.m_iMagicDefense,
            "aiId": self.m_iAiId,
            "elementalType": self.m_eElementalType,
            "elementalPoint": self.m_iElementalPoint,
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
            "actionIds": self.m_arrActionIds
        }
