Bloch: `bloch:re-married-woman-hypnosis`
Canonical paths: /mnt/bulk2/originals/Married_Woman_Hypnosis; /mnt/bulk2/cleanroom-archive-20261214/re/married-woman-hypnosis

# Married_Woman_Hypnosis

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/023-married-woman-hypnosis.md`
(Pax takeover lane batch 5, 2026-12-14; seal `6c74d65a…`).

## Source resolution

The row sat on HOLD over three holdings that are one
build: a loose tree, `Married Woman Hypnosis.rar`
(54,132,005 B, SHA-256 `898d9097…`), and
`extracted.tar.zst` (62,796,718 B, SHA-256 `9309e240…`).
Both archives were extracted read-only and hash-compared —
**196 of 196 files byte-identical** to the loose tree on
both comparisons. Source of record: the rar; the loose
tree and the tar.zst are its extracted copies.

## What was extracted

- Census AGREE (walk + hashes, GNU find, both archive
  extractions): 196 files / 179,047,117 B.
- Engine: **Unity 2022.3.55f1**, Mono. Company `Sinister`,
  product "Hitozuma Saimin".
- Object census (UnityPy): 2,168 MonoScripts, 946
  MonoBehaviours, 578 GameObjects, 98 Texture2D, 40
  AudioClips, 35 AnimationClips, 33 TextAssets, 16
  AnimatorControllers.

## Mechanisms found (mapped to the fleet)

- **Live2D Cubism character layer:** the 33 TextAssets
  are Cubism data — `.model3`/`.cdi3` definitions and
  `.motion3` motions for the character "Reika" plus scene
  motions (front/back/side/xray variants) — articulated
  Live2D scenes under 16 AnimatorControllers, the
  Live2D-over-Unity shape of row 018.
- **Scenario text is not in TextAssets:** the dialogue
  carrier is the 946 MonoBehaviours' serialized payloads
  (counted, not decoded).

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

Not proven complete-by-origin: no English surface exists
in any readable carrier. Follow-on named in the record:
MonoBehaviour payload decode; translation in a
deliverable copy via the localization pipeline if
Japanese-only (Owner eye gate).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)

## ASTRA corpus-RE follow-on (2026-12-15)

Studied (light pass) for the ASTRA 6.3 curative plan in
`~/workspace/astra-corpus-re-20261215/RECORD.md` (Pax lane, hatch;
seal `6fe7d4c1…`), WS2. §3 CLEARED per this page's record. Its
Cubism population decodes: 8 unique models, 30 motion3,
16 cdi3, zero exp3 and no Expressions declared. The models are
single-scene articulated illustrations (3–8 generic parameters,
no face parameter set); the discrete mechanism is whole-model
swap per scene state, not an expression system.
