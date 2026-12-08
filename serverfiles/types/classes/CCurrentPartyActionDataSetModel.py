from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.classes.CAttackActionModel import CAttackActionModel
from serverfiles.types.classes.CAdditionalEffectModel import CAdditionalEffectModel

class CCurrentPartyActionDataSetModel(CModel):
    m_arrAttackActions: list[CAttackActionModel]
    m_arrAdditionalEffects: list[CAdditionalEffectModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "attackActions": [x.toJSON() for x in self.m_arrAttackActions],
            "additionalEffects": [x.toJSON() for x in self.m_arrAdditionalEffects]
        }