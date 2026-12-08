from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EDevilStoneSize import EDevilStoneSize

class CDevilStoneModel(CModel):
    m_iDevilStoneId: int
    m_szName: str
    m_szDescription: str
    m_eSize: EDevilStoneSize
    m_iMonsterModelId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "devilStoneId": self.m_iDevilStoneId,
            "name": self.m_szName,
            "description": self.m_szDescription,
            "size": self.m_eSize.value,
            "monsterModelId": self.m_iMonsterModelId
        }