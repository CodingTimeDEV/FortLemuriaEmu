from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CMountMonsterModel import CMountMonsterModel
from serverfiles.types.classes.CModifiedQuestModel import CModifiedQuestModel

class CMountMonsterQuestDropModel(CModel):
    m_arrMountMonster: list[CMountMonsterModel]
    m_arrProbabilityTexts: list[str]
    m_arrDropQuests: list[CModifiedQuestModel]
    m_arrQuestNames: list[str]

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "mountMonster": [monster.toJSON() for monster in self.m_arrMountMonster],
            "probabilityTexts": self.m_arrProbabilityTexts,
            "dropQuests": [quest.toJSON() for quest in self.m_arrDropQuests],
            "questNames": self.m_arrQuestNames
        }
