from typing import Any

from serverfiles.types.classes.CModel import CModel

class CEnemyBodyPartDetailModel(CModel):
    m_szName: str
    m_bIsTargetable: bool

    def toJSON(self) -> dict[str, Any]:
        return {
            "name": self.m_szName,
            "isTargetable": self.m_bIsTargetable
        }