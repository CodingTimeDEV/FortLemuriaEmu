# Volzerk – bisher bekannte Quests

Stand: 5. Dezember 2026. Diese Übersicht beschreibt den lokalen Mock und die bisherigen Untersuchungen, nicht vollständig rekonstruierte Original-Serverdaten. Die Analysehistorie steht in [boot_analysis.md](boot_analysis.md), die Implementierung in [mock_server.py](../test/mock_server.py).

**Evidenz:** „Beobachtet“ bedeutet im Testspiel bzw. vom Nutzer bestätigt; „Mock“ bezeichnet gesetzte oder geschätzte Werte; „unbekannt“ bedeutet nicht wiedergewonnen. Die Zuordnung der Goblin-Quest und ihrer Folgequest zu den IDs 900001101 und 900001102 ist eine funktionierende Testzuordnung, keine gesicherte Originalzuordnung. Die IDs 1 und 12345 aus alten Experimenten/Tests sind Platzhalter, keine identifizierten Originalquests.

## Überblick

| Quest-ID | Einordnung | Stand und Folge |
|---|---|---|
| 900001109 | Young Fina / Prolog-Start | Im Client als `YOUNG_FINA_QUEST_ID` hinterlegt. Mock: Weg zum Drachen und geschätzter Abschluss-Checkpoint → 900001101. |
| 900001101 | Goblin-Kampf | Experimentelle Zuordnung: Dungeon mit drei Schwert-Goblins; Mock → 900001102. |
| 900001102 | Folge / offene Tutorialwelt | Experimentelle Zuordnung: Episode 005, Waldkarte, Untersuchungsbasis und Übergang zur Farm. |
| 910001001 | Erste Episode auf der Farm | Synthetische Mock-ID; Questmenü, Originalszene und Abschluss im isolierten Spiel getestet. |
| 100010102 | Client-Konstante `LAST_QUEST_ID` | Im Client und Bundle-Index vorhanden; Name, Inhalt und tatsächliche Bedeutung im Ablauf sind nicht geklärt. |
| Weitere 1.062 IDs | Bundle-Predownload-Namen | Im Anhang aufgeführt; Inhalte, Werte und Reihenfolge sind bisher nicht bestimmt. |

Die Quest-Abschnitte unten enthalten die aktuell bekannten Werte. Ein Bundle-Name allein belegt weder Questinhalt noch Reihenfolge oder die vollständige Menge aller Quests.

## Gemeinsame Mock-Einstellungen und Ablauf

Die folgende **experimentelle** PowerShell-Konfiguration beschreibt den zuletzt verwendeten Ablauf. Sie muss im selben Prozess gesetzt werden, der den Mock startet. Sie verändert beim echten Questabschluss den zum authentifizierten Konto gehörenden gespeicherten Fortschritt. `MOCK_CUR_QUEST` ist nur ein Fallback: bereits gespeichertes `currentQuestId` eines verifizierten Kontos hat Vorrang. Den Spielstand nicht ungeprüft überschreiben.

```powershell
$env:MOCK_SKIP_PROLOGUE = '0'
$env:MOCK_CUR_QUEST = '900001109'
$env:MOCK_QUEST_MAP = '20010130101'
$env:MOCK_QUEST_MAP_ID = '20010120101'
$env:MOCK_QUEST_START_POSITION = '[-14,1.3,-10]'
$env:MOCK_QUEST_START_ROTATION = '[0,159,0]'
$env:MOCK_VIDEO_LANGUAGE_FALLBACK = '1'
$env:MOCK_QUEST_TRANSITIONS = '{"900001109":{"nextQuestId":900001101,"checkpoint":{"position":[1.71,0.704,-45],"size":[8,4,8]}},"900001101":{"nextQuestId":900001102,"objective":"goblin"}}'
$env:MOCK_QUEST_PROLOGUE_EPISODES = '{"900001101":"1_000_001_001","900001102":"1_000_001_005"}'
$env:MOCK_QUEST_FIELD_OVERRIDES = '{"900001102":{"map":20010110101,"mapId":20010110101,"startPosition":[69,-8,-287],"startRotation":[0,30,0]}}'
```

Diese Variablen konfigurieren den Serverstart, nicht rückwirkend einen laufenden Prozess. [restart_mock.ps1](../test/restart_mock.ps1) setzt lediglich das Feld-Override für 900001102 als Standard, wenn es noch nicht gesetzt ist; es setzt **nicht** die restliche obige Konfiguration. Der laufende isolierte Testserver kann andere Umgebungswerte und eine separate Spielstandskopie verwenden. Spiel und Server werden hierdurch nicht automatisch neu gestartet.

- Ohne `MOCK_SKIP_PROLOGUE=0` kann der Prolog übersprungen werden; User-Flag `ClearPrologue` hat Typ 7.
- `quest/enter` liefert Stage, Floor, Events und ggf. Episoden; `quest/clear` liefert und speichert die konfigurierte nächste Quest. Ein `nextQuestId` von 0 führt auf den Home-Zweig und ist kein Nachweis für das originale Prologende.
- Konfigurierte Quest-Eintritte und -Abschlüsse benötigen im Mock einen kontospezifischen Bearer; Clear benötigt zusätzlich einen `Idempotency-Key`. Die aktive Quest liegt pro Konto im Prozessspeicher, nach Server-Neustart ist ein neuer Quest-Eintritt nötig. Der Mock ist nicht für nicht vertrauenswürdige Clients gedacht.
- Standard-Warp: `defaultStartWarpId=1`, Gimmick-Typ 7, Parameter `WarpId=1`; `relativePosition` und `relativeRotation` sind dreiteilige Vektoren. Die obigen Feldwerte gelten global, außer wenn ein Quest-Override oder die Goblin-Dungeon-Konfiguration sie ersetzt.
- Gemeinsame Mock-Stage-Defaults: `questType=1`, `stageType=1`, `mapType=2`, `floorCount=1`, `state=1`, `timeLimit=0`; `movingPath=null`. Für die Goblin-Quest siehe deren Überschreibungen.

## 900001109 – Young Fina, Drachenfeld

**Beobachtet:** Der Client behandelt diese ID speziell (`YOUNG_FINA_QUEST_ID`); das erste Prologvideo wurde im Test abgespielt. Nutzer bestätigte Steuerung, Startbereich und Übergang zur nächsten Zwischensequenz. Der Mock-Clear führte zu einer Anfrage für 900001101. Ob diese Folge im Original identisch war, ist offen.

| Wert | Aktuelle Testkonfiguration |
|---|---|
| `questId` / nächste ID | `900001109` → `900001101` |
| Feldszene `enteringMap.mapSceneId`, `floor.sceneId` | `20010130101` |
| `floor.mapId` | `20010120101` |
| Warp-Position / Rotation | `[-14,1.3,-10]` / `[0,159,0]` |
| Checkpoint | Position `[1.71,0.704,-45]`, Größe `[8,4,8]` |
| Quest-Events | ID 1, Typ 11 `TalkCheckPoint`, aktiv → ID 2, Typ 1 `QuestComplete`, zunächst inaktiv |
| Checkpoint-Parameter | `Rot=[0,0,0]`, `CollisionType=1`, `ColliderCenter=[0,0,0]`, `QuestEpisodeId=0`, `StartTransType=0`, `EndTransType=0` |

Szene, Map-ID, Checkpoint und Folgequest sind experimentell; insbesondere ist der Checkpoint nicht als Original-Trigger belegt. Der Client-Zweig startet beim Abschluss der Quest das zweite Opening-Video. `MOCK_VIDEO_LANGUAGE_FALLBACK=1` aktiviert den verwendeten Video-Fallback.

## 900001101 – Schwert-Goblins

**Beobachtet:** Die Arena und die Reihenfolge ein Goblin, danach zwei Goblins funktionieren laut Nutzer. Der Zielindikator wurde im Spiel mit 0/3 und 1/3 beobachtet. Goblins nähern sich und greifen an. Die Quest-ID, diverse Kampfwerte und die genaue Original-Arena bleiben Kandidaten.

| Wert | Aktuelle Testkonfiguration |
|---|---|
| `questId` / nächste ID | `900001101` → `900001102` |
| Transition | `objective="goblin"`; ohne `field:true` ist der Dungeon aktiv |
| Stage | `stageType=2`, `mapType=3`, `visualType=1`, `visualPresetId=2`, `bgmId=58`, `clearCondition="Defeat 3 Sword Goblins"` |
| Zielanzeige | `clearAction=4` (`DefeatEnemies`), `clearActionDetail.enemyIds=[200200110]`, `enemyCount=3` |
| Dungeon-Szene / Floor-Map | `3001011410003` / `3001011410003` |
| Eingangs-Feldkarte | `mapSceneId=20010120101`, `mapType=2`, `mapLocationId=101`, `buildingType=1` |
| Dungeon-Part | `dungeonPartId=101200000000000026`, `dungeonPartName=DG1012_bossroom01_G01_01`, `visualId=1012`, `areaId=1`, `isFloorEntrance=true` |
| Eingangsgimmick | ID 7001, Typ 21, Map `20010120101`, Position `[0,0,-15]`, Rotation `[0,0,0]`, `PointId=1` |
| Dungeon-Warp | ID 7002, Typ 7, Map `3001011410003`, Position/Rotation `[0,0,0]`, `WarpId=1` |
| Gegner | `enemyId=monsterId=originalMonsterId=enemyAiId=200200110`; Modell/Motion `1007001`, Sequenz `200200110`, Name `Sword Goblin` |
| Pro Goblin | Level 1, HP **30**, `breakable=true`, `breakHp=100`, Angriff 10, physische/magische Verteidigung 5, Skalierung 1 |
| Gegner-AI | `battleRange=5`, `searchRange=20`, `personalSpace=2`, `fieldOfView=180`, `searchOperationType=1`, `hateId=1` |
| Angriffe | Drei Mock-Slashes: `enemyActionId=2002001101..2002001103`, `attackId` und `attackActionId=1..3`, `attackType=1`, `range=3`, `attackPower=10`; `breakPower=1`, `wincePower=1` |
| Eingangs-Episode | `1_000_001_001`, Quest-Episode `type=1`, `timing=1`, `questEpisodeId=900001101` als Mock-Platzhalter |

Die Gruppen stehen im Dungeon-Part, nicht im Floor: Gruppe 1 mit Unique-ID 1 bei `[0,0,9]`; Gruppe 2 mit Unique-IDs 2 und 3 bei `[-5,0,5]` und `[5,0,5]`, `popType=2`. Jedes `popCount=1`. Ablauf:

1. Event 1, Typ 2: `WaitEnemyDefeat`, Gruppe 1, Count 1, aktiv.
2. Event 2, Typ 5: `ChangeEnemy`, `PopGroupIds=[2]`, `EraseGroupIds=[]`.
3. Event 3, Typ 2: `WaitEnemyDefeat`, Gruppe 2, Count 2.
4. Event 4, Typ 1: `QuestComplete`.

Die Werte sind Mock-Daten; HP 30 wurde ausdrücklich für den aktuellen Test gewünscht, nicht aus dem Original bestimmt. `MOCK_GOBLIN_INSTANT_COMPLETE=1` verkürzt die Kette zu einem besiegten Goblin und Questabschluss und ist nur ein Testschalter. Ob Angriffe der Goblins die Spieler-HP korrekt reduzieren, ist offen. Der Nutzer nannte 6 bis 9 Schaden pro Spielertreffer als Originalreferenz; `minAttackPower=180` und `maxAttackPower=270` sind eine Schätzung, nicht abschließend gegen diese Spanne verifiziert.

