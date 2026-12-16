Bloch: `bloch:re-immoral-office-hypno-switch-v26-04-01`
Canonical paths: /mnt/bulk2/originals/Immoral_Office_Hypno_Switch_v26-04-01; /mnt/bulk2/cleanroom-archive-20261214/re/immoral-office-hypno-switch-v26-04-01

# Immoral_Office_Hypno_Switch_v26-04-01

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/020-immoral-office-hypno-switch.md`
(Pax takeover lane batch 5, 2026-12-14; seal `0a8e148e…`).

## Source resolution

The row sat on HOLD: the originals holding is a lone
`.rar` (1,153,429,293 B, SHA-256 `e064e91e…`), hash-pinned
**unopened** — no password or decryption work. Source of
record: Dot's STAGED-VERIFIED staged tree (staging record:
4,334 files / 1,476,775,963 B, names match, spot hashes
OK), confirmed by this pass's dual census.

## What was extracted

- Census AGREE (walk + hashes, GNU find, staging record):
  4,334 files / 1,476,775,963 B.
- Engine: **RPG Maker MV on NW.js**. `System.json` title
  "Immoral office : Hypno Switch", locale `ko_KR`.
- Population: 748 data JSONs; 2,228 `.rpgmvp` encrypted
  images; 364 `.rwebm` movies; 264 `.ogg`.

## Mechanisms found (mapped to the fleet)

- **Scenario-table VN layer:** a bespoke `ScenarioManager`
  plugin drives `ScenarioData.rcsv` (2,149,007 B) — the
  main scenario corpus sits outside the map JSONs (948
  dialogue lines measured in the maps themselves).
- **Diegetic smartphone + meta systems:** 23 plugins —
  phone-UI suite (`MyPhoneUI_Core/Quest/Friend`),
  `MyGallerySystem`, `MyQuestHUD`, `EndingPointHUD`,
  `AchievementSystem/Tracker`.
- **Steam + localization layer:** `OrangeGreenworks` /
  `steam_api64.dll`; `MyLanguageConfig` +
  `MySystemLocalization` with seven Steam-supported
  languages.

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

NOT complete-by-origin: base locale `ko_KR`, readable map
dialogue is Korean. A localization system ships (english
among seven supported languages) but its string tables
were not located or read, and the main scenario carrier
`.rcsv` is encoded. Follow-on named in the record: decode
the `.rcsv` format and locate the locale tables via the
localization pipeline (Owner eye gate).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
