from typing import Any

from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EEquipmentStatus import EEquipmentStatus

class CUserWeaponModel(CModel):
    m_szUserId: str
    m_szUserWeaponId: str
    m_iWeaponId: int
    m_bIsFavorite: bool
    m_bIsNew: bool
    m_eStatus: EEquipmentStatus
    m_iLevel: int
    m_iExp: int
    m_iLimitBreakStep: int
    m_iAttack: int
    m_iElementalPoint: int
    m_iMinAttack: int
    m_iMaxAttack: int
    m_iMinElementalPoint: int
    m_iMaxElementalPoint: int
    m_iPrice: int
    m_arrPassiveSkillIds: list[int]
    m_ObtainedAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userWeaponId": self.m_szUserWeaponId,
            "weaponId": self.m_iWeaponId,
            "isFavorite": self.m_bIsFavorite,
            "isNew": self.m_bIsNew,
            "status": self.m_eStatus.value,
            "level": self.m_iLevel,
            "exp": self.m_iExp,
            "limitBreakStep": self.m_iLimitBreakStep,
            "attack": self.m_iAttack,
            "elementalPoint": self.m_iElementalPoint,
            "minAttack": self.m_iMinAttack,
            "maxAttack": self.m_iMaxAttack,
            "minElementalPoint": self.m_iMinElementalPoint,
            "maxElementalPoint": self.m_iMaxElementalPoint,
            "price": self.m_iPrice,
            "passiveSkillIds": self.m_arrPassiveSkillIds,
            "obtainedAt": self.m_ObtainedAt
        }