Die getestete Spieler-Ausstattung: Fina `characterId=1001`, `modelId=49`, `iconId=49`, `playableCharacterId=1`; `weaponId=1`, `modelId=120003`, `weaponType=1` (gelbliches Schwert); `mountMonsterId=1`, `monsterId=101001610` und zugehöriges `MonsterModel` mit Modell-, Motion- und Sequenz-ID `101001610`. Das Reitmonster hat im Mock `baseHp=181`, `baseSp=80`. Diese Werte und die übrigen Mock-Stats sind keine gesicherten Original-Serverdaten.

Für die Spieler-Steuerung liefert der Mock bei `data/load?Type=24` nun vier Step-Skills (`type=1..4`, IDs 1–4, `mountType=1`, `playerSkillId=1`). Zuvor waren drei der vier Step-Attack-Slots leer; ein Test beobachtete, dass der Step-Modus nach Doppel-W aktiv blieb. Mit vier Slots wurde dessen Deaktivierung beobachtet; der Nutzer bestätigte anschließend das gewünschte Verhalten im Spiel. Die gemeinsamen Skill-IDs sind ein Mock-Näherungswert. Siehe Teil 40 der [Analyse](boot_analysis.md).

**Questabschluss:** Der Nutzer erwartet WIN → fliehende Goblins → offene Welt. Im Test fehlt WIN weiterhin. Der beobachtete Prolog-Clear-Pfad ruft nicht die reguläre `ResultVictoryScene` auf. Die Ursache und der originale Auslöser sind ungeklärt.

## 900001102 – Folge und offene Welt

**Beobachtet:** Der Nutzer bestätigte die Goblin-Flucht-Cutscene und den Übergang nach dem Kampf; die ursprüngliche getestete Folgekarte war falsch. Die Zuordnung dieser Quest zur Originalfolge ist nicht gesichert.

| Wert | Aktuelle Testkonfiguration |
|---|---|
| `questId` | `900001102` |
| Szene / Map-ID | `20010110101` / `20010110101` |
| Startposition / Rotation | `[69,-8,-287]` / `[0,30,0]`, vom Nutzer ermittelt |
| Start-Warp | Typ 7, `WarpId=1`, Position und Rotation aus dem Quest-Feld-Override |
| Episode | `1_000_001_005`, am **Eintritt dieser Folgequest** als `type=1`, `timing=1`; `questEpisodeId=900001102` ist ein Mock-Platzhalter |
| Ziel / Events | Experimentell: `reach_destination`, Text `Head to the investigation base`, Checkpoint `[-22.49,-4.91,-92.06]`; optional Episode 006 am Checkpoint |
| Nächste Quest | Originalwert unbekannt; Testwert 0 führt mit dem Home-Fade-Workaround zur Farm. |

In einem Test ohne die Episode blieb nach dem Clear der Bildschirm schwarz; mit der Episode lief die Folge-Cutscene. Die Ursache ist damit nicht vollständig geklärt und die Episode-Zuordnung ist keine wiedergewonnene Original-Serverantwort. Ein `epilogueEpisode` an 900001101 führte in einem Test zu Schwarzbild; nicht mit der oben verwendeten Prolog-Episode an 900001102 verwechseln.

Eine frühere gemessene Position `[65.60,-9.28,-298.51]` / Yaw etwa `194°` wurde im isolierten Test unverändert übernommen. Die vom Nutzer zuletzt angegebenen Werte `[69,-8,-287]` / `[0,30,0]` sind im Startskript hinterlegt, aber noch nicht durch einen erneuten Spawn visuell verifiziert. Bei früheren Versuchen auf Szene `20010120101` zeigten mehrere Punkte nur Himmel/Wasser; daraus folgt nicht, dass die gesamte Szene unbrauchbar ist.

Die experimentelle Destination-Konfiguration wird nur aktiviert, wenn sie als zusätzlicher Eintrag in `MOCK_QUEST_TRANSITIONS` gesetzt wird:

```json
{"900001102":{"nextQuestId":0,"objective":"reach_destination","description":"Head to the investigation base","checkpoint":{"position":[-22.49,-4.91,-92.06],"size":[4,4,4]},"checkpointEpisode":{"questEpisodeId":900001103,"assetName":"1_000_001_006"}}}
```

Die Collidergröße, die Episode-ID und `nextQuestId=0` sind Testannahmen. Das Ziel verwendet `clearAction=3`; der aktive Checkpoint nutzt `CollisionType=2` (leuchtender Zylinder). Ein zusätzlicher inaktiver Checkpoint ohne Episode liefert dem Client dieselbe Zielposition für die Entfernungsanzeige. Blaue Raute und 22-m-Anzeige waren im isolierten Spieltest gleichzeitig sichtbar. Die Szenenübergänge verwenden einen Fade statt der kurz sichtbaren Karte; dies wurde beim Übergang zwischen den Farmsequenzen getestet. Ein vollständiger Ladebildschirm wird dabei nicht angezeigt.

Nach einer Test-Teleportation in den Checkpoint starteten Farm-Dialogsequenzen mit Episode 006. Ohne Korrektur blieb nach `/api/farm/top` eine Schwarzblende aktiv. Der optionale Workaround in [play_mock.py](../test/play_mock.py) und [home_fade_fix.py](../test/home_fade_fix.py) gibt sie für das erste Home-Tutorial gezielt zur Laufzeit frei; der Mock liefert dafür kontospezifisch `tutorialTypes=[14]`. Im isolierten Test waren nach den Szenen die Farm und das gewünschte Popup sichtbar; nach OK erschien die Aufforderung, das Menü zu öffnen. Der weitere Tutorialabschluss ist noch nicht durchgehend geprüft. Typ 25 startet ein anderes Farm-Tutorial. Details und Voraussetzungen stehen in Teil 45 der [Analyse](boot_analysis.md). **Nicht mit dem echten Spielstand verwenden:** Beim Abschluss schreibt `nextQuestId=0` den Questfortschritt auf 0.

## 910001001 – Erste Farm-Episode: Vertrag

**Beobachtet:** Das Original-Asset `1_001_001_001` zeigt zunächst Fina am Questboard und danach das Gespräch mit Wendy in ihrem mit Büchern ausgestatteten Zimmer. Das Original-Vorschaubild ist `ui/questmenu/questmenumapimage/410101`. In einem isolierten Spieltest öffnete sich die Questansicht mit diesem Bild, 0 %, den passenden Symbolen und Mengen 500 und 75; `Read` startete beide Szenen. Der Abschluss zeigte die Belohnungen und kehrte zurück. Beim Wiederholen blieben die gespeicherten Beträge unverändert.

| Wert | Implementierung / Evidenz |
|---|---|
| Quest-ID / Gruppe | `910001001` / `910001`: **synthetische Mock-IDs**, Originalwerte unbekannt |
| Voraussetzung | `MOCK_FIRST_HOME_TUTORIAL=1` und `questProgress.homeUnlocked=true` des authentifizierten Kontos |
| Rangdaten | `selectedDifficulty=1`, `ranks=[{difficulty:1,rank:1,currentRankQuestGroupId:910001}]` |
| Menü | `POST /api/rank-quest/list` mit `{"questGroupId":910001}`; Titel und Beschreibung sind englische Mock-Texte |
| Quest | `state=5` neu bzw. `7` abgeschlossen, `clearAction=2` (ReadEpisode), `visualImageId=410101` |
| Episode | `questEpisodeId=910001001` synthetisch, `type=3` (Main), `timing=1`, `assetName="1_001_001_001"` |
| Stage | `questType=1`, `stageType=4`, `clearAction=2`; Start über `POST /api/quest/enter` |
| Erstbelohnungen | `type=4` Money, `count=500`; `type=3` CharacterExp, `count=75` |
| Fortschritt | `firstStoryCleared`, `storyMoney`, `storyCharacterExp` in der isolierten Accountdatei; erster Clear und Wiederholungen sind kontospezifisch |

Der Mock vergibt die Erstbelohnungen nur einmal und verwendet beim Clear weiterhin den `Idempotency-Key`. Der Prozentwert bleibt derzeit auch nach dem Abschluss bei 0, da die vollständige originale Episodengruppe und ihre Berechnung nicht bekannt sind. Weitere Episoden werden dadurch nicht freigeschaltet. Die Tests starteten direkt mit einer Kopie des erreichten Home-Spielstands; der komplette neue Ablauf vom Prolog bis zu dieser Episode wurde nicht erneut durchgespielt.

Auszug der dekodierten MessagePack-Antwort von `/api/rank-quest/list` (weitere Felder kommen aus den Client-Modellen):

```json
{
  "title": "Episode 1",
  "questProgressPercentage": 0.0,
  "quests": [{
    "questId": 910001001,
    "name": "1  First... a Signature?",
    "state": 5,
    "visualImageId": 410101,
    "clearAction": 2,
    "episodes": [{"questEpisodeId": 910001001, "type": 3, "no": 1,
                  "assetName": "1_001_001_001", "timing": 1, "questTalks": []}],
    "firstClearRewards": [
      {"clearReward": {"type": 4, "id": 0, "count": 500, "param": ""}, "isHidden": false},
      {"clearReward": {"type": 3, "id": 0, "count": 75, "param": ""}, "isHidden": false}
    ]
  }]
}
```

## 100010102 – `LAST_QUEST_ID`

Die Konstante ist im Client als `QuestManager.LAST_QUEST_ID=100010102` gefunden und es existiert ein passender Quest-Predownload-Eintrag. Inhalt, Karte, Bedingungen, benötigte Serverwerte und tatsächliche Position in einer Questkette sind unbekannt. Die Bezeichnung allein beweist weder, dass diese Quest im Mock spielbar ist, noch welchen Abschluss sie auslöst.

## JSON-Response-Schema der Quest-Endpunkte

Der Mock überträgt die Antworten tatsächlich als **MessagePack** (`Content-Type: application/msgpack`), nicht als JSON. Die folgenden JSON-Schemata und Beispiele zeigen die entsprechende dekodierte Datenstruktur. Sie beschreiben den aktuellen Mock, nicht die unbekannten Originalantworten. Die JSON-Schemata prüfen nur die oberste Ebene; die vollständigen verschachtelten Feldstrukturen der drei hier konfigurierten Quests stehen in den anschließenden Beispielen. Ein Beispielwert, `null` oder ein leeres Array beweist nicht, welche weiteren Werte der Originalserver zuließ.

### Quest-Eintritt: `POST /api/quest/enter` und `POST /api/tutorial/quest-enter`

Beide Routen verwenden im Mock denselben Handler. Die Anfrage enthält beispielsweise `{"questId":900001101}` als MessagePack-Objekt. Die Antwortfelder stammen aus den Cpp2IL-Modellen `QuestEnterResponse` bzw. `TutorialQuestEnterResponse`; im Mock ist `movingPath` immer `null`.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": ["questStage", "questCurrentFloor", "questProgress", "questOtherData", "movingPath"],
  "properties": {
    "questStage": {"type": "object", "description": "QuestStageModel: Einstellungen, Ziele, Episoden, Gegnerdaten und Eingangs-Map"},
    "questCurrentFloor": {"type": "object", "description": "QuestCurrentFloorModel: Szene, Map, Events, Gimmicks und Dungeon-Parts"},
    "questProgress": {"type": "object", "description": "QuestProgressModel"},
    "questOtherData": {"type": "object", "description": "QuestOtherDataModel"},
    "movingPath": {"type": "null", "description": "Im aktuellen Mock nicht verwendet"}
  }
}
```

Wichtige verschachtelte Felder: `questStage.questId`, `stageType`, `mapType`, `enteringMap`, `clearAction`, `clearActionDetail`, `episodes`, `enemyDataSet`; `questCurrentFloor.sceneId`, `mapId`, `questEventDataSet.questEvents`, `gimmicks` und `dungeonPartInstallations`. Event- und Gimmick-`param` sind **Strings, die JSON enthalten**, keine eingebetteten JSON-Objekte. Im Dungeon befinden sich die Goblin-Gruppen unter `dungeonPartInstallations[].mapEnemyGroups`.

### Quest-Abschluss: `POST /api/quest/clear`

Der Mock benötigt für den Abschluss ein verifiziertes Konto, eine zuvor eingetretene konfigurierte Quest und einen `Idempotency-Key`. Der Request selbst enthält laut bisheriger Untersuchung keine Quest-ID auf oberster Ebene. Die nächsten Quest-IDs stehen in `questResult.userCurrentQuest.questId` und `questResult.nextQuest.questId`.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": ["questReward", "questResult", "movingPath", "tutorialTypes", "userFlags", "retryableQuest", "showInAppReview"],
  "properties": {
    "questReward": {"type": "object", "description": "QuestRewardModel"},
    "questResult": {"type": "object", "description": "QuestResultModel mit userCurrentQuest und nextQuest"},
    "movingPath": {"type": "null"},
    "tutorialTypes": {"type": "array", "items": {"type": "integer"}},
    "userFlags": {"type": "array", "items": {"type": "object"}},
    "retryableQuest": {"type": "object", "description": "QuestModel mit Mock-Defaultwerten"},
    "showInAppReview": {"type": "boolean"}
  }
}
```

