from typing import Any

from serverfiles.types.classes.CModel import CModel

class CVector3(CModel):
    m_flX: float = 0
    m_flY: float = 0
    m_flZ: float = 0

    def toJSON(self) -> Any:
        return [self.m_flX, self.m_flY, self.m_flZ]