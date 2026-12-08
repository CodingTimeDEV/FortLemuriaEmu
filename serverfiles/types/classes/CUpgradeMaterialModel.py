from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.ERarity import ERarity
from serverfiles.types.enums.EGeneralItemType import EGeneralItemType
from serverfiles.types.enums.EWeaponType import EWeaponType

class CUpgradeMaterialModel(CModel):
    m_iUpgradeMaterialId: int
    m_szName: str
    m_szDescription: str
    m_eRarity: ERarity
    m_eGeneralItemType: EGeneralItemType
    m_eWeaponType: EWeaponType
    m_iExp: int
    m_iMoneyCost: int
    m_iPrice: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "upgradeMaterialId": self.m_iUpgradeMaterialId,
            "name": self.m_szName,
            "description": self.m_szDescription,
            "rarity": self.m_eRarity.value,
            "generalItemType": self.m_eGeneralItemType.value,
            "weaponType": self.m_eWeaponType.value,
            "exp": self.m_iExp,
            "moneyCost": self.m_iMoneyCost,
            "price": self.m_iPrice
        }