`questReward.characterQuestCompleteReward`, `rankingQuestTargetTimeClearReward` und `userGeneralItemDataSet` sowie `questResult.specialResult` und `rankingQuestClearResult` sind im aktuellen Mock `null`. `showInAppReview` steuert den In-App-Review-Zweig, nicht nachgewiesen die WIN-Einblendung. Bei Fehlern sendet der Mock ein MessagePack-Objekt der Form `{"message":"…","code":401,"type":0}` mit dem entsprechenden HTTP-Status; je nach Fehler sind unter anderem 400, 401, 409 oder 500 möglich.

### Vollständige JSON-Beispiele des aktuellen Mocks

Die folgenden Beispiele wurden direkt aus den Mock-Handlern mit der oben dokumentierten Konfiguration und einem rein synthetischen Testkonto erzeugt; es erfolgte kein Zugriff auf den tatsächlichen Spielstand. `userId="1"` und Zeitstempel sind Platzhalter. Datumsfelder variieren bei jeder Erzeugung. Für die Beispiele wurden weder der laufende Server noch das Spiel beeinflusst. Das erste Clear-Beispiel zeigt 900001101 → 900001102; für 900001109 → 900001101 unterscheiden sich im Ergebnis mindestens die beiden genannten Quest-IDs. Für 900001102 ist kein Clear konfiguriert.

#### Quest-Enter 900001109

```json
{
  "questStage": {
    "questId": 900001109,
    "questGroupName": "Prologue",
    "questName": "Prologue",
    "questType": 1,
    "stageType": 1,
    "mapType": 2,
    "mapName": "",
    "recommendedElementalType": 0,
    "recommendedAttackType": 0,
    "firstClearRewards": [],
    "clearRewards": [],
    "state": 1,
    "floorCount": 1,
    "clearCondition": "",
    "clearAction": 0,
    "clearActionDetail": {
      "enemyIds": [],
      "enemyCount": 0,
      "generalItems": [],
      "gimmickId": 0,
      "enemyWaves": [],
      "failBrokenCount": 0
    },
    "timeLimit": 0,
    "episodes": [],
    "ignorePerformances": [],
    "bgmId": 0,
    "midBossBgmId": 0,
    "bossBgmId": 0,
    "environmentalSoundId": 0,
    "defaultStartWarpId": 1,
    "enemyDataSet": {
      "enemies": [],
      "attackActions": [],
      "additionalEffects": [],
      "newMountMonsterEncounters": [],
      "mountMonsterEnemies": []
    },
    "gimmickDataSet": {
      "additionalEffects": [],
      "statusHolderObjects": []
    },
    "obtainableItemDataSet": {
      "weapons": [],
      "accessories": [],
      "mountMonsters": [],
      "optionMonsters": [],
      "materials": [],
      "limitBreakMaterials": [],
      "upgradeMaterials": [],
      "utilityTickets": [],
      "playableCharacters": [],
      "devilStones": [],
      "stamps": [],
      "questOnlyItems": [],
      "emblems": [],
      "gachaTickets": [],
      "mountMonsterEggs": [],
      "farmBuildings": [],
      "itemRecipes": [],
      "tradeTickets": [],
      "monsters": [],
      "characters": [],
      "characterProfiles": [],
      "allySkillDataSet": {
        "playerSkills": [],
        "playerTapSkills": [],
        "playerStepSkills": [],
        "optionMonsterSkills": [],
        "passiveSkills": []
      },
      "farmBuildingUpgrades": []
    },
    "reviveConfig": {
      "utilityTicketId": 0,
      "maxReviveCount": 0,
      "maxRescueCount": 0,
      "needNums": [],
      "timeLimitSec": 0,
      "isUnlimited": false
    },
    "unitAdditionalDataList": [],
    "tutorialTypes": [],
    "freeWalkQuestStage": {
      "freeWalkQuestTalks": [],
      "enemyRunAwayTime": 0,
      "boostTime": 0,
      "boostTypes": [],
      "boostExpireAt": "2026-12-04T04:39:30Z",
      "isBoostStartReady": false,
      "manySameEnemyPops": false,
      "manySameEnemyPopExpireAt": "2026-12-04T04:39:30Z"
    },
    "visualType": 0,
    "visualPresetId": 0,
    "clientAssignedValues": "",
    "enteringMap": {
      "mapSceneId": 20010130101,
      "mapType": 2,
      "mapLocationId": 0,
      "mapName": "",
      "bgmId": 0,
      "enteringMapGimmick": {
        "gimmickId": 0,
        "areaId": 0,
        "gimmickType": 0,
        "relativePosition": [
          0.0,
          0.0,
          0.0
        ],
        "relativeRotation": [
          0.0,
          0.0,
          0.0
        ],
        "additionalEffectIds": [],
        "param": "",
        "mapId": 0,
        "defaultEnable": false,
        "description": ""
      },
      "buildingType": 0
    },
    "wholeSeed": 0,
    "npcHelpers": []
  },
  "questCurrentFloor": {
    "sceneId": 20010130101,
    "mapId": 20010120101,
    "floor": 1,
    "hasDestination": false,
    "destinationGimmickId": 0,
    "destination": [
      0.0,
      0.0,
      0.0
    ],
    "masterDataSet": {
      "rewardDataSet": {
        "weapons": [],
        "accessories": [],
        "mountMonsters": [],
        "optionMonsters": [],
        "materials": [],
        "limitBreakMaterials": [],
        "upgradeMaterials": [],
        "utilityTickets": [],
        "playableCharacters": [],
        "devilStones": [],
        "stamps": [],
        "questOnlyItems": [],
        "emblems": [],
        "gachaTickets": [],
        "mountMonsterEggs": [],
        "farmBuildings": [],
        "itemRecipes": [],
        "tradeTickets": [],
        "monsters": [],
        "characters": [],
        "characterProfiles": [],
        "allySkillDataSet": {
          "playerSkills": [],
          "playerTapSkills": [],
          "playerStepSkills": [],
          "optionMonsterSkills": [],
          "passiveSkills": []
        },
        "farmBuildingUpgrades": []
      },
      "characters": []
    },
    "questEventDataSet": {
      "questEvents": [
        {
          "questEventId": 1,
          "questId": 900001109,
          "questEventType": 11,
          "param": "{\"Pos\": {\"x\": 1.71, \"y\": 0.704, \"z\": -45}, \"Rot\": {\"x\": 0, \"y\": 0, \"z\": 0}, \"CollisionType\": 1, \"ColliderCenter\": {\"x\": 0, \"y\": 0, \"z\": 0}, \"ColliderSize\": {\"x\": 8, \"y\": 4, \"z\": 8}, \"QuestEpisodeId\": 0, \"StartTransType\": 0, \"EndTransType\": 0}",
          "isActive": true,
          "nextQuestEventId": 2
        },
        {
          "questEventId": 2,
          "questId": 900001109,
          "questEventType": 1,
          "param": "{}",
          "isActive": false,
          "nextQuestEventId": 0
        }
      ]
    },
    "mapEnemyGroups": [],
    "gimmicks": [
      {
        "gimmickId": 1,
        "areaId": 0,
        "gimmickType": 7,
        "relativePosition": [
          -14,
          1.3,
          -10
        ],
        "relativeRotation": [
          0,
          159,
          0
        ],
        "additionalEffectIds": [],
        "param": "{\"WarpId\": 1, \"FadeParamName\": \"\", \"Name\": \"start\", \"IsFreeWalkQuestAvailable\": false}",
        "mapId": 20010120101,
        "defaultEnable": true,
        "description": ""
      }
    ],
    "shrineExists": false,
    "fieldBonusChallengeAreas": [],
    "fieldBonusChallengeContainer": {
      "startAt": "2026-12-04T04:39:30Z",
      "fieldBonusChallenges": [],
      "difficulty": 0,
      "rewards": []
    },
    "dungeonPartInstallations": [],
    "envState": 0,
    "dungeonBonusChallenges": [],
    "seed": 0,
    "characterDialogs": []
  },
  "questProgress": {
    "userMountMonsterIds": [],
    "otherRewards": [],
    "activatedChallengeMissionGimmickIds": []
  },
  "questOtherData": {
    "userAttribute": {
      "userId": "",
      "userAttributeId": "",
      "personalCode": "",
      "name": "",
      "message": "",
      "gender": 0,
      "mainUserCharacterId": "",
      "money": 0,
      "maxWeaponNum": 0,
      "maxAccessoryNum": 0,
      "maxMountMonsterNum": 0,
      "maxOptionMonsterNum": 0,
      "characterExp": 0,
      "freeWalkPoint": 0,
      "mountMonsterDeckNo": 0,
      "currentPartyNo": 0,
      "userProgressContents": [],
      "mapType": 0,
      "mapId": 0,
      "dungeonId": 0,
      "bossDropBonusExpireAt": "2026-12-04T04:39:30Z",
      "wasBossDropBonusEnableAsLastDungeonEnter": false,
      "characterThumbnail": {
        "characterIconId": 0,
        "rarity": 0,
        "mountType": 0,
        "elementalType": 0
      },
      "emblem": {
        "emblemId": 0,
        "name": "",
        "description": "",
        "rarity": 0,
        "imageId": 0,
        "text": "",
        "isOpenConditionPublic": false,
        "openCondition": ""
      },
      "privacySettings": 0,
      "canTrackAd": false
    },
    "questTips": [],
    "rankingQuestInGameInfo": {
      "rankingQuestScheduleId": 0,
      "rankingQuestScheduleType": 0,
      "questGroupName": "",
      "difficulty": 0,
      "scheduleEndAt": "2026-12-04T04:39:30Z",
      "pastBestTime": 0,
      "targetTime": 0
    },
    "maxBreedingGrade": 0,
    "defenseQuestTalks": [],
    "designatedUserPartyDataSet": {
      "userParties": [],
      "userPartyUnits": [],
      "currentPartyActionDataSet": {
        "attackActions": [],
        "additionalEffects": []
      }
    },
    "userGeneralItemDataSet": {
      "userAttribute": {
        "userId": "",
        "userAttributeId": "",
        "personalCode": "",
        "name": "",
        "message": "",
        "gender": 0,
        "mainUserCharacterId": "",
        "money": 0,
        "maxWeaponNum": 0,
        "maxAccessoryNum": 0,
        "maxMountMonsterNum": 0,
        "maxOptionMonsterNum": 0,
        "characterExp": 0,
        "freeWalkPoint": 0,
        "mountMonsterDeckNo": 0,
        "currentPartyNo": 0,
        "userProgressContents": [],
        "mapType": 0,
        "mapId": 0,
        "dungeonId": 0,
        "bossDropBonusExpireAt": "2026-12-04T04:39:30Z",
        "wasBossDropBonusEnableAsLastDungeonEnter": false,
        "characterThumbnail": {
          "characterIconId": 0,
          "rarity": 0,
          "mountType": 0,
          "elementalType": 0
        },
        "emblem": {
          "emblemId": 0,
          "name": "",
          "description": "",
          "rarity": 0,
          "imageId": 0,
          "text": "",
          "isOpenConditionPublic": false,
          "openCondition": ""
        },
        "privacySettings": 0,
        "canTrackAd": false
      },
      "currentGold": {
        "userId": "",
        "gold": 0,
        "paidGold": 0,
        "freeGold": 0
      },
      "userWeapons": [],
      "userAccessories": [],
      "userMountMonsters": [],
      "userOptionMonsters": [],
      "userMaterials": [],
      "userLimitBreakMaterials": [],
      "userUpgradeMaterials": [],
      "userCharacters": [],
      "userUtilityTickets": [],
      "userDevilStones": [],
      "userStamps": [],
      "userEmblems": [],
      "userGachaTickets": [],
      "userFarmBuildings": [],
      "userTradeTickets": [],
      "generalItemDataSet": {
        "weapons": [],
        "accessories": [],
        "mountMonsters": [],
        "optionMonsters": [],
        "materials": [],
        "limitBreakMaterials": [],
        "upgradeMaterials": [],
        "utilityTickets": [],
        "playableCharacters": [],
        "devilStones": [],
        "stamps": [],
        "questOnlyItems": [],
        "emblems": [],
        "gachaTickets": [],
        "mountMonsterEggs": [],
        "farmBuildings": [],
        "itemRecipes": [],
        "tradeTickets": [],
        "monsters": [],
        "characters": [],
        "characterProfiles": [],
        "allySkillDataSet": {
          "playerSkills": [],
          "playerTapSkills": [],
          "playerStepSkills": [],
          "optionMonsterSkills": [],
          "passiveSkills": []
        },
        "farmBuildingUpgrades": []
      },
      "userMountMonsterEggStatus": {
        "userId": "",
        "eggCount": 0
      }
    }
  },
  "movingPath": null
}
```

