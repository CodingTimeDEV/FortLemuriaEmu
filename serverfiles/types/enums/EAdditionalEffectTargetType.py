from enum import Enum

class EAdditionalEffectTargetType(Enum):
	None_ = 0
	Ally = 1
	Enemy = 2
	All = 3
	MySelf = 4
	Leader = 5
	AlliesOther = 6