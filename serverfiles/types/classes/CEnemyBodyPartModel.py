from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CEnemyBodyPartDetailModel import CEnemyBodyPartDetailModel

from serverfiles.types.enums.EElementalType import EElementalType

class CEnemyBodyPartModel(CModel):
    m_iBreakHp: int 
    m_iPhysicalDefense: int 
    m_iMagicalDefense: int 
    m_eElementalType: EElementalType
    m_iElementalPoint: int 
    m_iPhysicalDamangeReductionRate: int 
    m_iMagicalDamangeReductionRate: int 
    m_iPhysicalBreakReductionRate: int 
    m_iMagicalBreakReductionRate: int 
    m_arrDetails: list[CEnemyBodyPartDetailModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "breakHp": self.m_iBreakHp,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicalDefense": self.m_iMagicalDefense,
            "elementalType": self.m_eElementalType.value,
            "elementalPoint": self.m_iElementalPoint,
            "physicalDamangeReductionRate": self.m_iPhysicalDamangeReductionRate,
            "magicalDamangeReductionRate": self.m_iMagicalDamangeReductionRate,
            "physicalBreakReductionRate": self.m_iPhysicalBreakReductionRate,
            "magicalBreakReductionRate": self.m_iMagicalBreakReductionRate,
            "details": [detail.toJSON() for detail in self.m_arrDetails]
        }
