from typing import Any

from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EEquipmentStatus import EEquipmentStatus

class CUserAccessoryModel(CModel):
    m_szUserId: str
    m_szUserAccessoryId: str
    m_iAccessoryId: int
    m_bIsFavorite: bool
    m_bIsNew: bool
    m_eStatus: EEquipmentStatus
    m_iLimitBreakStep: int
    m_iLevel: int
    m_iExp: int
    m_iHp: int
    m_iSp: int
    m_iAttack: int
    m_iPhysicalDefense: int
    m_iMagicalDefense: int
    m_iMinHp: int
    m_iMaxHp: int
    m_iMinSp: int
    m_iMaxSp: int
    m_iMinAttack: int
    m_iMaxAttack: int
    m_iMinPhysicalDefense: int
    m_iMaxPhysicalDefense: int
    m_iMinMagicalDefense: int
    m_iMaxMagicalDefense: int
    m_arrPassiveSkillIds: list[int]
    m_ObtainedAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userAccessoryId": self.m_szUserAccessoryId,
            "accessoryId": self.m_iAccessoryId,
            "isFavorite": self.m_bIsFavorite,
            "isNew": self.m_bIsNew,
            "status": self.m_eStatus,
            "limitBreakStep": self.m_iLimitBreakStep,
            "level": self.m_iLevel,
            "exp": self.m_iExp,
            "hp": self.m_iHp,
            "sp": self.m_iSp,
            "attack": self.m_iAttack,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicalDefense": self.m_iMagicalDefense,
            "minHp": self.m_iMinHp,
            "maxHp": self.m_iMaxHp,
            "minSp": self.m_iMinSp,
            "maxSp": self.m_iMaxSp,
            "minAttack": self.m_iMinAttack,
            "maxAttack": self.m_iMaxAttack,
            "minPhysicalDefense": self.m_iMinPhysicalDefense,
            "maxPhysicalDefense": self.m_iMaxPhysicalDefense,
            "minMagicalDefense": self.m_iMinMagicalDefense,
            "maxMagicalDefense": self.m_iMaxMagicalDefense,
            "passiveSkillIds": self.m_arrPassiveSkillIds,
            "obtainedAt": self.m_ObtainedAt,
        }