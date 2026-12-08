from enum import Enum

class EGimmickType(Enum):
	Warp = 0
	ForceMove = 2
	Ruin = 3
	Breakable = 4
	RecoveryObject = 5
	Npc = 6,
	StartPoint = 7
	TreasureBox = 8
	StationalDamage = 9
	Shrine = 10
	Obstacle = 12
	DamageArea = 14
	RandomTreasureBox = 15
	Egg = 16
	RandomEgg = 17
	PositionNode = 18
	StatusHolderObject = 19
	ChangeCamera = 20
	EnteringMap = 21
	PickUp = 22
	RandomPickUp = 23
	AnnihilationTrigger = 24
	Door = 101
	DungeonAnnihilation = 102
	DungeonFloorWarp = 103
	DungeonChallengeMission = 104
	DungeonWarpInFloor = 105
	DungeonBonusChallenge = 106