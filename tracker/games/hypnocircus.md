Bloch: `bloch:re-hypnocircus`
Canonical paths: /mnt/bulk2/originals/HypnoCircus

# HypnoCircus

§3: CLEARED (Owner walk 2026-12-14, against the dossier's UNDETERMINED lean).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/004-hypnocircus.md`
(Pax takeover lane batch 2, 2026-12-14; seal `0d5d22dd…`).

## Source resolution

One holding, two forms: the Godot single-file exe
(`hypnocircus v1.1.exe`, 300,356,432 B, SHA-256 `1aa50a18…`) and a
PE section dump of it (`exe-contents/`, 21 files / 109,192,095 B)
whose `pck` carve had failed (8-byte stub). This pass superseded
the dump with a full GDRE extraction/recovery run on a verified
copy of the exe.

## What was extracted

- Census AGREE on every leg: exe-contents 21 files / 109,192,095 B
  (Python walk + hashes, GNU find); GDRE list 154 packed files;
  GDRE extract tree 155 files / 191,146,529 B; GDRE recovery tree
  294 files / 230,109,707 B with **5/5 scripts decompiled**.
- Embedded PCK at exe offset 109,196,288: pack format v4,
  **Godot 4.7.1**. Content: 36 `.ogv` videos, 30 `.ctex`,
  5 scripts, 4 scenes, 4 shaders, audio.

## Mechanisms found (mapped to the fleet)

- **State-keyed video performance:** the character is 36
  pre-rendered `.ogv` clips in state sets (normal / dazed / nude)
  selected by Hype/Corruption bars (`main.gd`, 6,407 lines;
  `GameState.gd` unlock state + `save.json`). Clean-room form:
  a state→clip table compiled from a frozen spec.
- **Show-management shell:** menu / shop (act unlocks) / ending,
  reputation bar — an ardor scaffold spec input.
- **Camera + shader layer:** photo mechanic with chroma-key and
  camera-blur shaders, CRT vignette over the stage.

Product: `config/name="hypno circus"`.

## Fleet additions

First full RE of this title (no prior estate work existed);
the estate's GDRE route proven on the newest PCK format (v4).
No fleet code built by this pass.

## Translation

Complete-by-origin: all script strings (614) and scene UI texts
are English, 0 CJK. Portuguese survives only in asset filenames,
which are not shipped text. Text baked into UI PNGs was not
OCR-checked (named limit in the record).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
