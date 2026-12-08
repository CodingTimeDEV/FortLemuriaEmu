from typing import Any

from serverfiles.types.classes.CTypeImplBaseClass import CTypeImplBaseClass

from serverfiles.types.classes.CQuestStageModel import CQuestStageModel
from serverfiles.types.classes.CQuestCurrentFloorModel import CQuestCurrentFloorModel
from serverfiles.types.classes.CQuestProgressModel import CQuestProgressModel
from serverfiles.types.classes.CQuestOtherDataModel import CQuestOtherDataModel
from serverfiles.types.classes.CMapMovingPathModel import CMapMovingPathModel

class CQuestEnterResponse(CTypeImplBaseClass):

    m_QuestStage: CQuestStageModel
    m_QuestCurrentFloor: CQuestCurrentFloorModel
    m_QuestProgress: CQuestProgressModel
    m_QuestOtherData: CQuestOtherDataModel
    m_MovingPath: CMapMovingPathModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "questStage": self.m_QuestStage.toJSON() if self.m_QuestStage else None,
            "questCurrentFloor": self.m_QuestCurrentFloor.toJSON() if self.m_QuestCurrentFloor else None,
            "questProgress": self.m_QuestProgress.toJSON() if self.m_QuestProgress else None,
            "questOtherData": self.m_QuestOtherData.toJSON() if self.m_QuestOtherData else None,
            "movingPath": self.m_MovingPath.toJSON() if self.m_MovingPath else None
        }
