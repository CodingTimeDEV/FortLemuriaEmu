from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CVector3 import CVector3
from serverfiles.types.classes.CDungeonGateConnectionModel import CDungeonGateConnectionModel
from serverfiles.types.classes.CMapEnemyGroupModel import CMapEnemyGroupModel
from serverfiles.types.classes.CGimmickModel import CGimmickModel
from serverfiles.types.classes.CDungeonPartChallengeMissionModel import CDungeonPartChallengeMissionModel
from serverfiles.types.classes.CDungeonBossBattleModel import CDungeonBossBattleModel

class CDungeonPartInstallationModel(CModel):
    m_iAreaId: int
    m_vecPosition: CVector3
    m_iAngleY: int
    m_bIsFloorEntrance: bool
    m_iDungeonPartId: int
    m_szDungeonPartName: str
    m_iVisualId: int
    m_iEventId: int
    m_arrGateConnections: list[CDungeonGateConnectionModel]
    m_arrMapEnemyGroups: list[CMapEnemyGroupModel]
    m_arrGimmicks: list[CGimmickModel]
    m_ChallengeMission: CDungeonPartChallengeMissionModel
    m_BossBattle: CDungeonBossBattleModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "areaId": self.m_iAreaId,
            "position": self.m_vecPosition.toJSON(),
            "angleY": self.m_iAngleY,
            "isFloorEntrance": self.m_bIsFloorEntrance,
            "dungeonPartId": self.m_iDungeonPartId,
            "dungeonPartName": self.m_szDungeonPartName,
            "visualId": self.m_iVisualId,
            "eventId": self.m_iEventId,
            "gateConnections": [gate.toJSON() for gate in self.m_arrGateConnections],
            "mapEnemyGroups": [group.toJSON() for group in self.m_arrMapEnemyGroups],
            "gimmicks": [gimmick.toJSON() for gimmick in self.m_arrGimmicks],
            "challengeMission": self.m_ChallengeMission.toJSON(),
            "bossBattle": self.m_BossBattle.toJSON()
        }
