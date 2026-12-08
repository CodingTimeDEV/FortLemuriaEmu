from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CQuestTalkModel import CQuestTalkModel

from serverfiles.types.enums.EQuestEpisodeType import EQuestEpisodeType
from serverfiles.types.enums.EQuestEpisodeTiming import EQuestEpisodeTiming

class CQuestEpisodeModel(CModel):
    m_iQuestEpisodeId: int
    m_eQuestEpisodeType: EQuestEpisodeType
    m_szTitle: str
    m_iNo: int
    m_szAssetName: str
    m_eTiming: EQuestEpisodeTiming
    m_arrQuestTalks: list[CQuestTalkModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "questEpisodeId": self.m_iQuestEpisodeId,
            "questEpisodeType": self.m_eQuestEpisodeType.value,
            "title": self.m_szTitle,
            "no": self.m_iNo,
            "assetName": self.m_szAssetName,
            "timing": self.m_eTiming.value,
            "questTalks": [talk.toJSON() for talk in self.m_arrQuestTalks],
        }
