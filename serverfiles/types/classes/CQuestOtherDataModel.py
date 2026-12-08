from typing import Any

from serverfiles.types.classes.CUserPartyDataSetModel import CUserPartyDataSetModel
from serverfiles.types.classes.CUserGeneralItemDataSetModel import CUserGeneralItemDataSetModel

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CUserAttributeModel import CUserAttributeModel
from serverfiles.types.classes.CQuestTipModel import CQuestTipModel
from serverfiles.types.classes.CRankingQuestInGameInfoModel import CRankingQuestInGameInfoModel
from serverfiles.types.classes.CQuestTalkModel import CQuestTalkModel

class CQuestOtherDataModel(CModel):
    m_UserAttribute: CUserAttributeModel
    m_arrQuestTips: list[CQuestTipModel]
    m_RankingQuestInGameInfo: CRankingQuestInGameInfoModel
    m_iMaxBreedingGrade: int
    m_arrDefenseQuestTalks: list[CQuestTalkModel]
    m_DesignatedUserPartyDataSet: CUserPartyDataSetModel
    m_UserGeneralItemDataSet: CUserGeneralItemDataSetModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "userAttribute": self.m_UserAttribute.toJSON(),
            "questTips": [x.toJSON() for x in self.m_arrQuestTips],
            "rankingQuestInGameInfo": self.m_RankingQuestInGameInfo.toJSON(),
            "maxBreedingGrade": self.m_iMaxBreedingGrade,
            "defenseQuestTalks": [x.toJSON() for x in self.m_arrDefenseQuestTalks],
            "designatedUserPartyDataSet": self.m_DesignatedUserPartyDataSet.toJSON(),
            "userGeneralItemDataSet": self.m_UserGeneralItemDataSet.toJSON()
        }