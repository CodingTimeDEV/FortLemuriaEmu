from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserCharacterAdditionalDataModel(CModel):
    m_szUserCharacterId: str
    m_arrAvailablePassiveSkillIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "userCharacterId": self.m_szUserCharacterId,
            "avaiablePassiveSkillIds": self.m_arrAvailablePassiveSkillIds,
        }
