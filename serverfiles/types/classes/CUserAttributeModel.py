from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CEmblemModel import CEmblemModel
from serverfiles.types.classes.CCharacterThumbnailModel import CCharacterThumbnailModel

from serverfiles.types.enums.EUserProgressContent import EUserProgressContent
from serverfiles.types.enums.EGender import EGender
from serverfiles.types.enums.EMapType import EMapType
from serverfiles.types.enums.EFriendPrivacySettings import EFriendPrivacySettings

class CUserAttributeModel(CModel):

    m_szUserId: str
    m_szUserAttributeId: str
    m_szPersonalCode: str
    m_szName: str
    m_szMessage: str
    m_eGender: EGender
    m_szMainUserCharacterId: str
    m_iMoney: int
    m_iMaxWeaponNum: int
    m_iMaxAccessoryNum: int
    m_iMaxMountMonsterNum: int
    m_iMaxOptionMonsterNum: int
    m_iCharacterExp: int
    m_iFreeWalkPoint: int
    m_iMountMonsterDeckNo: int
    m_iCurrentPartyNo: int
    m_arrUserProgressContents: list[EUserProgressContent]
    m_eMapType: EMapType
    m_iMapId: int
    m_iDungeonId: int
    m_BossDropBonusExpiresAt: Timestamp
    m_bWasBossDropBonusEnableAsLastDungeonEnter: bool
    m_CharacterThumbnail: CCharacterThumbnailModel
    m_Emblem: CEmblemModel
    m_ePrivacySetting: EFriendPrivacySettings
    m_bCanTrackAd: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userAttributeId": self.m_szUserAttributeId,
            "personalCode": self.m_szPersonalCode,
            "name": self.m_szName,
            "message": self.m_szMessage,
            "gender": self.m_eGender.name if self.m_eGender else None,
            "mainUserCharacterId": self.m_szMainUserCharacterId,
            "money": self.m_iMoney,
            "maxWeaponNum": self.m_iMaxWeaponNum,
            "maxAccessoryNum": self.m_iMaxAccessoryNum,
            "maxMountMonsterNum": self.m_iMaxMountMonsterNum,
            "maxOptionMonsterNum": self.m_iMaxOptionMonsterNum,
            "characterExp": self.m_iCharacterExp,
            "freeWalkPoint": self.m_iFreeWalkPoint,
            "mountMonsterDeckNo": self.m_iMountMonsterDeckNo,
            "currentPartyNo": self.m_iCurrentPartyNo,
            "userProgressContents": [content.value for content in self.m_arrUserProgressContents] if self.m_arrUserProgressContents else [],
            "mapType": self.m_eMapType.name if self.m_eMapType else None,
            "mapId": self.m_iMapId,
            "dungeonId": self.m_iDungeonId,
            "bossDropBonusExpiresAt": self.m_BossDropBonusExpiresAt,
            "wasBossDropBonusEnableAsLastDungeonEnter": self.m_bWasBossDropBonusEnableAsLastDungeonEnter,
            "characterThumbnail": self.m_CharacterThumbnail.toJSON() if self.m_CharacterThumbnail else None,
            "emblem": self.m_Emblem.toJSON() if self.m_Emblem else None,
            "privacySetting": self.m_ePrivacySetting.value if self.m_ePrivacySetting else None,
            "canTrackAd": self.m_bCanTrackAd
        }
