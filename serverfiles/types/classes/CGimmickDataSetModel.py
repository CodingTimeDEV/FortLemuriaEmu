from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CAdditionalEffectModel import CAdditionalEffectModel
from serverfiles.types.classes.CStatusHolderObjectModel import CStatusHolderObjectModel

class CGimmickDataSetModel(CModel):
    m_arrAdditionalEffects: list[CAdditionalEffectModel]
    m_arrStatusHolderObjects: list[CStatusHolderObjectModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "additionalEffects": [effect.toJSON() for effect in self.m_arrAdditionalEffects],
            "statusHolderObjects": [obj.toJSON() for obj in self.m_arrStatusHolderObjects],
        }
