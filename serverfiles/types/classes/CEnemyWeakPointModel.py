from typing import Any

from serverfiles.types.classes.CModel import CModel

from serverfiles.types.enums.EMountType import EMountType
from serverfiles.types.enums.EComboCommandType import EComboCommandType

class CEnemyWeakPointModel(CModel):
    m_iNo: int 
    m_iWeakPointHp: int 
    m_eMountType: EMountType
    m_eWeakCommandType: EComboCommandType

    def toJSON(self) -> dict[str, Any]:
        return {
            "no": self.m_iNo,
            "weakPointHp": self.m_iWeakPointHp,
            "mountType": self.m_eMountType.value,
            "weakCommandType": self.m_eWeakCommandType.value
        }