#### Quest-Enter 900001101

```json
{
  "questStage": {
    "questId": 900001101,
    "questGroupName": "Prologue",
    "questName": "Prologue",
    "questType": 1,
    "stageType": 2,
    "mapType": 3,
    "mapName": "",
    "recommendedElementalType": 0,
    "recommendedAttackType": 0,
    "firstClearRewards": [],
    "clearRewards": [],
    "state": 1,
    "floorCount": 1,
    "clearCondition": "Defeat 3 Sword Goblins",
    "clearAction": 4,
    "clearActionDetail": {
      "enemyIds": [
        200200110
      ],
      "enemyCount": 3,
      "generalItems": [],
      "gimmickId": 0,
      "enemyWaves": [],
      "failBrokenCount": 0
    },
    "timeLimit": 0,
    "episodes": [
      {
        "questEpisodeId": 900001101,
        "type": 1,
        "title": "",
        "no": 0,
        "assetName": "1_000_001_001",
        "timing": 1,
        "questTalks": []
      }
    ],
    "ignorePerformances": [],
    "bgmId": 58,
    "midBossBgmId": 0,
    "bossBgmId": 0,
    "environmentalSoundId": 0,
    "defaultStartWarpId": 1,
    "enemyDataSet": {
      "enemies": [
        {
          "enemyId": 200200110,
          "name": "Sword Goblin",
          "monsterId": 200200110,
          "originalMonsterId": 200200110,
          "monsterType": 0,
          "scaleFactor": 1.0,
          "playerTargetScaleFactor": 1.0,
          "breakable": false,
          "wince": 0,
          "pushBackType": 0,
          "blowCondition": 0,
          "hateId": 1,
          "enemyAiId": 200200110,
          "controlTargetMonsterSpecies": [],
          "elementalType": 0,
          "iconId": 0,
          "weakPointHp": 0,
          "impression": 0,
          "poisonResistance": 0,
          "highPoisonResistance": 0,
          "deadlyPoisonResistance": 0,
          "adhesionResistance": 0,
          "paralysisResistance": 0,
          "freezeResistance": 0,
          "sleepResistance": 0,
          "oblivionResistance": 0,
          "fearResistance": 0,
          "angerResistance": 0,
          "incinerationResistance": 0,
          "easyBreakPower": 0,
          "easyBreakAttackType": 0,
          "easyBreakMountType": 0,
          "easyBreakElementalType": 0,
          "easyBreakCommandType": 0,
          "easyBreakPlayerSkill": null,
          "enemyAi": {
            "enemyAiId": 200200110,
            "aiId": 200200110,
            "battleRange": 5,
            "searchRange": 20,
            "personalSpace": 2,
            "fieldOfView": 180,
            "searchOperationType": 1,
            "isLeadable": false,
            "ignoresStatusHolderObject": false
          },
          "enemyActions": [
            {
              "ids": [],
              "index": 0,
              "enemyActionId": 2002001101,
              "name": "Slash 1",
              "description": "",
              "attackType": 1,
              "range": 3,
              "attackPower": 10,
              "elementalType1": 0,
              "elementalPower1": 0,
              "elementalType2": 0,
              "elementalPower2": 0,
              "elementalType3": 0,
              "elementalPower3": 0,
              "damageReductionToOptionMonster": 0,
              "isAttackSpeedUpEnable": false,
              "attackId": 1,
              "attackActionIds": [
                1
              ],
              "additionalEffectIds": [],
              "bulletIds": []
            },
            {
              "ids": [],
              "index": 0,
              "enemyActionId": 2002001102,
              "name": "Slash 2",
              "description": "",
              "attackType": 1,
              "range": 3,
              "attackPower": 10,
              "elementalType1": 0,
              "elementalPower1": 0,
              "elementalType2": 0,
              "elementalPower2": 0,
              "elementalType3": 0,
              "elementalPower3": 0,
              "damageReductionToOptionMonster": 0,
              "isAttackSpeedUpEnable": false,
              "attackId": 2,
              "attackActionIds": [
                2
              ],
              "additionalEffectIds": [],
              "bulletIds": []
            },
            {
              "ids": [],
              "index": 0,
              "enemyActionId": 2002001103,
              "name": "Slash 3",
              "description": "",
              "attackType": 1,
              "range": 3,
              "attackPower": 10,
              "elementalType1": 0,
              "elementalPower1": 0,
              "elementalType2": 0,
              "elementalPower2": 0,
              "elementalType3": 0,
              "elementalPower3": 0,
              "damageReductionToOptionMonster": 0,
              "isAttackSpeedUpEnable": false,
              "attackId": 3,
              "attackActionIds": [
                3
              ],
              "additionalEffectIds": [],
              "bulletIds": []
            }
          ],
          "breakAdditionalEffectIds": [],
          "performanceName": "",
          "performanceSkipBehavior": 0,
          "defeatedPerformanceName": ""
        }
      ],
      "attackActions": [
        {
          "attackActionId": 1,
          "name": "Slash 1",
          "attackPower": 10,
          "breakPower": 1,
          "wincePower": 1,
          "elementalPower": 0,
          "additionalEffectIds": []
        },
        {
          "attackActionId": 2,
          "name": "Slash 2",
          "attackPower": 10,
          "breakPower": 1,
          "wincePower": 1,
          "elementalPower": 0,
          "additionalEffectIds": []
        },
        {
          "attackActionId": 3,
          "name": "Slash 3",
          "attackPower": 10,
          "breakPower": 1,
          "wincePower": 1,
          "elementalPower": 0,
          "additionalEffectIds": []
        }
      ],
      "additionalEffects": [],
      "newMountMonsterEncounters": [],
      "mountMonsterEnemies": []
    },
    "gimmickDataSet": {
      "additionalEffects": [],
      "statusHolderObjects": []
    },
    "obtainableItemDataSet": {
      "weapons": [],
      "accessories": [],
      "mountMonsters": [],
      "optionMonsters": [],
      "materials": [],
      "limitBreakMaterials": [],
      "upgradeMaterials": [],
      "utilityTickets": [],
      "playableCharacters": [],
      "devilStones": [],
      "stamps": [],
      "questOnlyItems": [],
      "emblems": [],
      "gachaTickets": [],
      "mountMonsterEggs": [],
      "farmBuildings": [],
      "itemRecipes": [],
      "tradeTickets": [],
      "monsters": [],
      "characters": [],
      "characterProfiles": [],
      "allySkillDataSet": {
        "playerSkills": [],
        "playerTapSkills": [],
        "playerStepSkills": [],
        "optionMonsterSkills": [],
        "passiveSkills": []
      },
      "farmBuildingUpgrades": []
    },
    "reviveConfig": {
      "utilityTicketId": 0,
      "maxReviveCount": 0,
      "maxRescueCount": 0,
      "needNums": [],
      "timeLimitSec": 0,
      "isUnlimited": false
    },
    "unitAdditionalDataList": [],
    "tutorialTypes": [],
    "freeWalkQuestStage": {
      "freeWalkQuestTalks": [],
      "enemyRunAwayTime": 0,
      "boostTime": 0,
      "boostTypes": [],
      "boostExpireAt": "2026-12-04T04:39:30Z",
      "isBoostStartReady": false,
      "manySameEnemyPops": false,
      "manySameEnemyPopExpireAt": "2026-12-04T04:39:30Z"
    },
    "visualType": 1,
    "visualPresetId": 2,
    "clientAssignedValues": "",
    "enteringMap": {
      "mapSceneId": 20010120101,
      "mapType": 2,
      "mapLocationId": 101,
      "mapName": "",
      "bgmId": 0,
      "enteringMapGimmick": {
        "gimmickId": 7001,
        "areaId": 0,
        "gimmickType": 21,
        "relativePosition": [
          0,
          0,
          -15
        ],
        "relativeRotation": [
          0,
          0,
          0
        ],
        "additionalEffectIds": [],
        "param": "{\"PointId\": 1, \"FadeParamName\": \"\"}",
        "mapId": 20010120101,
        "defaultEnable": true,
        "description": ""
      },
      "buildingType": 1
    },
    "wholeSeed": 0,
    "npcHelpers": []
  },
  "questCurrentFloor": {
    "sceneId": 3001011410003,
    "mapId": 3001011410003,
    "floor": 1,
    "hasDestination": false,
    "destinationGimmickId": 0,
    "destination": [
      0.0,
      0.0,
      0.0
    ],
    "masterDataSet": {
      "rewardDataSet": {
        "weapons": [],
        "accessories": [],
        "mountMonsters": [],
        "optionMonsters": [],
        "materials": [],
        "limitBreakMaterials": [],
        "upgradeMaterials": [],
        "utilityTickets": [],
        "playableCharacters": [],
        "devilStones": [],
        "stamps": [],
        "questOnlyItems": [],
        "emblems": [],
        "gachaTickets": [],
        "mountMonsterEggs": [],
        "farmBuildings": [],
        "itemRecipes": [],
        "tradeTickets": [],
        "monsters": [],
        "characters": [],
        "characterProfiles": [],
        "allySkillDataSet": {
          "playerSkills": [],
          "playerTapSkills": [],
          "playerStepSkills": [],
          "optionMonsterSkills": [],
          "passiveSkills": []
        },
        "farmBuildingUpgrades": []
      },
      "characters": []
    },
    "questEventDataSet": {
      "questEvents": [
        {
          "questEventId": 1,
          "questId": 900001101,
          "questEventType": 2,
          "param": "{\"GroupId\": 1, \"EnemyIds\": [], \"Count\": 1, \"IsWaitMerge\": false, \"AnnihilationGimmickId\": 0, \"HintDatas\": []}",
          "isActive": true,
          "nextQuestEventId": 2
        },
        {
          "questEventId": 2,
          "questId": 900001101,
          "questEventType": 5,
          "param": "{\"EraseGroupIds\": [], \"PopGroupIds\": [2], \"IsBossSituation\": false, \"IsFadeIn\": false}",
          "isActive": false,
          "nextQuestEventId": 3
        },
        {
          "questEventId": 3,
          "questId": 900001101,
          "questEventType": 2,
          "param": "{\"GroupId\": 2, \"EnemyIds\": [], \"Count\": 2, \"IsWaitMerge\": false, \"AnnihilationGimmickId\": 0, \"HintDatas\": []}",
          "isActive": false,
          "nextQuestEventId": 4
        },
        {
          "questEventId": 4,
          "questId": 900001101,
          "questEventType": 1,
          "param": "{}",
          "isActive": false,
          "nextQuestEventId": 0
        }
      ]
    },
    "mapEnemyGroups": [],
    "gimmicks": [],
    "shrineExists": false,
    "fieldBonusChallengeAreas": [],
    "fieldBonusChallengeContainer": {
      "startAt": "2026-12-04T04:39:30Z",
      "fieldBonusChallenges": [],
      "difficulty": 0,
      "rewards": []
    },
    "dungeonPartInstallations": [
      {
        "areaId": 1,
        "position": [
          0.0,
          0.0,
          0.0
        ],
        "angleY": 0,
        "isFloorEntrance": true,
        "dungeonPartId": 101200000000000026,
        "dungeonPartName": "DG1012_bossroom01_G01_01",
        "visualId": 1012,
        "eventId": 0,
        "gateConnections": [],
        "mapEnemyGroups": [
          {
            "areaId": 1,
            "no": 1,
            "popType": 0,
            "behavior": 0,
            "performanceType": 0,
            "defeatCount": 0,
            "popTriggerNo": 0,
            "popTime": 0.0,
            "repopTime": 0.0,
            "canRunAway": false,
            "mapEnemyPopPoints": [
              {
                "no": 1,
                "relativePosition": [
                  0,
                  0,
                  9
                ],
                "relativeAngleY": 0.0,
                "radius": 0.0,
                "enemyUnits": [
                  {
                    "mapEnemyId": 1,
                    "enemyUniqueIds": [
                      1
                    ],
                    "defeatDropItems": [],
                    "breakDropItems": [],
                    "pairingDropItems": [],
                    "exp": 0,
                    "enemyId": 200200110,
                    "groupNo": 1,
                    "popCount": 1,
                    "name": "Sword Goblin",
                    "level": 1,
                    "hp": 30,
                    "physicalAttack": 10,
                    "physicalDefense": 5,
                    "magicalAttack": 0,
                    "magicalDefense": 5,
                    "breakable": true,
                    "breakHp": 100,
                    "breakHpRegen": 0,
                    "breakTime": 0.0,
                    "weakPointBreakDamage": 0,
                    "weakPoints": [],
                    "fireElement": 0,
                    "windElement": 0,
                    "waterElement": 0,
                    "thunderElement": 0,
                    "lightElement": 0,
                    "darkElement": 0,
                    "tapSkillFullComboCountHp": 0,
                    "forms": [],
                    "bodyParts": [],
                    "summons": [],
                    "wince": 0,
                    "impression": 0,
                    "pushBackType": 0,
                    "blowCondition": 0,
                    "blowRate": 0,
                    "scaleFactor": 1.0,
                    "enemySize": 0,
                    "modelId": 1007001,
                    "shaderId": 0,
                    "motionId": 1007001,
                    "sequenceId": 200200110,
                    "hateId": 1,
                    "monsterCategory": 0,
                    "hasMergePotential": false,
                    "design": null
                  }
                ]
              }
            ],
            "leaderEnemyUniqueId": 0
          },
          {
            "areaId": 1,
            "no": 2,
            "popType": 2,
            "behavior": 0,
            "performanceType": 0,
            "defeatCount": 0,
            "popTriggerNo": 0,
            "popTime": 0.0,
            "repopTime": 0.0,
            "canRunAway": false,
            "mapEnemyPopPoints": [
              {
                "no": 2,
                "relativePosition": [
                  -5,
                  0,
                  5
                ],
                "relativeAngleY": 0.0,
                "radius": 0.0,
                "enemyUnits": [
                  {
                    "mapEnemyId": 2,
                    "enemyUniqueIds": [
                      2
                    ],
                    "defeatDropItems": [],
                    "breakDropItems": [],
                    "pairingDropItems": [],
                    "exp": 0,
                    "enemyId": 200200110,
                    "groupNo": 2,
                    "popCount": 1,
                    "name": "Sword Goblin",
                    "level": 1,
                    "hp": 30,
                    "physicalAttack": 10,
                    "physicalDefense": 5,
                    "magicalAttack": 0,
                    "magicalDefense": 5,
                    "breakable": true,
                    "breakHp": 100,
                    "breakHpRegen": 0,
                    "breakTime": 0.0,
                    "weakPointBreakDamage": 0,
                    "weakPoints": [],
                    "fireElement": 0,
                    "windElement": 0,
                    "waterElement": 0,
                    "thunderElement": 0,
                    "lightElement": 0,
                    "darkElement": 0,
                    "tapSkillFullComboCountHp": 0,
                    "forms": [],
                    "bodyParts": [],
                    "summons": [],
                    "wince": 0,
                    "impression": 0,
                    "pushBackType": 0,
                    "blowCondition": 0,
                    "blowRate": 0,
                    "scaleFactor": 1.0,
                    "enemySize": 0,
                    "modelId": 1007001,
                    "shaderId": 0,
                    "motionId": 1007001,
                    "sequenceId": 200200110,
                    "hateId": 1,
                    "monsterCategory": 0,
                    "hasMergePotential": false,
                    "design": null
                  }
                ]
              },
              {
                "no": 3,
                "relativePosition": [
                  5,
                  0,
                  5
                ],
                "relativeAngleY": 0.0,
                "radius": 0.0,
                "enemyUnits": [
                  {
                    "mapEnemyId": 3,
                    "enemyUniqueIds": [
                      3
                    ],
                    "defeatDropItems": [],
                    "breakDropItems": [],
                    "pairingDropItems": [],
                    "exp": 0,
                    "enemyId": 200200110,
                    "groupNo": 2,
                    "popCount": 1,
                    "name": "Sword Goblin",
                    "level": 1,
                    "hp": 30,
                    "physicalAttack": 10,
                    "physicalDefense": 5,
                    "magicalAttack": 0,
                    "magicalDefense": 5,
                    "breakable": true,
                    "breakHp": 100,
                    "breakHpRegen": 0,
                    "breakTime": 0.0,
                    "weakPointBreakDamage": 0,
                    "weakPoints": [],
                    "fireElement": 0,
                    "windElement": 0,
                    "waterElement": 0,
                    "thunderElement": 0,
                    "lightElement": 0,
                    "darkElement": 0,
                    "tapSkillFullComboCountHp": 0,
                    "forms": [],
                    "bodyParts": [],
                    "summons": [],
                    "wince": 0,
                    "impression": 0,
                    "pushBackType": 0,
                    "blowCondition": 0,
                    "blowRate": 0,
                    "scaleFactor": 1.0,
                    "enemySize": 0,
                    "modelId": 1007001,
                    "shaderId": 0,
                    "motionId": 1007001,
                    "sequenceId": 200200110,
                    "hateId": 1,
                    "monsterCategory": 0,
                    "hasMergePotential": false,
                    "design": null
                  }
                ]
              }
            ],
            "leaderEnemyUniqueId": 0
          }
        ],
        "gimmicks": [
          {
            "gimmickId": 7001,
            "areaId": 0,
            "gimmickType": 21,
            "relativePosition": [
              0,
              0,
              -15
            ],
            "relativeRotation": [
              0,
              0,
              0
            ],
            "additionalEffectIds": [],
            "param": "{\"PointId\": 1, \"FadeParamName\": \"\"}",
            "mapId": 20010120101,
            "defaultEnable": true,
            "description": ""
          },
          {
            "gimmickId": 7002,
            "areaId": 1,
            "gimmickType": 7,
            "relativePosition": [
              0,
              0,
              0
            ],
            "relativeRotation": [
              0,
              0,
              0
            ],
            "additionalEffectIds": [],
            "param": "{\"WarpId\": 1, \"FadeParamName\": \"\", \"Name\": \"start\", \"IsFreeWalkQuestAvailable\": false}",
            "mapId": 3001011410003,
            "defaultEnable": true,
            "description": ""
          }
        ],
        "challengeMission": null,
        "bossBattle": null
      }
    ],
    "envState": 0,
    "dungeonBonusChallenges": [],
    "seed": 0,
    "characterDialogs": []
  },
  "questProgress": {
    "userMountMonsterIds": [],
    "otherRewards": [],
    "activatedChallengeMissionGimmickIds": []
  },
  "questOtherData": {
    "userAttribute": {
      "userId": "",
      "userAttributeId": "",
      "personalCode": "",
      "name": "",
      "message": "",
      "gender": 0,
      "mainUserCharacterId": "",
      "money": 0,
      "maxWeaponNum": 0,
      "maxAccessoryNum": 0,
      "maxMountMonsterNum": 0,
      "maxOptionMonsterNum": 0,
      "characterExp": 0,
      "freeWalkPoint": 0,
      "mountMonsterDeckNo": 0,
      "currentPartyNo": 0,
      "userProgressContents": [],
      "mapType": 0,
      "mapId": 0,
      "dungeonId": 0,
      "bossDropBonusExpireAt": "2026-12-04T04:39:30Z",
      "wasBossDropBonusEnableAsLastDungeonEnter": false,
      "characterThumbnail": {
        "characterIconId": 0,
        "rarity": 0,
        "mountType": 0,
        "elementalType": 0
      },
      "emblem": {
        "emblemId": 0,
        "name": "",
        "description": "",
        "rarity": 0,
        "imageId": 0,
        "text": "",
        "isOpenConditionPublic": false,
        "openCondition": ""
      },
      "privacySettings": 0,
      "canTrackAd": false
    },
    "questTips": [],
    "rankingQuestInGameInfo": {
      "rankingQuestScheduleId": 0,
      "rankingQuestScheduleType": 0,
      "questGroupName": "",
      "difficulty": 0,
      "scheduleEndAt": "2026-12-04T04:39:30Z",
      "pastBestTime": 0,
      "targetTime": 0
    },
    "maxBreedingGrade": 0,
    "defenseQuestTalks": [],
    "designatedUserPartyDataSet": {
      "userParties": [],
      "userPartyUnits": [],
      "currentPartyActionDataSet": {
        "attackActions": [],
        "additionalEffects": []
      }
    },
    "userGeneralItemDataSet": {
      "userAttribute": {
        "userId": "",
        "userAttributeId": "",
        "personalCode": "",
        "name": "",
        "message": "",
        "gender": 0,
        "mainUserCharacterId": "",
        "money": 0,
        "maxWeaponNum": 0,
        "maxAccessoryNum": 0,
        "maxMountMonsterNum": 0,
        "maxOptionMonsterNum": 0,
        "characterExp": 0,
        "freeWalkPoint": 0,
        "mountMonsterDeckNo": 0,
        "currentPartyNo": 0,
        "userProgressContents": [],
        "mapType": 0,
        "mapId": 0,
        "dungeonId": 0,
        "bossDropBonusExpireAt": "2026-12-04T04:39:30Z",
        "wasBossDropBonusEnableAsLastDungeonEnter": false,
        "characterThumbnail": {
          "characterIconId": 0,
          "rarity": 0,
          "mountType": 0,
          "elementalType": 0
        },
        "emblem": {
          "emblemId": 0,
          "name": "",
          "description": "",
          "rarity": 0,
          "imageId": 0,
          "text": "",
          "isOpenConditionPublic": false,
          "openCondition": ""
        },
        "privacySettings": 0,
        "canTrackAd": false
      },
      "currentGold": {
        "userId": "",
        "gold": 0,
        "paidGold": 0,
        "freeGold": 0
      },
      "userWeapons": [],
      "userAccessories": [],
      "userMountMonsters": [],
      "userOptionMonsters": [],
      "userMaterials": [],
      "userLimitBreakMaterials": [],
      "userUpgradeMaterials": [],
      "userCharacters": [],
      "userUtilityTickets": [],
      "userDevilStones": [],
      "userStamps": [],
      "userEmblems": [],
      "userGachaTickets": [],
      "userFarmBuildings": [],
      "userTradeTickets": [],
      "generalItemDataSet": {
        "weapons": [],
        "accessories": [],
        "mountMonsters": [],
        "optionMonsters": [],
        "materials": [],
        "limitBreakMaterials": [],
        "upgradeMaterials": [],
        "utilityTickets": [],
        "playableCharacters": [],
        "devilStones": [],
        "stamps": [],
        "questOnlyItems": [],
        "emblems": [],
        "gachaTickets": [],
        "mountMonsterEggs": [],
        "farmBuildings": [],
        "itemRecipes": [],
        "tradeTickets": [],
        "monsters": [],
        "characters": [],
        "characterProfiles": [],
        "allySkillDataSet": {
          "playerSkills": [],
          "playerTapSkills": [],
          "playerStepSkills": [],
          "optionMonsterSkills": [],
          "passiveSkills": []
        },
        "farmBuildingUpgrades": []
      },
      "userMountMonsterEggStatus": {
        "userId": "",
        "eggCount": 0
      }
    }
  },
  "movingPath": null
}
```

