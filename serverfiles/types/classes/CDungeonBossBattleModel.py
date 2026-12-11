from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EBattleOutbreakType import EBattleOutbreakType

class CDungeonBossBattleModel(CModel):
    m_iRound: int
    m_bStartHere: bool
    m_eOutbreakType: EBattleOutbreakType

    def toJSON(self) -> dict[str, Any] | Any:
        if self.__eq__(self.__class__.default()):
            return None
        return {
            "round": self.m_iRound,
            "startHere": self.m_bStartHere,
            "outbreakType": self.m_eOutbreakType.value
        }
