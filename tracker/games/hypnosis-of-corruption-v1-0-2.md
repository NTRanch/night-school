Bloch: `bloch:re-hypnosis-of-corruption-v1-0-2`
Canonical paths: /mnt/bulk2/originals/Hypnosis_of_Corruption-v1.0.2; /mnt/bulk2/cleanroom-archive-20261214/re/hypnosis-of-corruption-v1.0.2

# Hypnosis_of_Corruption-v1.0.2

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/017-hypnosis-of-corruption.md`
(Pax takeover lane batch 4, 2026-12-14; seal `a0a21504…`).

## Source resolution

The row sat on HOLD over an "unsupported container": the
originals holding is a single 7z (353,171,170 B, SHA-256
`03ce62c7…`, hash-pinned, unopened). Dot's staging run
extracted and verified it (STAGED-VERIFIED); the staged tree
is the source of record.

## What was extracted

- Census AGREE (walk + hashes, GNU find, staging census):
  37 files / 1,445,082,420 B — most of it one streamed-media
  file (`resources.assets.resS`, 1,179,872,608 B).
- Engine: **Unity 2022.1.23f1**, IL2CPP. Company `chuinora`,
  product "Hypnosis of Corruption".
- Object census (UnityPy): 994 TextAssets, 2,382 Texture2D,
  2,386 Sprite, 301 AudioClip across the asset files;
  level2 is the main scene (647 GameObjects).

## Mechanisms found (mapped to the fleet)

- **Scenario as a plain-text DSL:** 512 TextAsset scripts in
  a directive format (background / BGM / character entrance
  + expression / conditional branch on named flags / Goto)
  interleaved with named-speaker dialogue — ingestible
  line-for-line by an episode/timeline compiler.
- **Spreadsheet data tables:** 482 TextAssets are embedded
  OOXML (xlsx) payloads — the database ships as spreadsheets
  inside the asset file.
- **Named-variable state:** script directives mutate named
  H-state variables with presentation attached; the state
  model lives in the scenario data, not code.

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

Not complete-by-origin: the scenario corpus is Japanese
(361,988 CJK chars across the TextAssets; no English scenario
surface found). Follow-on named: full translation of the
512-script DSL corpus via the localization pipeline,
deliverable copy only.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
