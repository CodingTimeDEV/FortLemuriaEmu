from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserMountMonsterAdditionalDataModel(CModel):
    m_szUserMountMonsterId: str
    m_arrAvailablePassiveSkillIds: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "userMountMonsterId": self.m_szUserMountMonsterId,
            "avaiablePassiveSkillIds": self.m_arrAvailablePassiveSkillIds,
        }
