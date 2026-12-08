from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserWeaponAdditionalDataModel(CModel):
    m_szUserWeaponId: str
    m_arrAvailablePassiveSkillIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "userWeaponId": self.m_szUserWeaponId,
            "avaiablePassiveSkillIds": self.m_arrAvailablePassiveSkillIds,
        }
