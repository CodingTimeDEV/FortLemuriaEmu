from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.ECutInFaceIconType import ECutInFaceIconType

class CQuestTalkModel(CModel):
    m_iCharacterId: int
    m_iCharacterIconId: int
    m_eFaceIconType: ECutInFaceIconType
    m_szName: str
    m_szText: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "characterId": self.m_iCharacterId,
            "characterIconId": self.m_iCharacterIconId,
            "faceIconType": self.m_eFaceIconType.value,
            "name": self.m_szName,
            "text": self.m_szText
        }