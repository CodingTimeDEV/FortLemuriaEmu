from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CUnitRegulationModel import CUnitRegulationModel

from serverfiles.types.enums.ERegulationRequestType import ERegulationRequestType
from serverfiles.types.enums.EQuestEntranceRegulationType import EQuestEntranceRegulationType
from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.EWeaponType import EWeaponType

class CQuestEntranceRegulationContentModel(CModel):
    m_eRequestType: ERegulationRequestType
    m_arrRegulationTypes: list[EQuestEntranceRegulationType]
    m_arrCharacterProfileIds: list[int]
    m_arrPlayableCharacterIds: list[int]
    m_arrUnitRegulations: list[CUnitRegulationModel]
    m_arrElementalType: list[EElementalType]
    m_arrWeaponTypes: list[EWeaponType]
    m_iUnitNumber: int
    m_iCombatPower: int
    m_iMountMonsterGrade: int
    m_arrMountMonsterIds: list[int]

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "requestType": self.m_eRequestType.value,
            "regulationTypes": [regulationType.value for regulationType in self.m_arrRegulationTypes],
            "characterProfileIds": self.m_arrCharacterProfileIds,
            "playableCharacterIds": self.m_arrPlayableCharacterIds,
            "unitRegulations": [unitRegulation.toJSON() for unitRegulation in self.m_arrUnitRegulations],
            "elementalTypes": [elementalType.value for elementalType in self.m_arrElementalType],
            "weaponTypes": [weaponType.value for weaponType in self.m_arrWeaponTypes],
            "unitNumber": self.m_iUnitNumber,
            "combatPower": self.m_iCombatPower,
            "mountMonsterGrade": self.m_iMountMonsterGrade,
            "mountMonsterIds": self.m_arrMountMonsterIds
        }
