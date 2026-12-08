from typing import Any

from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CMonsterDesignModel import CMonsterDesignModel
from serverfiles.types.classes.CMonsterPlayerSkillModel import CMonsterPlayerSkillModel
from serverfiles.types.classes.CPassiveSkillStatusModel import CPassiveSkillStatusModel

from serverfiles.types.enums.EMonsterStatus import EMonsterStatus
from serverfiles.types.enums.EGender import EGender
from serverfiles.types.enums.EMonsterReceiveType import EMonsterReceiveType
from serverfiles.types.enums.EStatusBonusRatioEvaluation import EStatusBonusRatioEvaluation

class CUserMountMonsterModel(CModel):
    m_szUserId: str
    m_szUserMountMonsterId: str
    m_iMountMonsterId: int
    m_szName: str
    m_eStatus: EMonsterStatus
    m_eGender: EGender
    m_iLevel: int
    m_iMaxLevel: int
    m_iExp: int
    m_bIsFavorite: bool
    m_bIsNew: bool
    m_eReceiveType: EMonsterReceiveType
    m_iPlusPoint: int
    m_eStatusBonusRatioEvaluation: EStatusBonusRatioEvaluation
    m_arrPlayerSkills: list[CMonsterPlayerSkillModel]
    m_arrPassiveSkills: list[CPassiveSkillStatusModel]
    m_arrInactivePassiveSkills: list[CPassiveSkillStatusModel]
    m_iParameterMaxLevel: int
    m_iHp: int
    m_iSp: int
    m_iAttack: int
    m_iPhysicalDefense: int
    m_iMagicalDefense: int
    m_iElementalPoint: int
    m_iIndividualHp: int
    m_iIndividualSp: int
    m_iIndividualAttack: int
    m_iIndividualPhysicalDefense: int
    m_iIndividualMagicalDefense: int
    m_iIndividualElementalPoint: int
    m_iHpExp: int
    m_iHpLevel: int
    m_iSpExp: int
    m_iSpLevel: int
    m_iAttackExp: int
    m_iAttackLevel: int
    m_iPhysicalDefenseExp: int
    m_iPhysicalDefenseLevel: int
    m_iMagicalDefenseExp: int
    m_iMagicalDefenseLevel: int
    m_iElementalPointExp: int
    m_iElementalPointLevel: int
    m_iTrainedHp: int
    m_iTrainedSp: int
    m_iTrainedAttack: int
    m_iTrainedPhysicalDefense: int
    m_iTrainedMagicalDefense: int
    m_iTrainedElementalPoint: int
    m_iTotalTrainedLimit: int
    m_iTrainedHpLimit: int
    m_iTrainedSpLimit: int
    m_iTrainedAttackLimit: int
    m_iTrainedPhysicalDefenseLimit: int
    m_iTrainedMagicalDefenseLimit: int
    m_iTrainedElementalPointLimit: int
    m_bIsBreedingAvailable: bool
    m_arrTrainedUserCharacterIds: list[str]
    m_DeletedAt: Timestamp
    m_Design: CMonsterDesignModel
    m_ObtainedAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userMountMonsterId": self.m_szUserMountMonsterId,
            "mountMonsterId": self.m_iMountMonsterId,
            "name": self.m_szName,
            "status": self.m_eStatus.value,
            "gender": self.m_eGender.value,
            "level": self.m_iLevel,
            "maxLevel": self.m_iMaxLevel,
            "exp": self.m_iExp,
            "isFavorite": self.m_bIsFavorite,
            "isNew": self.m_bIsNew,
            "receiveType": self.m_eReceiveType.value,
            "plusPoint": self.m_iPlusPoint,
            "statusBonusRatioEvaluation": self.m_eStatusBonusRatioEvaluation.value,
            "playerSkills": [skill.toJSON() for skill in self.m_arrPlayerSkills],
            "passiveSkills": [skill.toJSON() for skill in self.m_arrPassiveSkills],
            "inactivePassiveSkills": [skill.toJSON() for skill in self.m_arrInactivePassiveSkills],
            "parameterMaxLevel": self.m_iParameterMaxLevel,
            "hp": self.m_iHp,
            "sp": self.m_iSp,
            "attack": self.m_iAttack,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicalDefense": self.m_iMagicalDefense,
            "elementalPoint": self.m_iElementalPoint,
            "individualHp": self.m_iIndividualHp,
            "individualSp": self.m_iIndividualSp,
            "individualAttack": self.m_iIndividualAttack,
            "individualPhysicalDefense": self.m_iIndividualPhysicalDefense,
            "individualMagicalDefense": self.m_iIndividualMagicalDefense,
            "individualElementalPoint": self.m_iIndividualElementalPoint,
            "hpExp": self.m_iHpExp,
            "hpLevel": self.m_iHpLevel,
            "spExp": self.m_iSpExp,
            "spLevel": self.m_iSpLevel,
            "attackExp": self.m_iAttackExp,
            "attackLevel": self.m_iAttackLevel,
            "physicalDefenseExp": self.m_iPhysicalDefenseExp,
            "physicalDefenseLevel": self.m_iPhysicalDefenseLevel,
            "magicalDefenseExp": self.m_iMagicalDefenseExp,
            "magicalDefenseLevel": self.m_iMagicalDefenseLevel,
            "elementalPointExp": self.m_iElementalPointExp,
            "elementalPointLevel": self.m_iElementalPointLevel,
            "trainedHp": self.m_iTrainedHp,
            "trainedSp": self.m_iTrainedSp,
            "trainedAttack": self.m_iTrainedAttack,
            "trainedPhysicalDefense": self.m_iTrainedPhysicalDefense,
            "trainedMagicalDefense": self.m_iTrainedMagicalDefense,
            "trainedElementalPoint": self.m_iTrainedElementalPoint,
            "totalTrainedLimit": self.m_iTotalTrainedLimit,
            "trainedHpLimit": self.m_iTrainedHpLimit,
            "trainedSpLimit": self.m_iTrainedSpLimit,
            "trainedAttackLimit": self.m_iTrainedAttackLimit,
            "trainedPhysicalDefenseLimit": self.m_iTrainedPhysicalDefenseLimit,
            "trainedMagicalDefenseLimit": self.m_iTrainedMagicalDefenseLimit,
            "trainedElementalPointLimit": self.m_iTrainedElementalPointLimit,
            "isBreedingAvailable": self.m_bIsBreedingAvailable,
            "trainedUserCharacterIds": self.m_arrTrainedUserCharacterIds,
            "deletedAt": self.m_DeletedAt,
            "design": self.m_Design.toJSON(),
            "obtainedAt": self.m_ObtainedAt,
        }
