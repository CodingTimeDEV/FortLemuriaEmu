"""
``Quest`` = everything the QuestManager knows about one questId.

The quest content itself is held in the existing typed models from ``types/``
(``stage`` = CQuestStageModel, ``floor`` = CQuestCurrentFloorModel, ``list_entry`` = CQuestModel);
this class only adds the few server-side things the client types cannot carry
(progression, unlock rules). All of it comes from the quest file (section ``server``).
"""
from dataclasses import dataclass, field

from serverfiles.types.classes.CQuestCurrentFloorModel import CQuestCurrentFloorModel
from serverfiles.types.classes.CQuestModel import CQuestModel
from serverfiles.types.classes.CQuestStageModel import CQuestStageModel
from serverfiles.types.enums.EQuestState import EQuestState


@dataclass
class Quest:
    quest_id: int
    stage: CQuestStageModel
    floor: CQuestCurrentFloorModel
    list_entry: CQuestModel                         # rank quest list entry (optional)
    source: str = ""                                # file the quest was read from
    # ── server side (section "server" of the quest file)
    next_quest_id: int = -1                         # None = cannot be cleared via quest/clear
    tracked: bool = False                           # needs an account, is remembered as the active quest
    requires: str = ''                              # account progress flag that must be true to enter
    cleared_state: EQuestState = EQuestState.None_  # state once the first clear happened
    first_clear_flag: str = ''                      # progress key set on the first clear
    on_clear: dict = field(default_factory=dict)    # progress flags set by every clear
    rank_group: int = -1                            # quest list group (/api/rank-quest/list)
    required_monsters: list = field(default_factory=list)   # CMonsterModel rows (data/load Type=19)

    @property
    def name(self) -> str:
        return self.stage.m_szQuestName

    @property
    def group_name(self) -> str:
        return self.stage.m_szQuestGroupName

    @property
    def first_clear_rewards(self) -> list:
        return self.stage.m_arrFirstClearRewards

    def state_for(self, cleared: bool) -> int:
        if cleared and self.cleared_state is not None:
            return self.cleared_state.value
        return self.stage.m_eState.value
