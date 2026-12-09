from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CQuestEntranceRegulationContentModel import CQuestEntranceRegulationContentModel

class CQuestEntranceRegulationModel(CModel):
    m_arrContents: list[CQuestEntranceRegulationContentModel]

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "contents": [content.toJSON() for content in self.m_arrContents]
        }
