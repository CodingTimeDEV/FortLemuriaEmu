from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CQuestEventModel import CQuestEventModel

class CQuestEventDataSetModel(CModel):
    m_arrQuestEvents: list[CQuestEventModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "questEvents": [x.toJSON() for x in self.m_arrQuestEvents] if self.m_arrQuestEvents else []
        }
