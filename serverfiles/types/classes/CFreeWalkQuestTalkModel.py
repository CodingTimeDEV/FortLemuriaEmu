from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CQuestTalkModel import CQuestTalkModel

class CFreeWalkQuestTalkModel(CModel):
    m_arrTriggerEnemyIds: list[int]
    m_QuestStartTalk: CQuestTalkModel
    m_BattleStartTalk: CQuestTalkModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "triggerEnemyIds": self.m_arrTriggerEnemyIds,
            "questStartTalk": self.m_QuestStartTalk.toJSON(),
            "battleStartTalk": self.m_BattleStartTalk.toJSON()
        }
