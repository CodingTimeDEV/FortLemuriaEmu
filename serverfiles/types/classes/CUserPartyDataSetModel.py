from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CUserPartyModel import CUserPartyModel
from serverfiles.types.classes.CUserPartyUnitModel import CUserPartyUnitModel
from serverfiles.types.classes.CCurrentPartyActionDataSetModel import CCurrentPartyActionDataSetModel

class CUserPartyDataSetModel(CModel):
    m_arrUserParties: list[CUserPartyModel]
    m_arrUserPartyUnits: list[CUserPartyUnitModel]
    m_CurrentPartyActionDataSet: CCurrentPartyActionDataSetModel

    def toJSON(self) -> dict[str, Any]:
        return {
            "userParties": [x.toJSON() for x in self.m_arrUserParties] if self.m_arrUserParties else [],
            "userPartyUnits": [x.toJSON() for x in self.m_arrUserPartyUnits] if self.m_arrUserPartyUnits else [],
            "currentPartyActionDataSet": self.m_CurrentPartyActionDataSet.toJSON() if self.m_CurrentPartyActionDataSet else None
        }