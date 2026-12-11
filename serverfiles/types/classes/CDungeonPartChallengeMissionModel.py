from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CDungeonChallengeMissionModel import CDungeonChallengeMissionModel

class CDungeonPartChallengeMissionModel(CModel):
    m_iTaskRoomAreaId: int
    m_iTransRoomAreaId: int
    m_iRewardRoomAreaId: int
    m_ChallengeMissionDetail: CDungeonChallengeMissionModel

    def toJSON(self) -> dict[str, Any] | Any:
        if self.__eq__(self.__class__.default()):
            return None
        return {
            "taskRoomAreaId": self.m_iTaskRoomAreaId,
            "transRoomAreaId": self.m_iTransRoomAreaId,
            "rewardRoomAreaId": self.m_iRewardRoomAreaId,
            "challengeMission": self.m_ChallengeMissionDetail.toJSON()
        }
