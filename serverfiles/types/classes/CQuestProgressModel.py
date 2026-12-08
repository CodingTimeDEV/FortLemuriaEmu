
from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CGeneralItemModel import CGeneralItemModel


class CQuestProgressModel(CModel):
    m_arrUserMountMonsterIds: list[str]
    m_arrOtherRewards: list[CGeneralItemModel]
    m_arrActivatedChallengeMissionGimmickIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "userMountMonsterIds": self.m_arrUserMountMonsterIds,
            "otherRewards": [x.toJSON() for x in self.m_arrOtherRewards],
            "activatedChallengeMissionGimmickIds": self.m_arrActivatedChallengeMissionGimmickIds
        }
    