from typing import Any

from serverfiles.types.classes.CTypeImplBaseClass import CTypeImplBaseClass

from serverfiles.types.enums.EElementalType import EElementalType
from serverfiles.types.enums.ERarity import ERarity
from serverfiles.types.enums.EMountType import EMountType

class CCharacterThumbnailModel(CTypeImplBaseClass):
    m_iCharacterIconId: int
    m_eRarity: ERarity
    m_eMountType: EMountType
    m_eElementalType: EElementalType

    def toJSON(self) -> dict[str, Any]:
        return {
            "characterIconId": self.m_iCharacterIconId,
            "rarity": self.m_eRarity.value if self.m_eRarity else None,
            "mountType": self.m_eMountType.value if self.m_eMountType else None,
            "elementalType": self.m_eElementalType.value if self.m_eElementalType else None
        }