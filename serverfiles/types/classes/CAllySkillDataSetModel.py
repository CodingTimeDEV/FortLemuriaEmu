from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CPlayerSkillModel import CPlayerSkillModel
from serverfiles.types.classes.CPlayerTapSkillModel import CPlayerTapSkillModel
from serverfiles.types.classes.CPlayerStepSkillModel import CPlayerStepSkillModel
from serverfiles.types.classes.COptionMonsterSkillModel import COptionMonsterSkillModel
from serverfiles.types.classes.CPassiveSkillModel import CPassiveSkillModel

class CAllySkillDataSetModel(CModel):
    m_arrPlayerSkills: list[CPlayerSkillModel]
    m_arrPlayerTapSkills: list[CPlayerTapSkillModel]
    m_arrPlayerStepSkills: list[CPlayerStepSkillModel]
    m_arrOptionMonsterSkills: list[COptionMonsterSkillModel]
    m_arrPassiveSkills: list[CPassiveSkillModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "playerSkills": [skill.toJSON() for skill in self.m_arrPlayerSkills],
            "playerTapSkills": [skill.toJSON() for skill in self.m_arrPlayerTapSkills],
            "playerStepSkills": [skill.toJSON() for skill in self.m_arrPlayerStepSkills],
            "optionMonsterSkills": [skill.toJSON() for skill in self.m_arrOptionMonsterSkills],
            "passiveSkills": [skill.toJSON() for skill in self.m_arrPassiveSkills]
        }