#### Quest-Enter 900001102

```json
{
  "questStage": {
    "questId": 900001102,
    "questGroupName": "Prologue",
    "questName": "Prologue",
    "questType": 1,
    "stageType": 1,
    "mapType": 2,
    "mapName": "",
    "recommendedElementalType": 0,
    "recommendedAttackType": 0,
    "firstClearRewards": [],
    "clearRewards": [],
    "state": 1,
    "floorCount": 1,
    "clearCondition": "",
    "clearAction": 0,
    "clearActionDetail": {
      "enemyIds": [],
      "enemyCount": 0,
      "generalItems": [],
      "gimmickId": 0,
      "enemyWaves": [],
      "failBrokenCount": 0
    },
    "timeLimit": 0,
    "episodes": [
      {
        "questEpisodeId": 900001102,
        "type": 1,
        "title": "",
        "no": 0,
        "assetName": "1_000_001_005",
        "timing": 1,
        "questTalks": []
      }
    ],
    "ignorePerformances": [],
    "bgmId": 0,
    "midBossBgmId": 0,
    "bossBgmId": 0,
    "environmentalSoundId": 0,
    "defaultStartWarpId": 1,
    "enemyDataSet": {
      "enemies": [],
      "attackActions": [],
      "additionalEffects": [],
      "newMountMonsterEncounters": [],
      "mountMonsterEnemies": []
    },
    "gimmickDataSet": {
      "additionalEffects": [],
      "statusHolderObjects": []
    },
    "obtainableItemDataSet": {
      "weapons": [],
      "accessories": [],
      "mountMonsters": [],
      "optionMonsters": [],
      "materials": [],
      "limitBreakMaterials": [],
      "upgradeMaterials": [],
      "utilityTickets": [],
      "playableCharacters": [],
      "devilStones": [],
      "stamps": [],
      "questOnlyItems": [],
      "emblems": [],
      "gachaTickets": [],
      "mountMonsterEggs": [],
      "farmBuildings": [],
      "itemRecipes": [],
      "tradeTickets": [],
      "monsters": [],
      "characters": [],
      "characterProfiles": [],
      "allySkillDataSet": {
        "playerSkills": [],
        "playerTapSkills": [],
        "playerStepSkills": [],
        "optionMonsterSkills": [],
        "passiveSkills": []
      },
      "farmBuildingUpgrades": []
    },
    "reviveConfig": {
      "utilityTicketId": 0,
      "maxReviveCount": 0,
      "maxRescueCount": 0,
      "needNums": [],
      "timeLimitSec": 0,
      "isUnlimited": false
    },
    "unitAdditionalDataList": [],
    "tutorialTypes": [],
    "freeWalkQuestStage": {
      "freeWalkQuestTalks": [],
      "enemyRunAwayTime": 0,
      "boostTime": 0,
      "boostTypes": [],
      "boostExpireAt": "2026-12-04T04:39:30Z",
      "isBoostStartReady": false,
      "manySameEnemyPops": false,
      "manySameEnemyPopExpireAt": "2026-12-04T04:39:30Z"
    },
    "visualType": 0,
    "visualPresetId": 0,
    "clientAssignedValues": "",
    "enteringMap": {
      "mapSceneId": 20010110101,
      "mapType": 2,
      "mapLocationId": 0,
      "mapName": "",
      "bgmId": 0,
      "enteringMapGimmick": {
        "gimmickId": 0,
        "areaId": 0,
        "gimmickType": 0,
        "relativePosition": [
          0.0,
          0.0,
          0.0
        ],
        "relativeRotation": [
          0.0,
          0.0,
          0.0
        ],
        "additionalEffectIds": [],
        "param": "",
        "mapId": 0,
        "defaultEnable": false,
        "description": ""
      },
      "buildingType": 0
    },
    "wholeSeed": 0,
    "npcHelpers": []
  },
  "questCurrentFloor": {
    "sceneId": 20010110101,
    "mapId": 20010110101,
    "floor": 1,
    "hasDestination": false,
    "destinationGimmickId": 0,
    "destination": [
      0.0,
      0.0,
      0.0
    ],
    "masterDataSet": {
      "rewardDataSet": {
        "weapons": [],
        "accessories": [],
        "mountMonsters": [],
        "optionMonsters": [],
        "materials": [],
        "limitBreakMaterials": [],
        "upgradeMaterials": [],
        "utilityTickets": [],
        "playableCharacters": [],
        "devilStones": [],
        "stamps": [],
        "questOnlyItems": [],
        "emblems": [],
        "gachaTickets": [],
        "mountMonsterEggs": [],
        "farmBuildings": [],
        "itemRecipes": [],
        "tradeTickets": [],
        "monsters": [],
        "characters": [],
        "characterProfiles": [],
        "allySkillDataSet": {
          "playerSkills": [],
          "playerTapSkills": [],
          "playerStepSkills": [],
          "optionMonsterSkills": [],
          "passiveSkills": []
        },
        "farmBuildingUpgrades": []
      },
      "characters": []
    },
    "questEventDataSet": {
      "questEvents": []
    },
    "mapEnemyGroups": [],
    "gimmicks": [
      {
        "gimmickId": 1,
        "areaId": 0,
        "gimmickType": 7,
        "relativePosition": [
          69.0,
          -8.0,
          -287.0
        ],
        "relativeRotation": [
          0.0,
          30.0,
          0.0
        ],
        "additionalEffectIds": [],
        "param": "{\"WarpId\": 1, \"FadeParamName\": \"\", \"Name\": \"start\", \"IsFreeWalkQuestAvailable\": false}",
        "mapId": 20010110101,
        "defaultEnable": true,
        "description": ""
      }
    ],
    "shrineExists": false,
    "fieldBonusChallengeAreas": [],
    "fieldBonusChallengeContainer": {
      "startAt": "2026-12-04T04:39:30Z",
      "fieldBonusChallenges": [],
      "difficulty": 0,
      "rewards": []
    },
    "dungeonPartInstallations": [],
    "envState": 0,
    "dungeonBonusChallenges": [],
    "seed": 0,
    "characterDialogs": []
  },
  "questProgress": {
    "userMountMonsterIds": [],
    "otherRewards": [],
    "activatedChallengeMissionGimmickIds": []
  },
  "questOtherData": {
    "userAttribute": {
      "userId": "",
      "userAttributeId": "",
      "personalCode": "",
      "name": "",
      "message": "",
      "gender": 0,
      "mainUserCharacterId": "",
      "money": 0,
      "maxWeaponNum": 0,
      "maxAccessoryNum": 0,
      "maxMountMonsterNum": 0,
      "maxOptionMonsterNum": 0,
      "characterExp": 0,
      "freeWalkPoint": 0,
      "mountMonsterDeckNo": 0,
      "currentPartyNo": 0,
      "userProgressContents": [],
      "mapType": 0,
      "mapId": 0,
      "dungeonId": 0,
      "bossDropBonusExpireAt": "2026-12-04T04:39:30Z",
      "wasBossDropBonusEnableAsLastDungeonEnter": false,
      "characterThumbnail": {
        "characterIconId": 0,
        "rarity": 0,
        "mountType": 0,
        "elementalType": 0
      },
      "emblem": {
        "emblemId": 0,
        "name": "",
        "description": "",
        "rarity": 0,
        "imageId": 0,
        "text": "",
        "isOpenConditionPublic": false,
        "openCondition": ""
      },
      "privacySettings": 0,
      "canTrackAd": false
    },
    "questTips": [],
    "rankingQuestInGameInfo": {
      "rankingQuestScheduleId": 0,
      "rankingQuestScheduleType": 0,
      "questGroupName": "",
      "difficulty": 0,
      "scheduleEndAt": "2026-12-04T04:39:30Z",
      "pastBestTime": 0,
      "targetTime": 0
    },
    "maxBreedingGrade": 0,
    "defenseQuestTalks": [],
    "designatedUserPartyDataSet": {
      "userParties": [],
      "userPartyUnits": [],
      "currentPartyActionDataSet": {
        "attackActions": [],
        "additionalEffects": []
      }
    },
    "userGeneralItemDataSet": {
      "userAttribute": {
        "userId": "",
        "userAttributeId": "",
        "personalCode": "",
        "name": "",
        "message": "",
        "gender": 0,
        "mainUserCharacterId": "",
        "money": 0,
        "maxWeaponNum": 0,
        "maxAccessoryNum": 0,
        "maxMountMonsterNum": 0,
        "maxOptionMonsterNum": 0,
        "characterExp": 0,
        "freeWalkPoint": 0,
        "mountMonsterDeckNo": 0,
        "currentPartyNo": 0,
        "userProgressContents": [],
        "mapType": 0,
        "mapId": 0,
        "dungeonId": 0,
        "bossDropBonusExpireAt": "2026-12-04T04:39:30Z",
        "wasBossDropBonusEnableAsLastDungeonEnter": false,
        "characterThumbnail": {
          "characterIconId": 0,
          "rarity": 0,
          "mountType": 0,
          "elementalType": 0
        },
        "emblem": {
          "emblemId": 0,
          "name": "",
          "description": "",
          "rarity": 0,
          "imageId": 0,
          "text": "",
          "isOpenConditionPublic": false,
          "openCondition": ""
        },
        "privacySettings": 0,
        "canTrackAd": false
      },
      "currentGold": {
        "userId": "",
        "gold": 0,
        "paidGold": 0,
        "freeGold": 0
      },
      "userWeapons": [],
      "userAccessories": [],
      "userMountMonsters": [],
      "userOptionMonsters": [],
      "userMaterials": [],
      "userLimitBreakMaterials": [],
      "userUpgradeMaterials": [],
      "userCharacters": [],
      "userUtilityTickets": [],
      "userDevilStones": [],
      "userStamps": [],
      "userEmblems": [],
      "userGachaTickets": [],
      "userFarmBuildings": [],
      "userTradeTickets": [],
      "generalItemDataSet": {
        "weapons": [],
        "accessories": [],
        "mountMonsters": [],
        "optionMonsters": [],
        "materials": [],
        "limitBreakMaterials": [],
        "upgradeMaterials": [],
        "utilityTickets": [],
        "playableCharacters": [],
        "devilStones": [],
        "stamps": [],
        "questOnlyItems": [],
        "emblems": [],
        "gachaTickets": [],
        "mountMonsterEggs": [],
        "farmBuildings": [],
        "itemRecipes": [],
        "tradeTickets": [],
        "monsters": [],
        "characters": [],
        "characterProfiles": [],
        "allySkillDataSet": {
          "playerSkills": [],
          "playerTapSkills": [],
          "playerStepSkills": [],
          "optionMonsterSkills": [],
          "passiveSkills": []
        },
        "farmBuildingUpgrades": []
      },
      "userMountMonsterEggStatus": {
        "userId": "",
        "eggCount": 0
      }
    }
  },
  "movingPath": null
}
```

