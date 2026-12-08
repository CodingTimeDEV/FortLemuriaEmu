from typing import Any

from serverfiles.types.classes.CModel import CModel

class CAttackActionModel(CModel):
    m_iAttackActionId: int
    m_szName: str
    m_iAttackPower: int
    m_iBreakPower: int
    m_iWincePower: int
    m_iElementalPower: int
    m_arrAdditionalEffectIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "attackActionId": self.m_iAttackActionId,
            "name": self.m_szName,
            "attackPower": self.m_iAttackPower,
            "breakPower": self.m_iBreakPower,
            "wincePower": self.m_iWincePower,
            "elementalPower": self.m_iElementalPower,
            "additionalEffectIds": self.m_arrAdditionalEffectIds
        }