from enum import Enum

class EEnemyGroupBehavior(Enum):
	None_ = 0
	Boss = 100
	FieldBoss = 101
	BossNotVanish = 102
	WaveBoss = 103
	MidBoss = 200
	RewardBoss = 300