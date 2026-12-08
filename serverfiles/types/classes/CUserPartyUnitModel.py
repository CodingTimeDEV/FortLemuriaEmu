from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CPlayerSkillSlotModel import CPlayerSkillSlotModel

class CUserPartyUnitModel(CModel):
    m_iUserId: int
    m_iUserPartyUnitId: int
    m_iUserPartyId: int
    m_iNo: int
    m_szUserCharacterId: str
    m_szUserWeaponId: str
    m_szUserAccessory1Id: str
    m_szUserAccessory2Id: str
    m_szLeftUserOptionMonsterId: str
    m_szRightUserOptionMonsterId: str
    m_arrPlayerSkillSlots: list[CPlayerSkillSlotModel]
    m_iUniquePlayerId: int
    m_iUniqueLeftOptionMonsterId: int
    m_iUniqueRightOptionMonsterId: int
    m_iCombatPower: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_iUserId,
            "userPartyUnitId": self.m_iUserPartyUnitId,
            "userPartyId": self.m_iUserPartyId,
            "no": self.m_iNo,
            "userCharacterId": self.m_szUserCharacterId,
            "userWeaponId": self.m_szUserWeaponId,
            "userAccessory1Id": self.m_szUserAccessory1Id,
            "userAccessory2Id": self.m_szUserAccessory2Id,
            "leftUserOptionMonsterId": self.m_szLeftUserOptionMonsterId,
            "rightUserOptionMonsterId": self.m_szRightUserOptionMonsterId,
            "playerSkillSlots": [x.toJSON() for x in self.m_arrPlayerSkillSlots],
            "uniquePlayerId": self.m_iUniquePlayerId,
            "uniqueLeftOptionMonsterId": self.m_iUniqueLeftOptionMonsterId,
            "uniqueRightOptionMonsterId": self.m_iUniqueRightOptionMonsterId,
            "combatPower": self.m_iCombatPower
        }