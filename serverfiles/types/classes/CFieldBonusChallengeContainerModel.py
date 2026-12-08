from typing import Any

from msgpack import Timestamp

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CFieldBonusChallengeModel import CFieldBonusChallengeModel
from serverfiles.types.enums.EChallengeMissionDifficulty import EChallengeMissionDifficulty
from serverfiles.types.classes.CGeneralItemModel import CGeneralItemModel

class CFieldBonusChallengeContainerModel(CModel):
    m_StartAt: Timestamp
    m_arrFieldBonusChallenges: list[CFieldBonusChallengeModel]
    m_eDifficulty: EChallengeMissionDifficulty
    m_arrRewards: list[CGeneralItemModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "startAt": self.m_StartAt,
            "fieldBonusChallenges": [challenge.toJSON() for challenge in self.m_arrFieldBonusChallenges],
            "difficulty": self.m_eDifficulty.value,
            "rewards": [reward.toJSON() for reward in self.m_arrRewards]
        }
