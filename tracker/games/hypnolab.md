Bloch: `bloch:re-hypnolab`
Canonical paths: /mnt/bulk2/originals/Hypnolab; /mnt/bulk2/cleanroom-archive-20261214/re/hypnolab

# Hypnolab

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/010-hypnolab.md`
(Pax takeover lane batch 3, 2026-12-14; seal `304072bc…`),
incorporating the cleanroom programme's banked RE for this title.

## Source resolution

The row sat on HOLD over a zip and a loose tree. Hash
comparison proved all 214 files identical — one build.
Canonical source: `Hypnolab_VR_v1.4.1_OutbreakGames.zip`,
SHA-256 `98db59f0…`.

## What was extracted

- Census AGREE (this pass's zip-extraction walk + hashes, GNU
  find, prior cleanroom census): 214 files, 1,531,813,451 B;
  holding 215 files / 2,794,786,177 B. Bulk is one content
  bundle, `data.unity3d` (1,129,672,807 B).
- Engine: **Unity 2019.4.10f1**, Mono. Product: **"Hypnolab
  VR"**, company OutBreak Games. SteamVR bindings ship in
  StreamingAssets.
- Prior estate RE (cleanroom archive): full Assembly-CSharp
  decompilation (2,540 files, 240,609 lines, incl. VRTK, BNG
  and the Valve VR InteractionSystem).

## Mechanisms found (mapped to the fleet)

- **Dual input rigs, one build:** VR Mode / Mouse Mode
  launchers and an InputMode switch run the same scenes on a
  VR rig or a desktop mouse rig.
- **Hypnosis prop interaction:** VRTK interactables with
  semantic tags (HypnoGun, CrystalPendant, MetalPendant,
  Microphone) over the game's MMVR event layer, with trance
  audio tracks switched as game state and a live microphone
  panel.
- **Body/blend system:** BodySwitcher / BodyConfiguration /
  BonesOnlyBlendSystem swap and blend character bodies from
  configuration data; post-processing profiles are animated
  as keyframed data.

## Fleet additions

Source resolution, reconciled census, and mappings banked in
the per-title record; no fleet code built by this pass.

## Translation

No Japanese text surface found: 0 CJK characters in the
decompiled code's string literals (2,540 files) and no
localization files in the tree. The compressed `data.unity3d`
bundle's serialized UI text was not text-censused — follow-on
named in the record (UnityPy text census of the bundle).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
