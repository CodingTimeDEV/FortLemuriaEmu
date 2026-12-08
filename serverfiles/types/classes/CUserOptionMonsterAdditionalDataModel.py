from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserOptionMonsterAdditionalDataModel(CModel):
    m_szUserOptionMonsterId: str
    m_arrAvailablePassiveSkillIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "userOptionMonsterId": self.m_szUserOptionMonsterId,
            "avaiablePassiveSkillIds": self.m_arrAvailablePassiveSkillIds,
        }
