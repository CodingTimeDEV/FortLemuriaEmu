# Quest files

One file per quest: `<questId>.json` (the file name is the questId). The QuestManager reads
the file of the requested id; an id without a file gets the `default` template, so every
quest id keeps working. Edited files are picked up without a restart (a quest that is
currently running – entered, not yet cleared – keeps the version it started with).

```
quests/data/
  <questId>.json          active quests
  _templates/<name>.json  shared parts, used with  "extends": "<name>"  (default.json is the fallback)
  examples/               ready-to-copy quests, NOT loaded (copy one to ../<questId>.json)

Active: `910001001.json` (first story quest, unlocked by `homeUnlocked`). Example chain: `1_reach_destination` -> `2_goblin_*`
(the goblin quest unlocks the home + story quest via `onClear`). The folder can be changed with `QUESTS_DIR` in `config.py`
(or `MOCK_QUESTS_DIR`).
```

## Adding a quest

1. Copy an example (or any quest) to `quests/data/<questId>.json`.
2. Change what differs. Start with `"extends": "default"` and only write the differences –
   objects are merged key by key, lists are replaced.

## Layout

```json
{
  "extends": "default",
  "server":            { ... },   progression / rules (below)
  "questStage":        { ... },   CQuestStageModel
  "questCurrentFloor": { ... },   CQuestCurrentFloorModel (gimmicks, enemy groups, dungeon part, events)
  "questListEntry":    { ... }    CQuestModel, only for quests in the rank quest list
}
```

`questStage` / `questCurrentFloor` / `questListEntry` use the keys of the JSON the client receives
(`questName`, `mapEnemyGroups`, …; they are read from each type's `toJSON()`), so any member of any
type in `types/` can be set without code changes. Members that are not given keep the type default.
Unknown keys are rejected with the list of valid ones. Value formats: enums by name (`"Field"`) or
number, vectors as `[x, y, z]`, `param` blobs as JSON objects (stored as string), timestamps as
ISO strings, `null` sets a member to None.
Filled automatically when missing: `questStage.questId`, `questEvents[].questId`, and the
`questListEntry` name / episodes / clearAction / firstClearRewards (taken from the stage).

## `server` section

| key | meaning |
|---|---|
| `nextQuestId` | the quest can be cleared via `/api/quest/clear`; the account continues with this id (`0` = end) |
| `tracked` | needs a logged-in account and is remembered as the active quest (default: true with `nextQuestId`) |
| `requires` | progress flag the account must have to enter (e.g. `homeUnlocked`) |
| `onClear` | progress flags set when the quest is cleared, e.g. `{"homeUnlocked": true, "homeTutorialPending": true}` |
| `firstClearFlag` | progress flag set on the first clear; first-clear rewards (Money, CharacterExp) are granted once |
| `clearedState` | `questStage.state` once `firstClearFlag` is set (e.g. `"Cleared"`) |
| `rankGroup` | quest list group (`/api/rank-quest/list`); needs a `questListEntry` |
| `requiredMonsters` | monster master data (CMonsterModel) the quest needs in `/api/data/load` |

As soon as one quest has `nextQuestId`, accounts get a quest token (progress is stored in users.json).

Environment: only `MOCK_SKIP_PROLOGUE` and `MOCK_CUR_QUEST` (the quest id the account is in, -1 = none) remain.
