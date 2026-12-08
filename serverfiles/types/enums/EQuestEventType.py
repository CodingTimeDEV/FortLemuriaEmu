from enum import Enum

class EQuestEventType(Enum):
	MultiEvent = 0
	QuestComplete = 1
	WaitEnemyDefeat = 2
	WaitEnemyPopDefeat = 3
	WaitBelowEnemyHp = 4
	ChangeEnemy = 5
	WaitBelowPlayerHp = 6
	BattleBoss = 7
	BattleBossStart = 8
	TalkCutIn = 9
	TalkCutInStart = 10
	TalkCheckPoint = 11
	TalkStart = 12
	WaitCollectItem = 13
	GimmickEnableDisable = 14
	ShowDialog = 15
	ShowDialogStart = 16
	ShowTutorial = 17
	ShowTutorialStart = 18
	Tutorial = 19
	WaitBattleBossStart = 20
	WaitDefenseSuccess = 21
	WaitTimeElapse = 22