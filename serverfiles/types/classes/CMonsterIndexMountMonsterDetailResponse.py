from typing import Any
from serverfiles.types.classes.CPlayerSkillModel import CPlayerSkillModel
from serverfiles.types.classes.CModifiedQuestModel import CModifiedQuestModel
from serverfiles.types.classes.CMountMonsterModel import CMountMonsterModel
from serverfiles.types.classes.CMonsterModel import CMonsterModel
from serverfiles.types.classes.CMonsterDescriptionModel import CMonsterDescriptionModel
from serverfiles.types.enums.EMonsterTrainedStatusType import EMonsterTrainedStatusType
from serverfiles.types.classes.CTypeImplBaseClass import CTypeImplBaseClass
from serverfiles.types.classes.CPassiveSkillModel import CPassiveSkillModel
from serverfiles.types.classes.CMountMonsterThumbnailModel import CMountMonsterThumbnailModel
    
class CMonsterIndexMountMonsterDetailResponse(CTypeImplBaseClass):
    m_MountMonster: CMountMonsterModel
    m_Monster: CMonsterModel
    m_arrDropQuests: list[CModifiedQuestModel]
    m_arrDescriptions: list[CMonsterDescriptionModel]
    m_arrStrongStatusTypes: list[EMonsterTrainedStatusType]
    m_arrWeakStatusTypes: list[EMonsterTrainedStatusType]
    m_arrDefaultPlayerSkills: list[CPlayerSkillModel]
    m_arrRareDefaultPlayerSkills: list[CPlayerSkillModel]
    m_arrDefaultPassiveSkills: list[CPassiveSkillModel]
    m_arrParentMountMonsterThumbnails1: list[CMountMonsterThumbnailModel]
    m_arrParentMountMonsterThumbnails2: list[CMountMonsterThumbnailModel]
    m_bHasOtherBreedingRecipe: bool

    def toJSON(self):
        return {
            "mountMonster": self.m_MountMonster.toJSON(),
            "monster": self.m_Monster.toJSON(),
            "dropQuests": [quest.toJSON() for quest in self.m_arrDropQuests],
            "descriptions": [desc.toJSON() for desc in self.m_arrDescriptions],
            "strongStatusTypes": [status.value for status in self.m_arrStrongStatusTypes],
            "weakStatusTypes": [status.value for status in self.m_arrWeakStatusTypes],
            "defaultPlayerSkills": [skill.toJSON() for skill in self.m_arrDefaultPlayerSkills],
            "rareDefaultPlayerSkills": [skill.toJSON() for skill in self.m_arrRareDefaultPlayerSkills],
            "defaultPassiveSkills": [skill.toJSON() for skill in self.m_arrDefaultPassiveSkills],
            "parentMountMonsterThumbnails1": [thumb.toJSON() for thumb in self.m_arrParentMountMonsterThumbnails1],
            "parentMountMonsterThumbnails2": [thumb.toJSON() for thumb in self.m_arrParentMountMonsterThumbnails2],
            "hasOtherBreedingRecipe": self.m_bHasOtherBreedingRecipe
        }