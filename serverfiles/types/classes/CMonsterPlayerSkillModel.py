from typing import Any

from serverfiles.types.classes.CModel import CModel

class CMonsterPlayerSkillModel(CModel):
    m_iPlayerSkillId: int
    m_iLevel: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "m_iPlayerSkillId": self.m_iPlayerSkillId,
            "m_iLevel": self.m_iLevel,
        }