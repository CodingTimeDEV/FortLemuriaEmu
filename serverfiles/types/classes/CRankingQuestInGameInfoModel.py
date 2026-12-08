from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EQuestDifficulty import EQuestDifficulty
from serverfiles.types.enums.ERankingQuestScheduleType import ERankingQuestScheduleType

class CRankingQuestInGameInfoModel(CModel):
    m_iRankingQuestScheduleId: int
    m_eRankingQuestScheduleType: ERankingQuestScheduleType
    m_szQuestGroupName: str
    m_eDifficulty: EQuestDifficulty
    m_ScheduleEndAt: Timestamp
    m_iPastBestTime: int
    m_iTargetTime: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "rankingQuestScheduleId": self.m_iRankingQuestScheduleId,
            "rankingQuestScheduleType": self.m_eRankingQuestScheduleType.value,
            "questGroupName": self.m_szQuestGroupName,
            "difficulty": self.m_eDifficulty.value,
            "scheduleEndAt": self.m_ScheduleEndAt,
            "pastBestTime": self.m_iPastBestTime,
            "targetTime": self.m_iTargetTime
        }