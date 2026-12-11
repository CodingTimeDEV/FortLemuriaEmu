from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EChallengeMissionDifficulty import EChallengeMissionDifficulty

class CDungeonChallengeMissionModel(CModel):
    m_iChallengeMissionId: int
    m_iTimeLimit: int
    m_eDifficulty: EChallengeMissionDifficulty
    m_iFailBrokenStatusHolderObjectCount: int
    m_iNo: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "missionId": self.m_iChallengeMissionId,
            "timeLimit": self.m_iTimeLimit,
            "difficulty": self.m_eDifficulty.value,
            "failBrokenStatusHolderObjectCount": self.m_iFailBrokenStatusHolderObjectCount,
            "no": self.m_iNo
        }
