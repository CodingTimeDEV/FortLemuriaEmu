from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EComboCommandType import EComboCommandType

class CPlayerSkillSlotModel(CModel):
    m_eComboCommandType: EComboCommandType
    m_iSkillId: int
    m_iSkillRank: int
    m_iSkillLevel: int
    m_iBreakPoint: int
    m_iAttackPower: int
    m_iElementalPower1: int
    m_iElementalPower2: int
    m_iElementalPower3: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "comboCommandType": self.m_eComboCommandType.value,
            "skillId": self.m_iSkillId,
            "skillRank": self.m_iSkillRank,
            "skillLevel": self.m_iSkillLevel,
            "breakPoint": self.m_iBreakPoint,
            "attackPower": self.m_iAttackPower,
            "elementalPower1": self.m_iElementalPower1,
            "elementalPower2": self.m_iElementalPower2,
            "elementalPower3": self.m_iElementalPower3
        }