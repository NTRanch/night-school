Bloch: `bloch:re-hypnotan`
Canonical paths: /mnt/bulk2/originals/HypnoTan; /mnt/bulk2/cleanroom-archive-20261214/re/hypnotan

# HypnoTan

§3: CLEARED (Owner walk 2026-12-14, against the dossier's UNDETERMINED lean).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/008-hypnotan.md`
(Pax takeover lane batch 2, 2026-12-14; seal `4c9b4899…`),
incorporating the cleanroom programme's banked RE for this title.

## Source resolution

The row sat on HOLD over a zip and a loose Unity tree. Hash
comparison proved 36 of 37 files identical; the sole difference
is `output_log.txt` (2,704 B in the zip, 3,203 B loose) — a
runtime log the loose tree rewrote on a later launch, named in
the record so it is never quoted as a content divergence. One
build. Canonical source: `HypnoTanV1.5.zip`, SHA-256 `059143bf…`.

## What was extracted

- Census AGREE (this pass's Python walk + hashes, GNU find,
  prior cleanroom census): 37 files, 1,071,128,673 B; holding
  38 files / 1,148,776,105 B. Bulk is one streamed-assets file
  (~1.04 GB `.resS`).
- Engine: **Unity 5.4.3f1** (the shipped `output_log.txt`), Mono.
  Product: **"Virtual Hypno-Tan"**, company EdgeOTM.
- Prior estate RE (cleanroom archive): full Assembly-CSharp
  decompilation (11,648 lines + firstpass + uCPf), string
  expansion (462,484 chars), MonoBehaviour key-values extraction.

## Mechanisms found (mapped to the fleet)

- **Data-driven outfit system:** the character ("Erika") is
  dressed from serialized `Outfit` rows — colour triples + named
  sets (Harem, Nurse, Maid-ika, Bunny, Military, …) with
  hide-object toggles: wardrobe as data over one rig.
- **Prop-animation UI surfaces:** ModeUI / MusicUI / VisorUI /
  EarUI / BackgroundUI with animated hypnosis props (pendulum,
  pocket watch, vignettes) — the held-composition class: one
  character, small animated prop cycles.

## Fleet additions

Source resolution, reconciled census, and mappings banked in the
per-title record; no fleet code built by this pass.

## Translation

Complete-by-origin: the banked string expansion (462,484 chars)
contains 0 CJK; all surfaced text is English. No Japanese text
surface and no localization files exist in the build.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
