from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.EQuestTipDisplayCondition import EQuestTipDisplayCondition

class CQuestTipModel(CModel):
    m_eDisplayCondition: EQuestTipDisplayCondition
    m_szDialogName: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "displayCondition": self.m_eDisplayCondition.value,
            "dialogName": self.m_szDialogName
        }