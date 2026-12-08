from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CWeaponModel import CWeaponModel
from serverfiles.types.classes.CAccessoryModel import CAccessoryModel
from serverfiles.types.classes.CMountMonsterModel import CMountMonsterModel
from serverfiles.types.classes.COptionMonsterModel import COptionMonsterModel
from serverfiles.types.classes.CMaterialModel import CMaterialModel
from serverfiles.types.classes.CLimitBreakMaterialModel import CLimitBreakMaterialModel
from serverfiles.types.classes.CUpgradeMaterialModel import CUpgradeMaterialModel
from serverfiles.types.classes.CUtilityTicketModel import CUtilityTicketModel
from serverfiles.types.classes.CPlayableCharacterModel import CPlayableCharacterModel
from serverfiles.types.classes.CDevilStoneModel import CDevilStoneModel
from serverfiles.types.classes.CStampModel import CStampModel
from serverfiles.types.classes.CQuestOnlyItemModel import CQuestOnlyItemModel
from serverfiles.types.classes.CEmblemModel import CEmblemModel
from serverfiles.types.classes.CGachaTicketModel import CGachaTicketModel
from serverfiles.types.classes.CMountMonsterEggModel import CMountMonsterEggModel
from serverfiles.types.classes.CFarmBuildingModel import CFarmBuildingModel
from serverfiles.types.classes.CItemRecipeModel import CItemRecipeModel
from serverfiles.types.classes.CTradeTicketModel import CTradeTicketModel
from serverfiles.types.classes.CMonsterModel import CMonsterModel
from serverfiles.types.classes.CCharacterModel import CCharacterModel
from serverfiles.types.classes.CCharacterProfileModel import CCharacterProfileModel
from serverfiles.types.classes.CAllySkillDataSetModel import CAllySkillDataSetModel
from serverfiles.types.classes.CFarmBuildingUpgradeModel import CFarmBuildingUpgradeModel

class CGeneralItemDataSetModel(CModel):
    m_arrWeapons: list[CWeaponModel]
    m_arrAccessories: list[CAccessoryModel]
    m_arrMountMonsters: list[CMountMonsterModel]
    m_arrOptionMonsters: list[COptionMonsterModel]
    m_arrMaterials: list[CMaterialModel]
    m_arrLimitBreakMaterials: list[CLimitBreakMaterialModel]
    m_arrUpgradeMaterials: list[CUpgradeMaterialModel]
    m_arrUtilityTickets: list[CUtilityTicketModel]
    m_arrPlayableCharacters: list[CPlayableCharacterModel] 
    m_arrDevilStones: list[CDevilStoneModel]
    m_arrStamps: list[CStampModel]
    m_arrQuestOnlyItems: list[CQuestOnlyItemModel]
    m_arrEmblems: list[CEmblemModel]
    m_arrGachaTickets: list[CGachaTicketModel]
    m_arrMountMonsterEggs: list[CMountMonsterEggModel]
    m_arrFarmBuildings: list[CFarmBuildingModel]
    m_arrItemRecipes: list[CItemRecipeModel]
    m_arrTradeTickets: list[CTradeTicketModel]
    m_arrMonsters: list[CMonsterModel]
    m_arrCharacters: list[CCharacterModel]
    m_arrCharacterProfiles: list[CCharacterProfileModel]
    m_AllySkillDataSet: CAllySkillDataSetModel
    m_arrFarmBuildingUpgrades: list[CFarmBuildingUpgradeModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "weapons": [x.toJSON() for x in self.m_arrWeapons],
            "accessories": [x.toJSON() for x in self.m_arrAccessories],
            "mountMonsters": [x.toJSON() for x in self.m_arrMountMonsters],
            "optionMonsters": [x.toJSON() for x in self.m_arrOptionMonsters],
            "materials": [x.toJSON() for x in self.m_arrMaterials],
            "limitBreakMaterials": [x.toJSON() for x in self.m_arrLimitBreakMaterials],
            "upgradeMaterials": [x.toJSON() for x in self.m_arrUpgradeMaterials],
            "utilityTickets": [x.toJSON() for x in self.m_arrUtilityTickets],
            "playableCharacters": [x.toJSON() for x in self.m_arrPlayableCharacters],
            "devilStones": [x.toJSON() for x in self.m_arrDevilStones],
            "stamps": [x.toJSON() for x in self.m_arrStamps],
            "questOnlyItems": [x.toJSON() for x in self.m_arrQuestOnlyItems],
            "emblems": [x.toJSON() for x in self.m_arrEmblems],
            "gachaTickets": [x.toJSON() for x in self.m_arrGachaTickets],
            "mountMonsterEggs": [x.toJSON() for x in self.m_arrMountMonsterEggs],
            "farmBuildings": [x.toJSON() for x in self.m_arrFarmBuildings],
            "itemRecipes": [x.toJSON() for x in self.m_arrItemRecipes],
            "tradeTickets": [x.toJSON() for x in self.m_arrTradeTickets],
            "monsters": [x.toJSON() for x in self.m_arrMonsters],
            "characters": [x.toJSON() for x in self.m_arrCharacters],
            "characterProfiles": [x.toJSON() for x in self.m_arrCharacterProfiles],
            "allySkillDataSet": self.m_AllySkillDataSet.toJSON(),
            "farmBuildingUpgrades": [x.toJSON() for x in self.m_arrFarmBuildingUpgrades]
        }
