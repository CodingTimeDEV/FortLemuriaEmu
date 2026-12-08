from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.enums.EElementalType import EElementalType

class CStatusHolderObjectModel(CModel):
    m_iStatusHolderObjectId: int
    m_szName: str
    m_szGimmickAssetName: str
    m_iModelId: int
    m_iHateId: int
    m_bIsInteractableForPlayer: bool
    m_bIsTargetForEnemy: bool
    m_bIsInteractableForEnemy: bool
    m_iHp: int
    m_iPhysicalDefense: int
    m_iMagicalDefense: int
    m_eElementalType: EElementalType
    m_iElementalPoint: int
    m_arrStates: list[int]
    m_arrStateHpPercentages: list[int]

    def toJSON(self) -> dict[str, Any]:
        return {
            "id": self.m_iId,
            "statusHolderObjectId": self.m_iStatusHolderObjectId,
            "name": self.m_szName,
            "gimmickAssetName": self.m_szGimmickAssetName,
            "modelId": self.m_iModelId,
            "hateId": self.m_iHateId,
            "isInteractableForPlayer": self.m_bIsInteractableForPlayer,
            "isTargetForEnemy": self.m_bIsTargetForEnemy,
            "isInteractableForEnemy": self.m_bIsInteractableForEnemy,
            "hp": self.m_iHp,
            "physicalDefense": self.m_iPhysicalDefense,
            "magicalDefense": self.m_iMagicalDefense,
            "elementalType": self.m_eElementalType.value,
            "elementalPoint": self.m_iElementalPoint,
            "states": self.m_arrStates,
            "stateHpPercentages": self.m_arrStateHpPercentages,
        }
