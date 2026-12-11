from typing import Any
from msgpack import Timestamp

from serverfiles.types.classes.CTypeImplBaseClass import CTypeImplBaseClass
from serverfiles.types.classes.CQuestEpisodeModel import CQuestEpisodeModel
from serverfiles.types.classes.CQuestClearRewardModel import CQuestClearRewardModel
from serverfiles.types.classes.CQuestEntranceRegulationModel import CQuestEntranceRegulationModel
from serverfiles.types.classes.CTriggerModel import CTriggerModel

from serverfiles.types.enums.EQuestLabel import EQuestLabel
from serverfiles.types.enums.EQuestState import EQuestState
from serverfiles.types.enums.EQuestDifficulty import EQuestDifficulty
from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.EQuestPredeterminedComponent import EQuestPredeterminedComponent
from serverfiles.types.enums.EQuestClearAction import EQuestClearAction
from serverfiles.types.enums.EQuestResetType import EQuestResetType

# TODO: Complete the implementation of CQuestModel
class CQuestModel(CTypeImplBaseClass):
    m_iQuestId: int
    m_szName: str
    m_szDescription: str
    m_eQuestLabel: EQuestLabel
    m_arrEpisodes: list[CQuestEpisodeModel]
    m_eQuestState: EQuestState
    m_iMapId: int
    m_szMapName: str
    m_iVisualImageId: int
    m_iFloor: int
    m_bCanRevive: bool
    m_iReviveCount: int
    m_iRescueCount: int
    m_eDifficulty: EQuestDifficulty
    m_iRecommendedCombatPower: int
    m_iRecommendedElementalType: EElementalType
    m_ePredeterminedComponent: EQuestPredeterminedComponent
    m_ePredeterminedComponentExpireAt: Timestamp
    m_szClearCondition: str
    m_eClearAction: EQuestClearAction
    m_iTimeLimit: int
    m_iFirstClearRankPoint: int
    m_iUsualClearRankPoint: int
    m_arrFirstClearRewards: list[CQuestClearRewardModel]
    m_arrClearRewards: list[CQuestClearRewardModel]
    m_szRegulationDescription: str
    m_arrRegulations: list[CQuestEntranceRegulationModel]
    m_arrUnlockTriggers: list[CTriggerModel]
    m_bIsUnlockPerformanceEnable: bool
    m_szLockDescription: str
    m_eResetType: EQuestResetType
    m_iAcceptableCount: int
    m_iAcceptedCount: int
    m_iClearableCount: int
    m_iClearCount: int
    m_StartAt: Timestamp
    m_EndAt: Timestamp

    def toJSON(self) -> dict[str, Any]:
        return {
            "questId": self.m_iQuestId,
            "name": self.m_szName,
            "description": self.m_szDescription,
            "label": self.m_eQuestLabel.value,
            "episodes": [ep.toJSON() for ep in self.m_arrEpisodes],
            "state": self.m_eQuestState.value,
            "mapId": self.m_iMapId,
            "mapName": self.m_szMapName,
            "visualImageId": self.m_iVisualImageId,
            "floor": self.m_iFloor,
            "canRevive": self.m_bCanRevive,
            "reviveCount": self.m_iReviveCount,
            "rescueCount": self.m_iRescueCount,
            "difficulty": self.m_eDifficulty.value,
            "recommendedCombatPower": self.m_iRecommendedCombatPower,
            "recommendedElementalType": self.m_iRecommendedElementalType.value,
            "predeterminedComponent": self.m_ePredeterminedComponent.value,
            "predeterminedComponentExpireAt": self.m_ePredeterminedComponentExpireAt,
            "clearCondition": self.m_szClearCondition,
            "clearAction": self.m_eClearAction.value,
            "timeLimit": self.m_iTimeLimit,
            "firstClearRankPoint": self.m_iFirstClearRankPoint,
            "usualClearRankPoint": self.m_iUsualClearRankPoint,
            "firstClearRewards": [reward.toJSON() for reward in self.m_arrFirstClearRewards],
            "clearRewards": [reward.toJSON() for reward in self.m_arrClearRewards],
            "regulationDescription": self.m_szRegulationDescription,
            "regulations": [reg.toJSON() for reg in self.m_arrRegulations],
            "unlockTriggers": [trigger.toJSON() for trigger in self.m_arrUnlockTriggers],
            "isUnlockPerformanceEnable": self.m_bIsUnlockPerformanceEnable,
            "lockDescription": self.m_szLockDescription,
            "resetType": self.m_eResetType.value,
            "acceptableCount": self.m_iAcceptableCount,
            "acceptedCount": self.m_iAcceptedCount,
            "clearableCount": self.m_iClearableCount,
            "clearCount": self.m_iClearCount,
            "startAt": self.m_StartAt,
            "endAt": self.m_EndAt
        }
