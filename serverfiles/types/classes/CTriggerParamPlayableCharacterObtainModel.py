from typing import Any

from serverfiles.types.classes.CModel import CModel

class CTriggerParamPlayableCharacterObtainModel(CModel):
    m_iPlayableCharacterId: str

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "playableCharacterId": self.m_iPlayableCharacterId
        }
