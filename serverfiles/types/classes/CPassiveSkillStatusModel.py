from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.ERarity import ERarity

class CPassiveSkillStatusModel(CModel):
    m_eRarity: ERarity
    m_iPassiveSkillId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "m_eRarity": self.m_eRarity.value,
            "m_iPassiveSkillId": self.m_iPassiveSkillId,
        }