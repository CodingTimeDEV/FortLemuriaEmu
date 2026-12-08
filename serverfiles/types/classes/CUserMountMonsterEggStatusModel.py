from typing import Any

from serverfiles.types.classes.CModel import CModel

class CUserMountMonsterEggStatusModel(CModel):
    m_szUserId: str
    m_iEggCount: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "userId": self.m_szUserId,
            "eggCount": self.m_iEggCount,
        }