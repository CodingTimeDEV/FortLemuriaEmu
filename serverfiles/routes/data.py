"""Handlers for /api/data/load (the large switch on Type=N)."""

from ..config import MOCK_CHARACTER_ID
from ..responses import mock_character, mock_character_profile
from . import register
from ..quests import quest_manager

from serverfiles.types.classes.CHateModel import CHateModel
from serverfiles.types.classes.CPlayableCharacterModel import CPlayableCharacterModel
from serverfiles.types.classes.CPlayerSkillModel import CPlayerSkillModel
from serverfiles.types.classes.CPlayerSkillStatusModel import CPlayerSkillStatusModel
from serverfiles.types.classes.CPlayerStepSkillModel import CPlayerStepSkillModel
from serverfiles.types.classes.CPlayerTapSkillModel import CPlayerTapSkillModel
from serverfiles.types.classes.CMountMonsterModel import CMountMonsterModel
from serverfiles.types.classes.CDataLoadResponse import CDataLoadResponse
from serverfiles.types.classes.CWeaponModel import CWeaponModel
from serverfiles.types.classes.CMonsterModel import CMonsterModel

from serverfiles.types.enums.EPlayerStepSkillType import EPlayerStepSkillType
from serverfiles.types.enums.EMountType import EMountType
from serverfiles.types.enums.EWeaponType import EWeaponType
from serverfiles.types.enums.EWeaponUse import EWeaponUse
from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.ERarity import ERarity

