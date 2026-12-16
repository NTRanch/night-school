Bloch: `bloch:re-jubakusennnou`
Canonical paths: /mnt/bulk2/originals/JubakuSennnou; /mnt/bulk2/dot/re-pass-20261213/staged/021-jubakusennnou

# JubakuSennnou

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/021-jubakusennnou.md`
(Pax takeover lane batch 5, 2026-12-14; seal `48a4dd0b…`).

## Source resolution

The row sat on HOLD: the originals holding is a lone
`.rar` (119,774,432 B, SHA-256 `535458ec…`), hash-pinned
**unopened**. Source of record: Dot's STAGED-VERIFIED
staged tree (staging record: 239 files / 715,634,662 B,
names match, spot hashes OK), confirmed by this pass's
dual census.

## What was extracted

- Census AGREE (walk + hashes, GNU find, staging record):
  239 files / 715,634,662 B; 28 level files, 29
  sharedassets files.
- Engine: **Unity 2021.2.18f1**, Mono. Product
  "Jubakusennou" (DefaultCompany).
- Object census (UnityPy): 875 Texture2D, 851 Sprite,
  227 AnimationClips, 218 AudioClips, 43
  AnimatorControllers, 308 MonoBehaviours, 1,764
  MonoScripts.

## Mechanisms found (mapped to the fleet)

- **Bespoke code layer:** `Assembly-CSharp.dll` is the
  only game assembly — no VN-framework dll; first-party
  code over the Unity 2D stack (2D Animation/IK,
  SpriteShape, Tilemap extras).
- **Sprite-sheet animation architecture:** 851 sprites
  driven by 227 clips under 43 controllers — an
  animation-first 2D title.
- **No TextAsset text carrier:** the only TextAssets are
  Unity's line-breaking defaults; scenario text sits in
  MonoBehaviour payloads (counted, not decoded).

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

Not assessable as complete-by-origin: no readable text
surface exists at census level (Japanese `redme.txt`, no
localization files). Follow-on named in the record:
MonoBehaviour typetree decode to reach the scenario
corpus (Owner eye gate).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
