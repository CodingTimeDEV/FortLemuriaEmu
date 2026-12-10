from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CQuestClearRewardModel import CQuestClearRewardModel
from serverfiles.types.classes.CQuestClearActionDetailModel import CQuestClearActionDetailModel
from serverfiles.types.classes.CQuestEpisodeModel import CQuestEpisodeModel
from serverfiles.types.classes.CEnemyDataSetModel import CEnemyDataSetModel
from serverfiles.types.classes.CGimmickDataSetModel import CGimmickDataSetModel
from serverfiles.types.classes.CGeneralItemDataSetModel import CGeneralItemDataSetModel
from serverfiles.types.classes.CReviveConfigModel import CReviveConfigModel
from serverfiles.types.classes.CUnitAdditionalDataModel import CUnitAdditionalDataModel
from serverfiles.types.classes.CFreeWalkQuestStageModel import CFreeWalkQuestStageModel
from serverfiles.types.classes.CQuestEnteringMapModel import CQuestEnteringMapModel
from serverfiles.types.classes.CNpcHelperModel import CNpcHelperModel

from serverfiles.types.enums.EQuestType import EQuestType
from serverfiles.types.enums.EQuestStageType import EQuestStageType
from serverfiles.types.enums.EMapType import EMapType
from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.EAttackType import EAttackType
from serverfiles.types.enums.EQuestIgnorePerformance import EQuestIgnorePerformance
from serverfiles.types.enums.EQuestState import EQuestState
from serverfiles.types.enums.EQuestClearAction import EQuestClearAction
from serverfiles.types.enums.ETutorialType import ETutorialType
from serverfiles.types.enums.EDungeonVisualType import EDungeonVisualTypeModel

class CQuestStageModel(CModel):
    m_iQuestId: int
    m_szQuestGroupName: str
    m_szQuestName: str
    m_eQuestType: EQuestType
    m_eStageType: EQuestStageType
    m_eMapType: EMapType
    m_szMapName: str
    m_eRecommendedElementalType: EElementalType
    m_eRecommendedAttackType: EAttackType
    m_arrFirstClearRewards: list[CQuestClearRewardModel]
    m_arrClearRewards: list[CQuestClearRewardModel]
    m_eState: EQuestState
    m_iFloorCount: int
    m_szClearCondition: str
    m_eClearAction: EQuestClearAction
    m_ClearActionDetail: CQuestClearActionDetailModel
    m_iTimeLimit: int
    m_arrEpisodes: list[CQuestEpisodeModel]
    m_arrIgnorePerformances: list[EQuestIgnorePerformance]
    m_iBgmId: int
    m_iMidBossBgmId: int
    m_iBossBgmId: int
    m_iEnvironmentalSoundId: int
    m_iDefaultStartWarpId: int
    m_EnemyDataSet: CEnemyDataSetModel
    m_GimmickDataSet: CGimmickDataSetModel
    m_ObtainableItemDataSet: CGeneralItemDataSetModel
    m_ReviveConfig: CReviveConfigModel
    m_arrUnitAdditionalDataList: list[CUnitAdditionalDataModel]
    m_arrTutorialTypes: list[ETutorialType]
    m_FreeWalkQuestStage: CFreeWalkQuestStageModel
    m_eVisualType: EDungeonVisualTypeModel
    m_iVisualPresetId: int
    m_szClientAssignedValues: str
    m_EnteringMap: CQuestEnteringMapModel
    m_iWholeSeed: int
    m_arrNpcHelpers: list[CNpcHelperModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "questId": self.m_iQuestId,
            "questGroupName": self.m_szQuestGroupName,
            "questName": self.m_szQuestName,
            "questType": self.m_eQuestType.value,
            "stageType": self.m_eStageType.value,
            "mapType": self.m_eMapType.value,
            "mapName": self.m_szMapName,
            "recommendedElementalType": self.m_eRecommendedElementalType.value,
            "recommendedAttackType": self.m_eRecommendedAttackType.value,
            "firstClearRewards": [x.toJSON() for x in self.m_arrFirstClearRewards],
            "clearRewards": [x.toJSON() for x in self.m_arrClearRewards],
            "state": self.m_eState.value,
            "floorCount": self.m_iFloorCount,
            "clearCondition": self.m_szClearCondition,
            "clearAction": self.m_eClearAction.value,
            "clearActionDetail": self.m_ClearActionDetail.toJSON(),
            "timeLimit": self.m_iTimeLimit,
            "episodes": [episode.toJSON() for episode in self.m_arrEpisodes],
            "ignorePerformances": [performance.value for performance in self.m_arrIgnorePerformances],
            "bgmId": self.m_iBgmId,
            "midBossBgmId": self.m_iMidBossBgmId,
            "bossBgmId": self.m_iBossBgmId,
            "environmentalSoundId": self.m_iEnvironmentalSoundId,
            "defaultStartWarpId": self.m_iDefaultStartWarpId,
            "enemyDataSet": self.m_EnemyDataSet.toJSON(),
            "gimmickDataSet": self.m_GimmickDataSet.toJSON(),
            "obtainableItemDataSet": self.m_ObtainableItemDataSet.toJSON(),
            "reviveConfig": self.m_ReviveConfig.toJSON(),
            "unitAdditionalDataList": [x.toJSON() for x in self.m_arrUnitAdditionalDataList],
            "tutorialTypes": [x.value for x in self.m_arrTutorialTypes],
            "freeWalkQuestStage": self.m_FreeWalkQuestStage.toJSON(),
            "visualType": self.m_eVisualType.value,
            "visualPresetId": self.m_iVisualPresetId,
            "clientAssignedValues": self.m_szClientAssignedValues,
            "enteringMap": self.m_EnteringMap.toJSON(),
            "wholeSeed": self.m_iWholeSeed,
            "npcHelpers": [x.toJSON() for x in self.m_arrNpcHelpers],
        }
