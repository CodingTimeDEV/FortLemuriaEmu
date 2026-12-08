from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CUserCharacterAdditionalDataModel import CUserCharacterAdditionalDataModel
from serverfiles.types.classes.CUserMountMonsterAdditionalDataModel import CUserMountMonsterAdditionalDataModel
from serverfiles.types.classes.CUserWeaponAdditionalDataModel import CUserWeaponAdditionalDataModel
from serverfiles.types.classes.CUserOptionMonsterAdditionalDataModel import CUserOptionMonsterAdditionalDataModel
from serverfiles.types.classes.CUserAccessoryAdditionalDataModel import CUserAccessoryAdditionalDataModel

class CUnitAdditionalDataModel(CModel):
    m_szUserPartyUnitId: str
    m_UserCharacterAdditionalData: CUserCharacterAdditionalDataModel 
    m_UserMountMonsterAdditionalData: CUserMountMonsterAdditionalDataModel 
    m_UserWeaponAdditionalData: CUserWeaponAdditionalDataModel 
    m_UserOptionMonsterAdditionalDataList: list[CUserOptionMonsterAdditionalDataModel] 
    m_UserAccessoryAdditionalDataList: list[CUserAccessoryAdditionalDataModel] 

    def toJSON(self) -> dict[str, Any]:
        return {
            "userPartyUnitId": self.m_szUserPartyUnitId,
            "userCharacterAdditionalData": self.m_UserCharacterAdditionalData.toJSON(),
            "userMountMonsterAdditionalData": self.m_UserMountMonsterAdditionalData.toJSON(),
            "userWeaponAdditionalData": self.m_UserWeaponAdditionalData.toJSON(),
            "userOptionMonsterAdditionalDataList": [x.toJSON() for x in self.m_UserOptionMonsterAdditionalDataList],
            "userAccessoryAdditionalDataList": [x.toJSON() for x in self.m_UserAccessoryAdditionalDataList],
        }
