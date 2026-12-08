from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserAccessoryAdditionalDataModel(CModel):
    m_szUserAccessoryId: str
    m_arrAvailablePassiveSkillIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "userAccessoryId": self.m_szUserAccessoryId,
            "avaiablePassiveSkillIds": self.m_arrAvailablePassiveSkillIds,
        }
