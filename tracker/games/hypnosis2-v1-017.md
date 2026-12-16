Bloch: `bloch:re-hypnosis2-v1-017`
Canonical paths: /mnt/bulk2/originals/Hypnosis2_v1.017

# Hypnosis2_v1.017

§3: CLEARED (Pax Addendum 9 / Owner walk; also in the
2026-12-12 determinations of record).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/013-hypnosis2-v1017.md`
(Pax takeover lane batch 3, 2026-12-14; seal `ac7ab94a…`),
incorporating the estate Hypnosis2 programme's banked RE.

## Source resolution

The row sat on HOLD over two holdings that are not two
builds: `Hypnosis2_v1.017/` is the complete base game, and
`Hypnosis2/` is its uncensor patch (zip + an extracted copy,
proven byte-identical, 4 of 4 files). The patch is **not
applied** to the base tree — the base carries bundles under
the same three content-hash names with different sizes and
hashes, and its own catalog. Source of record: the v1.017
base tree; the patch is a censused overlay holding
(`Hypnosis2_Uncensor_1.017.zip`, SHA-256 `3072e9c9…`). The
separate tracker row for the `Hypnosis2` directory covers
that patch holding.

## What was extracted

- Census AGREE (walk + hashes, GNU find): base tree 312
  files / 908,718,630 B; patch dir 5 files / 51,799,284 B.
  Content ships as **266 Addressables bundles**.
- Engine: **Unity 6000.0.73f1**, IL2CPP, D3D12-only.
  Product: **"Hypnosis2"**, company azucat.
- Prior estate RE (Hypnosis2 programme, 2026-12-01): the
  episode corpus recovered over the 266 bundles (33 of 37
  scripts, 296 commands, 22 commandIds), the scene-database
  shape, the full text format, and a runtime study verifying
  launch to the language-select screen.

## Mechanisms found (mapped to the fleet)

- **Episodes as fixed-shape command lists:** flat records
  (`commandId, ifOperation, indent, i0–i5, f0–f4, b0–b3,
  s0, s1`) driving text segments, choices over a flat
  variable store, IF chains, Timeline set-pieces, camera and
  SE/BGM by key — a bytecode-style ADV format; the fleet's
  clean-room build already emits this shape.
- **Voiced scenes as record streams:** 57 scene directories;
  3,134 voice + lip-sync pairs (1:1); a MemoryPack scene/line
  database naming each line's scene, voice, lip-sync and
  inline text — the voiced line as the atomic unit.
- **Addressables overlay patching:** the uncensor patch is
  same-key bundle replacement plus a replacement catalog.

## Fleet additions

Census, source resolution, and mappings banked in the
per-title record; the mechanism build-out lives in the
Hypnosis2 programme's own records.

## Translation

Complete-by-origin: every text line ships in the
five-language shape (JP / EN / zh-CN / zh-TW / KO) with
rating and expression fields, in the episode texts and the
scene database alike; English documentation ships
(`doc/readme_en.txt`) and the build opens on a
language-select screen.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
