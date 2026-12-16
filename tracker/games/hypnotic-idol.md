Bloch: `bloch:re-hypnotic-idol`
Canonical paths: /mnt/bulk2/originals/Hypnotic_Idol; /mnt/bulk2/cleanroom-archive-20261214/re/hypnotic-idol

# Hypnotic_Idol

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/019-hypnotic-idol.md`
(Pax takeover lane batch 5, 2026-12-14; seal `87c25199…`).

## Source resolution

The row sat on HOLD over three holdings. The 1.012 build
exists twice — loose tree and `Hypnotic_Idol_1.012.rar`
(267,943,459 B, SHA-256 `4ecdb967…`) — and the rar was
extracted read-only and hash-compared: **203 of 203 files
byte-identical** to the loose tree. Source of record: the
1.012 build (rar canonical). The third holding,
`Hypnotic_Idol-v1.033-DLC-cracked.zip` (261,923,037 B,
SHA-256 `debda8ba…`), is a different, newer build — 257
members / 370,524,723 B uncompressed — censused at member
level and hash-pinned in the record, named for the Owner's
walk.

## What was extracted

- Census AGREE (walk + hashes, GNU find, rar extraction):
  203 files / 415,535,803 B.
- Engine: **Unity 2022.3.15f1**, IL2CPP. Company `azucat`,
  product "HypnoticIdol" — the Hypnosis2 maker's engine
  generation.
- Object census (UnityPy, `data.unity3d`): 4,527
  MonoScripts, 1,477 MonoBehaviours, 847 GameObjects.
- Content: **173 Addressables bundles** + 1.59 MB catalog;
  the three largest bundles sampled are shader/material
  groups.

## Mechanisms found (mapped to the fleet)

- **XLua scripting layer:** the only loose TextAssets are
  XLua runtime scripts (`util.lua`, `profiler.lua`,
  `memory.lua`, `tdr.lua`) over the IL2CPP build.
- **Addressables content delivery:** all content ships as
  bundle groups under a catalog; the boot file is
  UI-dominated (842 RectTransforms, 523 CanvasRenderers),
  scenes and media live in the bundles.

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

Not proven complete-by-origin: no English surface was
read — the readable TextAssets are engine/XLua runtime
only and the catalog carries no localization tables.
Follow-on named in the record: full 173-bundle census plus
MonoBehaviour payload decode; translation in a deliverable
copy if Japanese-only (Owner eye gate).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
