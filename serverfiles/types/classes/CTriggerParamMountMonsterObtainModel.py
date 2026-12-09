from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.classes.CMountMonsterQuestDropModel import CMountMonsterQuestDropModel

class CTriggerParamMountMonsterObtainModel(CModel):
    m_ObtainTargetMountMonsterQuestDrop: CMountMonsterQuestDropModel
    m_arrBreedTargetMountMonsterQuestDrops: list[CMountMonsterQuestDropModel]

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "obtainTargetMountMonsterQuestDrop": self.m_ObtainTargetMountMonsterQuestDrop.toJSON(),
            "breedTargetMountMonsterQuestDrops": [drop.toJSON() for drop in self.m_arrBreedTargetMountMonsterQuestDrops]
        }
