from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CGeneralItemModel import CGeneralItemModel

class CDropItemModel(CModel):
    m_arrContents: list[CGeneralItemModel]

    def toJSON(self) -> dict[str, Any]:
        return {
            "contents": [content.toJSON() for content in self.m_arrContents]
        }