from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EMonsterStatus import EMonsterStatus

class CUserOptionMonsterModel(CModel):
    m_szUserId: str
    m_szOptionMonsterId: str
    m_iOptionMonsterId: int
    m_szName: str
    m_iLimitBreakStep: int
    m_iGrade: int
    m_iLevel: int
    m_iMaxLevel: int
    m_iExp: int
    m_eStatus: EMonsterStatus
    m_bIsFavorite: bool
    m_bIsNew: bool
    m_iAttack: int
    m_iElementalPoint: int
    m_ObtainedAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "optionMonsterId": self.m_szOptionMonsterId,
            "optionMonsterIdInt": self.m_iOptionMonsterId,
            "name": self.m_szName,
            "limitBreakStep": self.m_iLimitBreakStep,
            "grade": self.m_iGrade,
            "level": self.m_iLevel,
            "maxLevel": self.m_iMaxLevel,
            "exp": self.m_iExp,
            "status": self.m_eStatus.value,
            "isFavorite": self.m_bIsFavorite,
            "isNew": self.m_bIsNew,
            "attack": self.m_iAttack,
            "elementalPoint": self.m_iElementalPoint,
            "obtainedAt": self.m_ObtainedAt
        }