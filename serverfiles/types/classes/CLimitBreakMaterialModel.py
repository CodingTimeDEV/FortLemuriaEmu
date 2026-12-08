from typing import Any
from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.ELimitBreakMaterialType import ELimitBreakMaterialType
from serverfiles.types.enums.ERarity import ERarity

class CLimitBreakMaterialModel(CModel):
    m_iLimitBreakMaterialId: int
    m_szName: str
    m_szDescription: str
    m_eType: ELimitBreakMaterialType
    m_eRarity: ERarity
    m_szBaseImage: str
    m_iIconId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "limitBreakMaterialId": self.m_iLimitBreakMaterialId,
            "name": self.m_szName,
            "description": self.m_szDescription,
            "type": self.m_eType.value,
            "rarity": self.m_eRarity.value,
            "baseImage": self.m_szBaseImage,
            "iconId": self.m_iIconId
        }