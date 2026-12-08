from typing import Any


from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CUserAttributeModel import CUserAttributeModel
from serverfiles.types.classes.CCurrentGoldModel import CCurrentGoldModel
from serverfiles.types.classes.CUserWeaponModel import CUserWeaponModel
from serverfiles.types.classes.CUserAccessoryModel import CUserAccessoryModel
from serverfiles.types.classes.CUserMountMonsterModel import CUserMountMonsterModel
from serverfiles.types.classes.CUserMaterialModel import CUserMaterialModel
from serverfiles.types.classes.CUserLimitBreakMaterialModel import CUserLimitBreakMaterialModel
from serverfiles.types.classes.CUserUpgradeMaterialModel import CUserUpgradeMaterialModel
from serverfiles.types.classes.CUserCharacterModel import CUserCharacterModel
from serverfiles.types.classes.CUserUtilityTicketModel import CUserUtilityTicketModel
from serverfiles.types.classes.CUserDevilStoneModel import CUserDevilStoneModel
from serverfiles.types.classes.CUserStampModel import CUserStampModel
from serverfiles.types.classes.CUserEmblemModel import CUserEmblemModel
from serverfiles.types.classes.CUserGachaTicketModel import CUserGachaTicketModel
from serverfiles.types.classes.CUserFarmBuildingModel import CUserFarmBuildingModel
from serverfiles.types.classes.CUserTradeTicketModel import CUserTradeTicketModel
from serverfiles.types.classes.CGeneralItemDataSetModel import CGeneralItemDataSetModel
from serverfiles.types.classes.CUserMountMonsterEggStatusModel import CUserMountMonsterEggStatusModel

class CUserGeneralItemDataSetModel(CModel):
    m_UserAttribute: CUserAttributeModel
    m_CurrentGold: CCurrentGoldModel
    m_arrUserWeapons: list[CUserWeaponModel]
    m_arrUserAccessories: list[CUserAccessoryModel]
    m_arrUserMountMonsters: list[CUserMountMonsterModel]
    m_arrUserMaterials: list[CUserMaterialModel]
    m_arrUserLimitBreakMaterials: list[CUserLimitBreakMaterialModel]
    m_arrUserUpgradeMaterials: list[CUserUpgradeMaterialModel]
    m_arrUserCharacters: list[CUserCharacterModel]
    m_arrUserUtilityTickets: list[CUserUtilityTicketModel]
    m_arrUserDevilStones: list[CUserDevilStoneModel]
    m_arrUserStamps: list[CUserStampModel]
    m_arrUserEmblems: list[CUserEmblemModel]
    m_arrUserGachaTickets: list[CUserGachaTicketModel]
    m_arrUserFarmBuildings: list[CUserFarmBuildingModel]
    m_arrUserTradeTickets: list[CUserTradeTicketModel]
    m_GeneralItemDataSet: CGeneralItemDataSetModel
    m_UserMountMonsterEggStatus: CUserMountMonsterEggStatusModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "userAttribute": self.m_UserAttribute.toJSON(),
            "currentGold": self.m_CurrentGold.toJSON(),
            "userWeapons": [x.toJSON() for x in self.m_arrUserWeapons],
            "userAccessories": [x.toJSON() for x in self.m_arrUserAccessories]
        }