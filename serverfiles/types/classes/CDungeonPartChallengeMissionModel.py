from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CDungeonPartChallengeMissionModel import CDungeonPartChallengeMissionModel

class CDungeonPartChallengeMissionModel(CModel):
    m_iTaskRoomAreaId: int
    m_iTransRoomAreaId: int
    m_iRewardRoomAreaId: int
    m_ChallengeMissionDetail: CDungeonPartChallengeMissionModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "taskRoomAreaId": self.m_iTaskRoomAreaId,
            "transRoomAreaId": self.m_iTransRoomAreaId,
            "rewardRoomAreaId": self.m_iRewardRoomAreaId,
            "challengeMission": self.m_ChallengeMissionDetail.toJSON()
        }
