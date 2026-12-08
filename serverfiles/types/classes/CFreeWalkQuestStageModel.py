from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CFreeWalkQuestTalkModel import CFreeWalkQuestTalkModel

from serverfiles.types.enums.EFreeWalkQuestBoostType import EFreeWalkQuestBoostType

class CFreeWalkQuestStageModel(CModel):
    m_FreeWalkQuestTalks: list[CFreeWalkQuestTalkModel]
    m_iEnemyRunAwayTime: int
    m_iBoostTime: int
    m_arrBoostTypes: list[EFreeWalkQuestBoostType]
    m_BoostExpireAt: Timestamp
    m_bIsBoostStartReady: bool
    m_bManySameEnemyPops: bool
    m_ManySameEnemyPopExpireAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "freeWalkQuestTalks": [talk.toJSON() for talk in self.m_FreeWalkQuestTalks],
            "enemyRunAwayTime": self.m_iEnemyRunAwayTime,
            "boostTime": self.m_iBoostTime,
            "boostTypes": [boostType.value for boostType in self.m_arrBoostTypes],
            "boostExpireAt": self.m_BoostExpireAt,
            "isBoostStartReady": self.m_bIsBoostStartReady,
            "manySameEnemyPops": self.m_bManySameEnemyPops,
            "manySameEnemyPopExpireAt": self.m_ManySameEnemyPopExpireAt
        }
