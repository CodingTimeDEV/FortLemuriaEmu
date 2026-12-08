from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.EAdditionalEffectType import EAdditionalEffectType
from serverfiles.types.enums.EAdditionalEffectTargetType import EAdditionalEffectTargetType
from serverfiles.types.enums.EAdditionalEffectRangeType import EAdditionalEffectRangeType

class CAdditionalEffectModel(CModel):
    m_iAdditionalEffectId: int
    m_szName: str
    m_eType: EAdditionalEffectType
    m_iValue: int
    m_iAdaptiveBonus: int
    m_arrOtherValues: list[int]
    m_eTargetType: EAdditionalEffectTargetType
    m_eRangeType: EAdditionalEffectRangeType
    m_iRange: int
    m_iDuration: int
    m_iDecorationId: int

    def toJSON(self) -> dict[str, Any]:
        return {
            "additionalEffectId": self.m_iAdditionalEffectId,
            "name": self.m_szName,
            "type": self.m_eType.value,
            "value": self.m_iValue,
            "adaptiveBonus": self.m_iAdaptiveBonus,
            "otherValues": self.m_arrOtherValues,
            "targetType": self.m_eTargetType.value,
            "rangeType": self.m_eRangeType.value,
            "range": self.m_iRange,
            "duration": self.m_iDuration,
            "decorationId": self.m_iDecorationId
        }