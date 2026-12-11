from typing import Any
from serverfiles.types.classes.CTypeImplBaseClass import CTypeImplBaseClass, CsType
from serverfiles.types.enums.EQuestType import EQuestType

class CModifiedQuestModel(CTypeImplBaseClass):
    m_szName: str
    m_eQuestType: EQuestType
    m_Quest: CsType["QuestModel"]  # lazy: CQuestModel -> ... -> CModifiedQuestModel is a cycle

    def toJSON(self) -> dict[str, Any]:
        return {
            "name": self.m_szName,
            "questType": self.m_eQuestType.name,
            "quest": self.m_Quest.toJSON()
        }