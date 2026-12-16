Bloch: `bloch:re-hypno-rhythm`
Canonical paths: /mnt/bulk2/originals/Hypno_Rhythm; /mnt/bulk2/cleanroom-archive-20261214/re/hypno-rhythm

# Hypno_Rhythm

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/009-hypno-rhythm.md`
(Pax takeover lane batch 3, 2026-12-14; seal `9a1e2652…`),
incorporating the cleanroom programme's banked RE for this title.

## Source resolution

The row sat on HOLD over a zip and a loose Unity tree. Hash
comparison proved all 187 files identical — one build.
Canonical source: `HypnoRhythm v0.1.zip`, SHA-256 `f5db6bbb…`.

## What was extracted

- Census AGREE (this pass's zip-extraction walk + hashes, GNU
  find, prior cleanroom census): 187 files, 168,239,402 B;
  holding 188 files / 213,584,843 B.
- Engine: **Unity 6000.0.32f1**, Mono. Product:
  **"HypnoRhythm"**, company RoukieStudio.
- Prior estate RE (cleanroom archive): Assembly-CSharp
  decompilation (49 files, 5,637 lines incl. Reaktion and
  Kino), a beatmap extraction, a UI-text extraction (23
  strings).

## Mechanisms found (mapped to the fleet)

- **Beatmaps as JSON data:** `bpm` + a `beats` index array,
  consumed by ScriptableObject song/level data and a
  RhythmManager dispatching to judgement listeners (PERFECT /
  GOOD trigger handlers) — the chart is data over a beat grid.
- **Hypnosis as a post-processing stack:** a family of
  full-screen shader effects (Kino glitch, CorruptedVram,
  Unsync, BleedingColors, CRT, Scanner, Tint, eye-silhouette)
  driven by shared ShaderParams — subliminal interference as
  parameterized shader passes; maps to torogao's
  hypno-technique shader layer.
- **Procedural micro-motion:** Reaktion ConstantMotion /
  JitterMotion components.

## Fleet additions

Source resolution, reconciled census, and mappings banked in
the per-title record; no fleet code built by this pass.

## Translation

Complete-by-origin: the banked UI-text extraction (23 strings)
contains 0 Japanese-bearing lines; all player-facing text is
English and no localization files exist in the build.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
