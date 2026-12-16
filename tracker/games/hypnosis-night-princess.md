Bloch: `bloch:re-hypnosis-night-princess`
Canonical paths: /mnt/bulk2/originals/Hypnosis_Night_Princess; /mnt/bulk2/cleanroom-archive-20261214/re/hypnosis-night-princess

# Hypnosis_Night_Princess

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/016-hypnosis-night-princess.md`
(Pax takeover lane batch 4, 2026-12-14; seal `8642a41b…`).

## Source resolution

The row sat on HOLD over "multiple holdings"; an estate-wide
search found no second holding. The originals directory
carries exactly one build, `Hypnosis Knight-Princess-v1.02`,
which is the source of record.

## What was extracted

- Census AGREE (walk + hashes, GNU find): 6,574 files /
  2,935,579,957 B. `data/` holds 369 JSON files; `img/live2d`
  1,449; `audio/se` 2,179.
- Engine: **RPG Maker MZ** (NW.js shell), gameTitle
  "Hypnosis Knight-Princess v1.02", locale ja_JP.
- Dialogue census: **65,829 Show-Text lines** extracted from
  event commands across all maps and common events.

## Mechanisms found (mapped to the fleet)

- **Database-and-event-command model:** all logic and text
  in 369 data JSONs; the scenario is a flat command stream
  over the map/event graph.
- **Live2D as a picture layer:** the `PictureLive2D` plugin
  renders per-character Live2D model sets (expression /
  attack / bust variants) through the picture system.
- **Plugin architecture (52):** Effekseer particles,
  QuestSystem, SimpleVoice, NUUN battle presentation,
  dialogue-UI suite; `ImageSourceDecrypter` marks the image
  assets as runtime-decrypted (noted, not exercised).

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

English is the shipped main language (proven at dialogue
level: 1,783,818 Latin vs 17,887 CJK chars in dialogue).
Follow-on named: translate the residual ~1,560-line Japanese
dialogue cluster (incl. a meta promotional in-joke scene) in
a deliverable copy via the localization pipeline — Owner eye
gate.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)

## ASTRA corpus-RE follow-on (2026-12-15)

Studied for the ASTRA 6.3 curative plan (problems 3/4/7) in
`~/workspace/astra-corpus-re-20261215/RECORD.md` (Pax lane, hatch;
seal `6fe7d4c1…`), WS1. Findings: no expression layer exists in
this title (0/110 model3 declare Expressions, zero .exp3 files,
the expression plugin command is never called) — expressions are
looping motions with constant face-parameter vectors over a
single part set, so features are single-source by construction.
Its 45 portrait states across 7 models were packaged as the
detector-sensitivity ground-truth set (primo
`~/.local/share/pax/astra-corpus-re-20261215/ws1-swap-events.json`).
