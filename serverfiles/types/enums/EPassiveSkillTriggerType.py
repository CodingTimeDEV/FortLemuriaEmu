from enum import Enum

class EPassiveSkillTriggerType(Enum):
	CharacterElementType = 1
	MountMonsterElementType = 2
	WeaponElementType = 3
	OptionMonsterElementType = 4
	Character = 5
	MountMonster = 6
	Weapon = 7
	Accessory = 8
	OptionMonster = 9
	MountType = 10
	OptionMonsterRole = 11
	UnitSameElementType = 12
	AllSameElementType = 13
	AllMountMonsterSameElementType = 14
	AllCharacterSameElementType = 15
	NormalAttack = 1001
	PerfectDodgeAttack = 1002
	CharacterChangeAttack = 1003
	PlayerSkillDirection = 1004
	PlayerSkill = 1005
	LongTapSkill = 1006
	LeftHpGreaterThan = 1007
	LeftHpLessThan = 1008
	OtherUnitDeath = 1009
	BreakWeak = 1010
	BreakWeakAll = 1011
	Break = 1012
	CharacterChange = 1013
	PerfectDodge = 1014
	LeftHpRate = 1015
	Chain = 1016
	DefeatEnemy = 1017
	CharacterChangeBack = 1018
	QuestStart = 1020
