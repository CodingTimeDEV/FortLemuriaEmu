from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EUserCharaStatus import EUserCharaStatus

class CUserCharacterModel(CModel):
    m_szUserId: str
    m_szUserCharacterId: str
    m_iPlayableCharacterId: int
    m_iLevel: int
    m_iExp: int
    m_eStatus: EUserCharaStatus
    m_iHp: int
    m_iSp: int
    m_iAttack: int
    m_iPhysicalDefense: int
    m_iMagicDefense: int
    m_iElementalPoint: int
    m_iPlayerSkillLevel: int
    m_arrPassiveSkillIds: list[int]
    m_ObtainedAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "userCharacterId": self.m_szUserCharacterId,
            "playableCharacterId": self.m_iPlayableCharacterId,
            "level": self.m_iLevel,
            "exp": self.m_iExp,
            "status": self.m_eStatus.value,
            "hp": self.m_iHp,
            "sp": self.m_iSp,
            "attack": self.m_iAttack,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicDefense": self.m_iMagicDefense,
            "elementalPoint": self.m_iElementalPoint,
            "playerSkillLevel": self.m_iPlayerSkillLevel,
            "passiveSkillIds": self.m_arrPassiveSkillIds,
            "obtainedAt": self.m_ObtainedAt,
        }