def _data_load(q, b):
    DataLoadResponse: CDataLoadResponse = CDataLoadResponse()

    if "Type=1&" in q:
        WeaponModel: CWeaponModel = CWeaponModel()
        WeaponModel.m_iWeaponID = 1
        WeaponModel.m_szWeaponName = "Mock Weapon"
        WeaponModel.m_eRarity = ERarity.Star1
        WeaponModel.m_szDescription = "Mock Description"
        WeaponModel.m_eWeaponType = EWeaponType.Sword
        WeaponModel.m_eWeaponUse = EWeaponUse.Default
        WeaponModel.m_eElementalType = EElementalType.Fire
        WeaponModel.m_iModelId = 110001

        DataLoadResponse.m_DataSet.m_arrWeapons.append(WeaponModel)

    elif "Type=3&" in q:
        MountMonsterModel: CMountMonsterModel = CMountMonsterModel()
        MountMonsterModel.m_iMountMonsterId = 1
        MountMonsterModel.m_szName = "Mock"
        MountMonsterModel.m_eRarity = ERarity.Star1
        MountMonsterModel.m_iMonsterId = 101001610
        MountMonsterModel.m_eMountType = EMountType.Strike
        MountMonsterModel.m_bIsDefault = True
        MountMonsterModel.m_iGrade = 1
        MountMonsterModel.m_iSequenceId = 1
        MountMonsterModel.m_iBaseHp = 181
        MountMonsterModel.m_iBaseSp = 80
        MountMonsterModel.m_iBaseAttack = 10
        MountMonsterModel.m_iBasePhysicalDefense = 10
        MountMonsterModel.m_iBaseMagicalDefense = 10
        MountMonsterModel.m_iHateId = 1
        MountMonsterModel.m_iPlayerSkill1Id = 1
        DataLoadResponse.m_DataSet.m_arrMountMonsterModel.append(MountMonsterModel)
    
    elif ("type=9" in q or "Type=9" in q or q.startswith("9")):
        PlayableCharacterModel: CPlayableCharacterModel = CPlayableCharacterModel()
        PlayableCharacterModel.m_iPlayableCharacterId = 1
        PlayableCharacterModel.m_iCharacterId = MOCK_CHARACTER_ID
        PlayableCharacterModel.m_eRarity = ERarity.Star1
        PlayableCharacterModel.m_eMountType = EMountType.Strike
        PlayableCharacterModel.m_iHateId = 1
        PlayableCharacterModel.m_iExtremeSkillId = 1
        PlayableCharacterModel.m_iPlayerSkillId = 1
        PlayableCharacterModel.m_iDefaultPlayerSkillLevel = 1
        PlayableCharacterModel.m_iMinHp = 100
        PlayableCharacterModel.m_iMidHp = 100
        PlayableCharacterModel.m_iMaxHp = 100
        PlayableCharacterModel.m_iMinSp = 100
        PlayableCharacterModel.m_iMidSp = 100
        PlayableCharacterModel.m_iMaxSp = 100
        PlayableCharacterModel.m_iMinAttack = 10
        PlayableCharacterModel.m_iMidAttack = 10
        PlayableCharacterModel.m_iMaxAttack = 10

        DataLoadResponse.m_DataSet.m_arrPlayableCharacterModel.append(PlayableCharacterModel)

    elif "Type=19&" in q:
        MonsterModel: CMonsterModel = CMonsterModel()
        MonsterModel.m_iMonsterId = 1
        MonsterModel.m_szName = "Mock"
        MonsterModel.m_iModelId = 1026002
        MonsterModel.m_iSeqId = 1
        DataLoadResponse.m_DataSet.m_arrMonsterModel.append(MonsterModel)

        # Mount monster referenced by MountMonsterModel (Type=3)
        MountModel: CMonsterModel = CMonsterModel()
        MountModel.m_iMonsterId = 101001610
        MountModel.m_szName = "Mount"
        MountModel.m_iModelId = 101001610
        MountModel.m_iMotionId = 101001610
        MountModel.m_iSeqId = 101001610
        DataLoadResponse.m_DataSet.m_arrMonsterModel.append(MountModel)

        # Monsters the defined quests depend on (e.g. the Sword Goblin)
        for monster in quest_manager.required_monsters():
            DataLoadResponse.m_DataSet.m_arrMonsterModel.append(monster)

    elif "type=20" in q or "Type=20" in q:
        DataLoadResponse.m_DataSet.m_arrCharacterModel.append(mock_character())

    elif "Type=21&" in q:
        DataLoadResponse.m_DataSet.m_arrCharacterProfileModel.append(mock_character_profile())
        
    elif "Type=22&" in q:
        PlayerSkillModel: CPlayerSkillModel = CPlayerSkillModel()
        PlayerSkillModel.m_iPlayerSkillId = 1
        PlayerSkillModel.m_szName = "Mock"
        PlayerSkillModel.m_eMountType = EMountType.Strike

        PlayerSkillStatusModel: CPlayerSkillStatusModel = CPlayerSkillStatusModel()
        PlayerSkillStatusModel.m_iPlayerSkillStatusId = 1
        PlayerSkillStatusModel.m_iPlayerSkillId = 1
        PlayerSkillStatusModel.m_iRank = 1
        PlayerSkillStatusModel.m_iAttackId = 201
        PlayerSkillStatusModel.m_iMinAttackPower = 180
        PlayerSkillStatusModel.m_iMaxAttackPower = 270
        PlayerSkillStatusModel.m_iConsumedSp = 0
        PlayerSkillStatusModel.m_iRecoveredSp = 0
        PlayerSkillStatusModel.m_iWincePoint = 0
        PlayerSkillStatusModel.m_iOmegaDrivePoint = 0
        PlayerSkillStatusModel.m_iOmegaDrivePointByWeakPoint = 0
        PlayerSkillModel.m_arrPlayerSkillStatusModel.append(PlayerSkillStatusModel)

        DataLoadResponse.m_DataSet.m_arrPlayerSkillModel.append(PlayerSkillModel)

    elif "Type=23&" in q:
        PlayerTapSkillModel: CPlayerTapSkillModel = CPlayerTapSkillModel()
        PlayerTapSkillModel.m_iPlayerTapSkillId = 1
        PlayerTapSkillModel.m_iPlayerSkillId = 1
        PlayerTapSkillModel.m_eMountType = EMountType.Strike
        PlayerTapSkillModel.m_iNo = 1
        DataLoadResponse.m_DataSet.m_arrPlayerTapSkillModel.append(PlayerTapSkillModel)

    elif "Type=24&" in q:
        # One step skill per direction (forward / right / left / back)
        for direction in range(1, 5):
            PlayerStepSkillModel: CPlayerStepSkillModel = CPlayerStepSkillModel()
            PlayerStepSkillModel.m_iPlayerStepSkillId = direction
            PlayerStepSkillModel.m_eMountType = EMountType.Strike
            PlayerStepSkillModel.m_ePlayerStepSkillType = EPlayerStepSkillType(direction)
            PlayerStepSkillModel.m_iPlayerSkillId = 1
            DataLoadResponse.m_DataSet.m_arrPlayerStepSkillModel.append(PlayerStepSkillModel)

    elif "Type=26&" in q: # passiveSkills
        DataLoadResponse.m_DataSet.m_arrPassiveSkillModel = []

    elif "Type=28&" in q:
        HateModel: CHateModel = CHateModel()
        HateModel.m_iHateId = 1
        HateModel.m_szDescription = "Mock"
        HateModel.m_iBasePoint = 100
        DataLoadResponse.m_DataSet.m_arrHateModel.append(HateModel)

    elif "Type=29&" in q: # bullets
        DataLoadResponse.m_DataSet.m_arrBulletModel = []

    return DataLoadResponse.toJSON()


register("/api/data/load", _data_load)
