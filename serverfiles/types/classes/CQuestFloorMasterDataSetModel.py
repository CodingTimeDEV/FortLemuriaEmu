from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CGeneralItemDataSetModel import CGeneralItemDataSetModel
from serverfiles.types.classes.CCharacterModel import CCharacterModel

class CQuestFloorMasterDataSetModel(CModel):
    m_RewardDataSet: CGeneralItemDataSetModel
    m_arrCharacters: list[CCharacterModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "rewardDataSet": self.m_RewardDataSet.toJSON(),
            "characters": [x.toJSON() for x in self.m_arrCharacters]
        }