#### Quest-Clear 900001101 -> 900001102

```json
{
  "questReward": {
    "userId": "",
    "i": 0,
    "stageFirstClearRewards": [],
    "bossDropRewards": [],
    "userMountMonsterIds": [],
    "otherRewards": [],
    "characterQuestCompleteReward": null,
    "rankingQuestTargetTimeClearReward": null,
    "userGeneralItemDataSet": null
  },
  "questResult": {
    "userCurrentQuest": {
      "userId": "1",
      "selectedDifficulty": 0,
      "ranks": [],
      "questId": 900001102,
      "floor": 0,
      "acceptedAt": "2026-12-04T04:39:30Z",
      "roomId": ""
    },
    "userPartyUnits": [],
    "nextQuest": {
      "questId": 900001102,
      "name": "",
      "description": "",
      "label": 0,
      "episodes": [],
      "state": 0,
      "mapId": 0,
      "mapName": "",
      "visualImageId": 0,
      "floor": 0,
      "canRevive": false,
      "reviveCount": 0,
      "rescueCount": 0,
      "difficulty": 0,
      "recommendedCombatPower": 0,
      "recommendedElementalType": 0,
      "predeterminedComponent": 0,
      "predeterminedComponentExpireAt": "2026-12-04T04:39:30Z",
      "clearCondition": "",
      "clearAction": 0,
      "timeLimit": 0,
      "firstClearRankPoint": 0,
      "usualClearRankPoint": 0,
      "firstClearRewards": [],
      "clearRewards": [],
      "regulationDescription": "",
      "regulations": [],
      "unlockTriggers": [],
      "isUnlockPerformanceEnable": false,
      "lockDescription": "",
      "resetType": 0,
      "acceptableCount": 0,
      "acceptedCount": 0,
      "clearableCount": 0,
      "clearCount": 0,
      "startAt": "2026-12-04T04:39:30Z",
      "endAt": "2026-12-04T04:39:30Z"
    },
    "newObtainedMountMonsterIds": [],
    "specialResult": null,
    "rankingQuestClearResult": null,
    "newPopEnemy": {
      "title": "",
      "message": "",
      "detail": "",
      "name": "",
      "iconId": 0,
      "mountType": 0,
      "elementalType": 0,
      "grade": 0
    },
    "mountMonsterQuestResultDataSet": {
      "trainedExp": 0,
      "userMountMonsterQuestResults": []
    },
    "userGameContentFlags": [],
    "generalItemDataSet": {
      "weapons": [],
      "accessories": [],
      "mountMonsters": [],
      "optionMonsters": [],
      "materials": [],
      "limitBreakMaterials": [],
      "upgradeMaterials": [],
      "utilityTickets": [],
      "playableCharacters": [],
      "devilStones": [],
      "stamps": [],
      "questOnlyItems": [],
      "emblems": [],
      "gachaTickets": [],
      "mountMonsterEggs": [],
      "farmBuildings": [],
      "itemRecipes": [],
      "tradeTickets": [],
      "monsters": [],
      "characters": [],
      "characterProfiles": [],
      "allySkillDataSet": {
        "playerSkills": [],
        "playerTapSkills": [],
        "playerStepSkills": [],
        "optionMonsterSkills": [],
        "passiveSkills": []
      },
      "farmBuildingUpgrades": []
    }
  },
  "movingPath": null,
  "tutorialTypes": [],
  "userFlags": [],
  "retryableQuest": {
    "questId": 0,
    "name": "",
    "description": "",
    "label": 0,
    "episodes": [],
    "state": 0,
    "mapId": 0,
    "mapName": "",
    "visualImageId": 0,
    "floor": 0,
    "canRevive": false,
    "reviveCount": 0,
    "rescueCount": 0,
    "difficulty": 0,
    "recommendedCombatPower": 0,
    "recommendedElementalType": 0,
    "predeterminedComponent": 0,
    "predeterminedComponentExpireAt": "2026-12-04T04:39:30Z",
    "clearCondition": "",
    "clearAction": 0,
    "timeLimit": 0,
    "firstClearRankPoint": 0,
    "usualClearRankPoint": 0,
    "firstClearRewards": [],
    "clearRewards": [],
    "regulationDescription": "",
    "regulations": [],
    "unlockTriggers": [],
    "isUnlockPerformanceEnable": false,
    "lockDescription": "",
    "resetType": 0,
    "acceptableCount": 0,
    "acceptedCount": 0,
    "clearableCount": 0,
    "clearCount": 0,
    "startAt": "2026-12-04T04:39:30Z",
    "endAt": "2026-12-04T04:39:30Z"
  },
  "showInAppReview": false
}
```

