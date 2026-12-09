from typing import Any

from serverfiles.types.classes.CModel import CModel

class CTriggerParamBreederRankAchieveModel(CModel):
    m_szName: str
    m_iIconId: int

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "name": self.m_szName,
            "iconId": self.m_iIconId
        }
