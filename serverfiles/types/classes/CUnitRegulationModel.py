from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUnitRegulationModel(CModel):
    m_iCharacterProfileId: int
    m_iPlayableCharacterId: int
    m_iMountMonsterId: int
    m_arrOptionMonsterIds: list[int]

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "characterProfileId": self.m_iCharacterProfileId,
            "playableCharacterId": self.m_iPlayableCharacterId,
            "mountMonsterId": self.m_iMountMonsterId,
            "optionMonsterIds": self.m_arrOptionMonsterIds
        }