## Quellen und Einschränkungen

- [boot_analysis.md](boot_analysis.md), insbesondere Teile 14, 18–30 und 38–39: Bundle- und Clientanalyse, Laufzeittests und frühere experimentelle Konfigurationen. Historische Mock-Werte sind nicht automatisch aktuell.
- [mock_server.py](../test/mock_server.py): aktuell gesetzte Antwortdaten, Eventketten, Identitäts- und Persistenzverhalten.
- [test_quest_enter.py](../test/test_quest_enter.py) und [test_quest_transition.py](../test/test_quest_transition.py): serverseitige Tests; sie ersetzen keine visuelle Prüfung des Originalablaufs.
- Lokaler gespeicherter Bundle-Index `bundle_hashes.pkl`, Schlüssel `system/predownload/quest/<id>`: Grundlage für den folgenden ID-Anhang. Die 1.066 Namen geben keine Questdefinitionen, Map-IDs, Titel, Ziele oder Werte preis. Weitere nicht in diesem Index enthaltene Quests sind möglich.

## Anhang – alle im lokalen Bundle-Index gefundenen Quest-Predownload-IDs

Für jede unten genannte ID gelten, soweit oben nicht anders beschrieben: Titel, Zuordnung, Ziel, Karte, Gegner, Folgequest und notwendige Werte **unbekannt**. Die Gruppierung nach den ersten drei Ziffern ist rein zur Lesbarkeit und keine Aussage über Questtypen.

### 100? (517)

`100001101`, `100001102`, `100001103`, `100001111`, `100001112`, `100001113`, `100001114`, `100001120`, `100001122`, `100001123`  
`100001124`, `100001201`, `100001202`, `100001203`, `100001211`, `100001212`, `100001213`, `100001214`, `100001224`, `100002101`  
`100002102`, `100002103`, `100002104`, `100002105`, `100002106`, `100002107`, `100002108`, `100002109`, `100002111`, `100002112`  
`100002113`, `100002114`, `100002115`, `100002116`, `100002117`, `100002118`, `100002119`, `100002121`, `100002122`, `100002123`  
`100002124`, `100002125`, `100002126`, `100002127`, `100002128`, `100002129`, `100002130`, `100002131`, `100002132`, `100002133`  
`100002221`, `100002223`, `100002224`, `100002226`, `100002227`, `100002228`, `100002229`, `100002230`, `100002233`, `100003101`  
`100003102`, `100003103`, `100003104`, `100003105`, `100003106`, `100003107`, `100003108`, `100003109`, `100003110`, `100003111`  
`100003112`, `100003113`, `100003114`, `100003115`, `100003116`, `100003117`, `100003118`, `100003119`, `100003120`, `100003122`  
`100003123`, `100003125`, `100003126`, `100003127`, `100003128`, `100003129`, `100003130`, `100003131`, `100003132`, `100003133`  
`100003134`, `100003135`, `100003136`, `100003137`, `100003138`, `100003191`, `100003223`, `100003227`, `100003228`, `100003229`  
`100003230`, `100003234`, `100003235`, `100003236`, `100003237`, `100003238`, `100004101`, `100004102`, `100004103`, `100004104`  
`100004105`, `100004106`, `100004107`, `100004108`, `100004109`, `100004110`, `100004111`, `100004112`, `100004113`, `100004114`  
`100004115`, `100004116`, `100004117`, `100004118`, `100004119`, `100004120`, `100004121`, `100004122`, `100004123`, `100004124`  
`100004125`, `100004126`, `100004127`, `100004128`, `100004129`, `100004130`, `100004131`, `100004132`, `100004133`, `100004134`  
`100004135`, `100004136`, `100004137`, `100004138`, `100004139`, `100004140`, `100004141`, `100004142`, `100004143`, `100004223`  
`100004225`, `100004230`, `100004233`, `100004234`, `100004235`, `100004237`, `100004238`, `100004239`, `100004240`, `100004241`  
`100004242`, `100005101`, `100005102`, `100005103`, `100005104`, `100005105`, `100005106`, `100005107`, `100005108`, `100005109`  
`100005110`, `100005111`, `100005112`, `100005113`, `100005114`, `100005115`, `100005116`, `100005117`, `100005118`, `100005119`  
`100005120`, `100005121`, `100005122`, `100005123`, `100005124`, `100005125`, `100005126`, `100005127`, `100005128`, `100005129`  
`100005130`, `100005131`, `100005132`, `100005133`, `100005134`, `100005135`, `100005136`, `100005137`, `100005138`, `100005139`  
`100005140`, `100005141`, `100005142`, `100005143`, `100005144`, `100005145`, `100005146`, `100005229`, `100005234`, `100005236`  
`100005237`, `100005238`, `100005239`, `100005240`, `100005241`, `100005242`, `100005243`, `100005244`, `100006101`, `100006102`  
`100006103`, `100006104`, `100006105`, `100006106`, `100006107`, `100006108`, `100006111`, `100006112`, `100006113`, `100006114`  
`100006115`, `100006116`, `100006117`, `100006118`, `100006132`, `100006133`, `100006134`, `100006135`, `100006136`, `100006137`  
`100006138`, `100006139`, `100006140`, `100006141`, `100006142`, `100006143`, `100006144`, `100006232`, `100006233`, `100006234`  
`100006235`, `100006236`, `100006237`, `100006238`, `100006239`, `100006240`, `100006241`, `100006242`, `100007101`, `100007102`  
`100007103`, `100007104`, `100007105`, `100007106`, `100007107`, `100007108`, `100007109`, `100007110`, `100007111`, `100007113`  
`100007114`, `100007115`, `100007116`, `100007117`, `100007118`, `100007119`, `100007132`, `100007133`, `100007134`, `100007135`  
`100007136`, `100007137`, `100007138`, `100007139`, `100007140`, `100007141`, `100007142`, `100007143`, `100007144`, `100007145`  
`100007232`, `100007233`, `100007234`, `100007235`, `100007236`, `100007237`, `100007238`, `100007239`, `100007240`, `100007241`  
`100007242`, `100008101`, `100008102`, `100008103`, `100008104`, `100008105`, `100008106`, `100008107`, `100008108`, `100008109`  
`100008110`, `100008111`, `100008112`, `100008114`, `100008115`, `100008116`, `100008117`, `100008118`, `100008119`, `100008120`  
`100008121`, `100008122`, `100008123`, `100008124`, `100008125`, `100008126`, `100008127`, `100008128`, `100008129`, `100008130`  
`100008131`, `100008132`, `100008133`, `100008134`, `100008222`, `100008223`, `100008224`, `100008225`, `100008226`, `100008227`  
`100008228`, `100008229`, `100008230`, `100008231`, `100008232`, `100009101`, `100009102`, `100009103`, `100009104`, `100009105`  
`100009106`, `100009107`, `100009108`, `100009109`, `100009110`, `100009111`, `100009112`, `100009113`, `100009201`, `100009202`  
`100009203`, `100009204`, `100009205`, `100009206`, `100009207`, `100009208`, `100009209`, `100009210`, `100009211`, `1000101`  
`100010101`, `100010102`, `100010103`, `100010104`, `100010105`, `100010106`, `100010107`, `100010108`, `100010109`, `100010110`  
`100010111`, `1000102`, `100010201`, `100010202`, `100010203`, `100010204`, `100010205`, `100010206`, `100010207`, `1000103`  
`100011101`, `100011102`, `100011103`, `100011104`, `100011105`, `100011106`, `100011107`, `100011108`, `100011109`, `100011201`  
`100011202`, `100011203`, `100011204`, `100011205`, `100011206`, `100012101`, `100012102`, `100012103`, `100012104`, `100012105`  
`100012106`, `100012107`, `100012108`, `100012109`, `100012201`, `100012202`, `100012203`, `100012204`, `100012205`, `100012206`  
`100013101`, `100013102`, `100013103`, `100013104`, `100013105`, `100013106`, `100013107`, `100013108`, `100013109`, `100013110`  
`100013201`, `100013202`, `100013203`, `100013204`, `100013205`, `100013206`, `1000201`, `1000202`, `1000203`, `1000204`  
`1000205`, `1000206`, `1000207`, `1000208`, `1000209`, `1000210`, `1000211`, `1000301`, `1000302`, `1000303`  
`1000304`, `1000305`, `1000306`, `1000307`, `1000308`, `1000309`, `1000310`, `1000311`, `1000401`, `1000402`  
`1000403`, `1000404`, `1000405`, `1000406`, `1000407`, `1000408`, `1000409`, `1000410`, `1000411`, `1000412`  
`1000413`, `1000501`, `1000502`, `1000503`, `1000504`, `1000505`, `1000506`, `1000508`, `1000509`, `1000510`  
`1000511`, `1000512`, `1000513`, `1000514`, `1000515`, `1000601`, `1000602`, `1000603`, `1000604`, `1000605`  
`1000606`, `1000607`, `1000611`, `1000612`, `1000613`, `1000614`, `1000615`, `1000616`, `1000617`, `1000618`  
`1000701`, `1000702`, `1000703`, `1000704`, `1000705`, `1000706`, `1000707`, `1000708`, `1000709`, `1000710`  
`1000711`, `1000713`, `1000714`, `1000715`, `1000717`, `1000718`, `1000719`  

