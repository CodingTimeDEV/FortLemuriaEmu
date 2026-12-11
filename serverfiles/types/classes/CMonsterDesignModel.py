from typing import Any

from serverfiles.types.classes.CModel import CModel

class CMonsterDesignModel(CModel):
    m_szTextureName: str
    m_szColor: str
    m_flTilingX: float
    m_flTilingY: float
    m_flOffsetX: float
    m_flOffsetY: float
    m_flRotate: float
    m_flPower: float

    def toJSON(self) -> dict[str, Any] | Any:
        if self.__eq__(self.__class__.default()):
            return None
        return {
            "m_szTextureName": self.m_szTextureName,
            "m_szColor": self.m_szColor,
            "m_flTilingX": self.m_flTilingX,
            "m_flTilingY": self.m_flTilingY,
            "m_flOffsetX": self.m_flOffsetX,
            "m_flOffsetY": self.m_flOffsetY,
            "m_flRotate": self.m_flRotate,
            "m_flPower": self.m_flPower,
        }
