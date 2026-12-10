from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CTypeImplBaseClass import CsType
from serverfiles.types.classes.CVector3 import CVector3
from serverfiles.types.classes.CQuestFloorMasterDataSetModel import CQuestFloorMasterDataSetModel
from serverfiles.types.classes.CQuestEventDataSetModel import CQuestEventDataSetModel
from serverfiles.types.classes.CMapEnemyGroupModel import CMapEnemyGroupModel
from serverfiles.types.classes.CGimmickModel import CGimmickModel
from serverfiles.types.classes.CFieldBonusChallengeAreaModel import CFieldBonusChallengeAreaModel
from serverfiles.types.classes.CFieldBonusChallengeContainerModel import CFieldBonusChallengeContainerModel
from serverfiles.types.classes.CDungeonPartInstallationModel import CDungeonPartInstallationModel
from serverfiles.types.classes.CDungeonBonusChallengeModel import CDungeonBonusChallengeModel
from serverfiles.types.classes.CCharacterDialogModel import CCharacterDialogModel

from serverfiles.types.enums.EDungeonEnvState import EDungeonEnvState

class CQuestCurrentFloorModel(CModel):
    m_iSceneId: int
    m_iMapId: int
    m_iFloor: int
    m_bHasDestination: bool
    m_iDestinationGimmickId: int
    m_vecDestination: CVector3
    m_MasterDataSet: CQuestFloorMasterDataSetModel
    m_QuestEventDataSet: CQuestEventDataSetModel
    m_arrMapEnemyGroups: list[CMapEnemyGroupModel]
    m_arrGimmicks: list[CGimmickModel]
    m_bShrineExists: bool
    m_arrFieldBonusChallengeAreas: list[CFieldBonusChallengeAreaModel]
    m_FieldBonusChallengeContainer: CFieldBonusChallengeContainerModel
    m_arrDungeonPartInstallations: list[CDungeonPartInstallationModel]
    m_eEnvState: EDungeonEnvState
    m_arrDungeonBonusChallenges: list[CDungeonBonusChallengeModel]
    m_iSeed: int
    m_arrCharacterDialogs: list[CCharacterDialogModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "sceneId": self.m_iSceneId,
            "mapId": self.m_iMapId,
            "floor": self.m_iFloor,
            "hasDestination": self.m_bHasDestination,
            "destinationGimmickId": self.m_iDestinationGimmickId,
            "destination": self.m_vecDestination.toJSON(),
            "masterDataSet": self.m_MasterDataSet.toJSON(),
            "questEventDataSet": self.m_QuestEventDataSet.toJSON(),
            "mapEnemyGroups": [x.toJSON() for x in self.m_arrMapEnemyGroups],
            "gimmicks": [x.toJSON() for x in self.m_arrGimmicks],
            "shrineExists": self.m_bShrineExists,
            "fieldBonusChallengeAreas": [x.toJSON() for x in self.m_arrFieldBonusChallengeAreas],
            "fieldBonusChallengeContainer": self.m_FieldBonusChallengeContainer.toJSON(),
            "dungeonPartInstallations": [x.toJSON() for x in self.m_arrDungeonPartInstallations],
            "envState": self.m_eEnvState.value,
            "dungeonBonusChallenges": [x.toJSON() for x in self.m_arrDungeonBonusChallenges],
            "seed": self.m_iSeed,
            "characterDialogs": [x.toJSON() for x in self.m_arrCharacterDialogs],
        }