### 110? (3)

`1100101`, `1100102`, `1100103`  

### 300? (97)

`300001001`, `300001003`, `300001101`, `300001102`, `300001103`, `300001104`, `300001105`, `300001106`, `300001201`, `300001202`  
`300001203`, `300001204`, `300001205`, `300001206`, `300002101`, `300002102`, `300002103`, `300002104`, `300002105`, `300002106`  
`300002201`, `300002202`, `300002203`, `300002204`, `300002205`, `300002206`, `300003101`, `300003102`, `300003103`, `300003104`  
`300003105`, `300003106`, `300003201`, `300003202`, `300003203`, `300003204`, `300003205`, `300003206`, `300004101`, `300004102`  
`300004103`, `300004104`, `300004105`, `300004106`, `300004201`, `300004202`, `300004203`, `300004204`, `300004205`, `300004206`  
`300005101`, `300005102`, `300005103`, `300005104`, `300005105`, `300005106`, `300005201`, `300005202`, `300005203`, `300005204`  
`300005205`, `300005206`, `300006101`, `300006102`, `300006103`, `300006104`, `300006105`, `300006106`, `300006201`, `300006202`  
`300006203`, `300006204`, `300006205`, `300006206`, `300007101`, `300007102`, `300007103`, `300007104`, `300007105`, `300007201`  
`300007202`, `300007203`, `300007204`, `300007205`, `300008101`, `300008102`, `300008103`, `300008104`, `300008105`, `300008201`  
`300008202`, `300008203`, `300008204`, `300008205`, `3000101`, `3000102`, `3000103`  

### 400? (75)

`400001101`, `400001102`, `400001103`, `400001104`, `400001105`, `400001106`, `400001201`, `400001202`, `400001203`, `400001204`  
`400001205`, `400001206`, `400002101`, `400002102`, `400002103`, `400002104`, `400002105`, `400002106`, `400002201`, `400002202`  
`400002203`, `400002204`, `400002205`, `400002206`, `400003101`, `400003102`, `400003103`, `400003104`, `400003105`, `400003106`  
`400003201`, `400003202`, `400003203`, `400003204`, `400003205`, `400003206`, `400004101`, `400004102`, `400004103`, `400005101`  
`400005102`, `400005103`, `400006101`, `400006102`, `400006103`, `400007101`, `400007102`, `400007103`, `400008101`, `400008102`  
`400008103`, `400009101`, `400009102`, `400009103`, `4000101`, `400010101`, `400010102`, `400010103`, `4000102`, `4000103`  
`4000104`, `4000105`, `4000106`, `4000201`, `4000202`, `4000203`, `4000204`, `4000205`, `4000206`, `4000301`  
`4000302`, `4000303`, `4000304`, `4000305`, `4000306`  

### 410? (18)

`4100101`, `4100102`, `4100103`, `4100104`, `4100105`, `4100106`, `4100201`, `4100202`, `4100203`, `4100204`  
`4100205`, `4100206`, `4100301`, `4100302`, `4100303`, `4100304`, `4100305`, `4100306`  

### 500? (15)

`500001001`, `500001002`, `500002001`, `500002002`, `500003001`, `500003002`, `500004001`, `500004002`, `500004003`, `500004004`  
`500009101`, `500009102`, `500009103`, `500009104`, `500009105`  

### 600? (10)

`600001101`, `600001102`, `600002101`, `600002102`, `600003101`, `600003102`, `600004101`, `600004102`, `600005101`, `600005102`  

### 601? (7)

`601001101`, `601001102`, `601001103`, `601002101`, `601002102`, `601002103`, `601002104`  

### 602? (7)

`602001101`, `602001102`, `602001103`, `602002101`, `602002102`, `602002103`, `602002104`  

### 603? (7)

`603001101`, `603001102`, `603001103`, `603002101`, `603002102`, `603002103`, `603002104`  

### 604? (7)

`604001101`, `604001102`, `604001103`, `604002101`, `604002102`, `604002103`, `604002104`  

### 609? (4)

`609001101`, `609001102`, `609001103`, `609001104`  

### 610? (4)

`610001101`, `610001102`, `610001103`, `610001104`  

### 611? (3)

`611001101`, `611001102`, `611001103`  

### 612? (3)

`612001101`, `612001102`, `612001103`  

### 613? (4)

`613001101`, `613001102`, `613001103`, `613001104`  

### 614? (4)

`614001101`, `614001102`, `614001103`, `614001104`  

### 619? (3)

`619001101`, `619001102`, `619001103`  

### 620? (3)

`620001101`, `620001102`, `620001103`  

### 621? (4)

`621001101`, `621001102`, `621001103`, `621001104`  

### 622? (3)

`622001101`, `622001102`, `622001103`  

### 623? (4)

`623001101`, `623001102`, `623001103`, `623001104`  

### 625? (4)

`625001101`, `625001102`, `625001103`, `625001104`  

### 626? (4)

`626001101`, `626001102`, `626001103`, `626001104`  

### 627? (4)

`627001101`, `627001102`, `627001103`, `627001104`  

### 628? (4)

`628001101`, `628001102`, `628001103`, `628001104`  

### 629? (2)

`629001101`, `629001102`  

### 630? (2)

`630001101`, `630001102`  

### 631? (2)

`631001101`, `631001102`  

### 632? (2)

`632001101`, `632001102`  

### 633? (2)

`633001101`, `633001102`  

### 634? (2)

`634001101`, `634001102`  

### 635? (2)

`635001101`, `635001102`  

### 636? (2)

`636001101`, `636001102`  

### 637? (2)

`637001101`, `637001102`  

### 638? (2)

`638001101`, `638001102`  

### 640? (4)

`640001101`, `640001102`, `640001103`, `640001104`  

### 641? (4)

`641001101`, `641001102`, `641001103`, `641001104`  

### 642? (4)

`642001101`, `642001102`, `642001103`, `642001104`  

### 644? (3)

`644001101`, `644001102`, `644001103`  

### 645? (3)

`645001101`, `645001102`, `645001103`  

### 646? (3)

`646001101`, `646001102`, `646001103`  

### 647? (3)

`647001101`, `647001102`, `647001103`  

### 648? (3)

`648001101`, `648001102`, `648001103`  

### 660? (4)

`660001101`, `660001102`, `660001103`, `660001104`  

### 661? (4)

`661001101`, `661001102`, `661001103`, `661001104`  

### 662? (4)

`662001101`, `662001102`, `662001103`, `662001104`  

### 900? (11)

`900001101`, `900001102`, `900001103`, `900001104`, `900001105`, `900001106`, `900001107`, `900001108`, `900001109`, `9000101`  
`9000102`  

### 980? (1)

`98000101`  

### 982? (60)

`982000011`, `982000012`, `982000013`, `982000021`, `982000022`, `982000023`, `982000024`, `982000031`, `982000032`, `982000033`  
`982000034`, `982000041`, `982000051`, `982000061`, `982000071`, `982000081`, `982000091`, `982000092`, `982000101`, `982000111`  
`982000121`, `982000131`, `982000132`, `982000141`, `982000151`, `982000161`, `982000171`, `982000201`, `982000211`, `982000241`  
`98200101`, `98200102`, `98200103`, `98200201`, `98200202`, `98200203`, `98200204`, `98200301`, `98200302`, `98200303`  
`98200304`, `98200401`, `98200501`, `98200601`, `98200701`, `98200801`, `98200901`, `98200902`, `98201001`, `98201101`  
`98201201`, `98201301`, `98201302`, `98201401`, `98201501`, `98201601`, `98201701`, `98202001`, `98202101`, `98202401`  

### 983? (105)

`983000021`, `983000041`, `983000051`, `983000061`, `983000063`, `983000071`, `983000081`, `983000091`, `983000101`, `983000102`  
`983000111`, `983000121`, `983000131`, `983000151`, `983000161`, `983000171`, `983000181`, `983000191`, `983000201`, `983000402`  
`983000403`, `98300202`, `98300401`, `98300402`, `98300501`, `98300601`, `98300603`, `98300701`, `98300801`, `98300901`  
`98301001`, `98301002`, `98301101`, `98301201`, `98301301`, `98301501`, `98301601`, `98301701`, `98301801`, `98301901`  
`98302001`, `98380101`, `98380201`, `98380301`, `98380401`, `983810001`, `983810011`, `983810021`, `983810031`, `983810041`  
`983810051`, `983810061`, `983810071`, `983810081`, `983810121`, `983810131`, `983810141`, `983810151`, `983810161`, `983810171`  
`983810181`, `983820011`, `983820021`, `983820031`, `983820041`, `983820051`, `983820061`, `983820071`, `983820101`, `983820111`  
`983820121`, `983820131`, `983820161`, `983820171`, `983820181`, `983830011`, `983830021`, `983830031`, `983830041`, `983830051`  
`983830061`, `983830071`, `983830081`, `983830101`, `983830111`, `983830121`, `983830131`, `983830161`, `983830171`, `983830181`  
`983840011`, `983840021`, `983840031`, `983840041`, `983840051`, `983840061`, `983840071`, `983840081`, `983840091`, `983840101`  
`983840111`, `983840121`, `983840161`, `983840171`, `983840181`  

### 990? (12)

`99000101`, `99000102`, `99000103`, `990001101`, `990001102`, `990001103`, `990001104`, `990001105`, `990001106`, `990001108`  
`990001109`, `990001110`  
