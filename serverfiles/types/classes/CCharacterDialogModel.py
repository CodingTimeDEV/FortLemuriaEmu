from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.ECutInFaceIconType import ECutInFaceIconType

class CCharacterDialogModel(CModel):
    m_iCharacterDialogId: int
    m_iMapId: int
    m_iCharacterId1: int
    m_szQuote1: str
    m_eFaceIconType1: ECutInFaceIconType
    m_iCharacterId2: int
    m_szQuote2: str
    m_eFaceIconType2: ECutInFaceIconType

    def toJSON(self) -> dict[str, Any]:
        return {
            "characterDialogId": self.m_iCharacterDialogId,
            "mapId": self.m_iMapId,
            "characterId1": self.m_iCharacterId1,
            "quote1": self.m_szQuote1,
            "faceIconType1": self.m_eFaceIconType1.value,
            "characterId2": self.m_iCharacterId2,
            "quote2": self.m_szQuote2,
            "faceIconType2": self.m_eFaceIconType2.value
        }
