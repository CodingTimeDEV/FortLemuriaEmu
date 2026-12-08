from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.EQuestEventType import EQuestEventType

class CQuestEventModel(CModel):
    m_iQuestEventId: int
    m_iQuestId: int
    m_eQuestEventType: EQuestEventType
    m_szParam: str
    m_bIsActive: bool
    m_iNextQuestEventId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "questEventId": self.m_iQuestEventId,
            "questId": self.m_iQuestId,
            "questEventType": self.m_eQuestEventType.name if self.m_eQuestEventType else None,
            "param": self.m_szParam,
            "isActive": self.m_bIsActive,
            "nextQuestEventId": self.m_iNextQuestEventId
        }
