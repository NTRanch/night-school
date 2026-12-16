Bloch: `bloch:re-hypnotic-eyes-v1-0`
Canonical paths: /mnt/bulk2/originals/Hypnotic_Eyes_v1.0; /mnt/bulk2/cleanroom-archive-20261214/re/hypnotic-eyes-v1.0

# Hypnotic_Eyes_v1.0

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/018-hypnotic-eyes.md`
(Pax takeover lane batch 4, 2026-12-14; seal `df6cae45…`).

## Source resolution

The row sat on HOLD over two holdings that are one build:
the loose tree and `Hypnotic_Eyes_v1.0.zip` (728,561,264 B,
SHA-256 `5bc129d2…`). The zip was extracted read-only and
hash-compared — **159 of 159 files byte-identical** to the
loose tree (whose 160th file is the zip itself). Source of
record: the zip. The separate tracker row `Hypnotic_Eyes`
(no version suffix) is named in the record for the Owner's
walk.

## What was extracted

- Census AGREE (walk + hashes, GNU find, zip extraction):
  loose tree 160 files / 1,881,503,929 B; zip population
  159 files / 1,152,942,665 B.
- Engine: **Unity 2022.3.62f3**, Mono. Company `aquma`,
  product "HYPNOTIC EYES".
- Object census (UnityPy): 53 TextAssets, 34 VideoClips,
  10 AnimationClips, 5 AnimatorControllers, 3,258
  MonoBehaviours in `resources.assets`.

## Mechanisms found (mapped to the fleet)

- **Naninovel VN engine:** scenario scripts as TextAssets
  under Elringus.Naninovel, with a custom command set
  (`TypeCache` enumerates e.g. `FlipChar`).
- **Managed localization documents:** per-language
  TextAsset documents (base Russian; en/fr/es/ko/ja/zh)
  keyed to the same scripts, plus per-language
  `CharacterNames` / `DefaultUI` managed text.
- **Live2D character layer:** Live2D Cubism + DOTween +
  Unity 2D Animation/IK; video set-pieces (34 VideoClips).

## Fleet additions

Census and mappings banked in the per-title record. A prior
estate artefact exists: `remakes/HypnoEyes/HypnoEyes.blend`.

## Translation

Complete-by-origin for English: the English localization
documents ship in the build (AYANE en 61,679 chars; OP,
CharacterNames, DefaultUI en documents). Base language is
Russian, recorded for any future re-translation.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)

## ASTRA corpus-RE follow-on (2026-12-15)

Checked for the ASTRA 6.3 curative plan in
`~/workspace/astra-corpus-re-20261215/RECORD.md` (Pax lane, hatch;
seal `6fe7d4c1…`), WS2. §3 CLEARED per this page's record.
Live2D is present (Cubism runtime, 5 embedded MOC3 payloads) but
no .model3/.exp3 JSON exists in the build and the scenario
TextAssets carry no readable direction commands — the expression
structure is not readable from the shipped artefacts at this
pass level (model definitions sit in undecoded MonoBehaviour
payloads). Named limit, not studied in depth.
