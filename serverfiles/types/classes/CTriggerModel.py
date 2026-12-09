from typing import Any

from serverfiles.types.classes.CModel import CModel
from serverfiles.types.classes.CTriggerParamPlayableCharacterObtainModel import CTriggerParamPlayableCharacterObtainModel
from serverfiles.types.classes.CTriggerParamMountMonsterObtainModel import CTriggerParamMountMonsterObtainModel
from serverfiles.types.classes.CTriggerParamBreederRankAchieveModel import CTriggerParamBreederRankAchieveModel

from serverfiles.types.enums.ETriggerType import ETriggerType

class CTriggerModel(CModel):
    m_szMessage: str
    m_eTriggerType: ETriggerType
    m_bIsFired: bool
    m_PlayableCharacterObtain: CTriggerParamPlayableCharacterObtainModel
    m_MountMonsterObtain: CTriggerParamMountMonsterObtainModel
    m_BreederRankAchieve: CTriggerParamBreederRankAchieveModel

    def toJSON(self) -> dict[str, Any] | str:
        return {
            "message": self.m_szMessage,
            "triggerType": self.m_eTriggerType.value,
            "isFired": self.m_bIsFired,
            "playableCharacterObtain": self.m_PlayableCharacterObtain.toJSON(),
            "mountMonsterObtain": self.m_MountMonsterObtain.toJSON(),
            "breederRankAchieve": self.m_BreederRankAchieve.toJSON()
        }
