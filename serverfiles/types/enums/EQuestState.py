from enum import Enum

class EQuestState(Enum):
	None_ = 1
	Locked = 2
	WaitingDirectOpen = 3
	JustOpened = 4
	New = 5
	Accepted = 6
	Cleared = 7
