from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.ERarity import ERarity
from serverfiles.types.enums.EMountType import EMountType
from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.EMonsterVoiceCategory import EMonsterVoiceCategory

class CNewMountMonsterEncounterModel(CModel):
    m_iMonsterId: int
    m_iMountMonsterId: int
    m_szName: str
    m_eRarity: ERarity
    m_iGrade: int
    m_eMountType: EMountType
    m_eElementalType: EElementalType
    m_eVoiceCategory: EMonsterVoiceCategory
    m_iModelId: int
    m_iSequenceId: int
    m_szText: str

    def toJSON(self) -> dict[str, Any]:
        return {
            "monsterId": self.m_iMonsterId,
            "mountMonsterId": self.m_iMountMonsterId,
            "name": self.m_szName,
            "rarity": self.m_eRarity.value,
            "grade": self.m_iGrade,
            "mountType": self.m_eMountType.value,
            "elementalType": self.m_eElementalType.value,
            "voiceCategory": self.m_eVoiceCategory.value,
            "modelId": self.m_iModelId,
            "sequenceId": self.m_iSequenceId,
            "text": self.m_szText,
        }
