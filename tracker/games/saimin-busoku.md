Bloch: `bloch:re-saimin-busoku`
Canonical paths: /mnt/bulk2/originals/Saimin_Busoku

# Saimin_Busoku

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/024-saimin-busoku.md`
(Pax takeover lane batch 6, 2026-12-14; seal `a5dfdf89…`).

## Source resolution

The row was EXTRACTED-VERIFIED in Dot's sweep and was
re-verified, not re-extracted: the source zip
(`RJ01757173_trial.zip`, 336,771,138 B) re-hashes to the
sweep's hash of record (SHA-256 `854cc4c7…`), and the
extracted payload matches the sweep's FILES.json per-file on
all 196 files. The holding is a DLsite trial build
(RJ01757173).

## What was extracted

- Census AGREE (walk + hashes, GNU find, FILES.json):
  196 files / 1,284,576,617 B.
- Engine: **Unity 6000.2.13f1**, Mono. Company
  `SaiminBusoku`, product "SmStream3D". Three levels.
- Object census (UnityPy): 3,137 MonoScripts, 728
  MonoBehaviours, 554 GameObjects, 360 Texture2D, 127
  AudioClips, 116 Sprite, 62 Mesh, 10 TextAssets,
  5 AnimationClips, 4 VideoClips.

## Mechanisms found (mapped to the fleet)

- **Streamed heroine payload:** the heroine's content ships
  as one StreamingAssets bundle (`heroine.bundle`,
  34,489,551 B) — but it carries no UnityFS signature and
  loads zero objects in UnityPy: an encrypted/obfuscated
  bundle, inventoried, not decoded.
- **Runtime-animation library:** AloneSoft.VeryAnimation in
  Managed beside Assembly-CSharp — animation is
  library-driven at runtime rather than baked into the
  levels' 5 AnimationClips.
- **Scenario text is not in TextAssets:** the 10 TextAssets
  are engine system texts (the `Adv*` set); the dialogue
  carrier is the MonoBehaviour payloads and/or the bundle
  (counted, not decoded).

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

Not proven: the readable TextAssets are mixed
Japanese/English engine text (1,438 CJK vs 5,913 Latin
chars) with no scenario. Follow-on named in the record:
decode the heroine.bundle payload layer and the
MonoBehaviour typetrees, then assess.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
