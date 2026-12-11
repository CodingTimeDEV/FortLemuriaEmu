from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CVector3 import CVector3

class CMapMovingPathModel(CModel):
    m_szStartName: str
    m_vecStartPos: CVector3
    m_szEndName: str
    m_szEndDescription: str
    m_vecEndPos: CVector3
    m_arrPathControlPoints: list[CVector3]
    m_vecRootPos: CVector3
    m_flScaleFactor: float

    def toJSON(self) -> dict[str, Any] | Any:
        if self.__eq__(self.__class__.default()):
            return None
        return {
            "startName": self.m_szStartName,
            "startPos": self.m_vecStartPos.toJSON(),
            "endName": self.m_szEndName,
            "endDescription": self.m_szEndDescription,
            "endPos": self.m_vecEndPos.toJSON(),
            "pathControlPoints": [point.toJSON() for point in self.m_arrPathControlPoints],
            "rootPos": self.m_vecRootPos.toJSON(),
            "scaleFactor": self.m_flScaleFactor
        }