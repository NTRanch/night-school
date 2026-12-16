Bloch: `bloch:re-hypnosis-card-v1-02`
Canonical paths: /mnt/bulk2/originals/Hypnosis.Card.v1.02; /mnt/bulk2/cleanroom-archive-20261214/re/hypnosis-card-v1.02

# Hypnosis.Card.v1.02

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/011-hypnosis-card-v102.md`
(Pax takeover lane batch 3, 2026-12-14; seal `ce3cb4ca…`),
incorporating the cleanroom programme's banked RE for this title.

## Source resolution

The row sat on HOLD over three holdings. The loose tree proved
byte-identical to the `Hypnosis.Card.v1.02.zip` extraction on
all 1,510 shared files; its sole extra file is a runtime save
(`Save/savedata.dat`, 11,283 B) from a past launch — one build.
`Hypno_card.zip` is a genuinely different, earlier Japanese
build of the same title, censused and hash-pinned in the
record, not the source of record. Canonical source:
`Hypnosis.Card.v1.02.zip`, SHA-256 `138cf7c6…`; earlier build
`Hypno_card.zip`, SHA-256 `e871452d…`.

## What was extracted

- Census AGREE on every leg: v1.02 extraction 1,510 files /
  796,636,133 B (this pass + cleanroom census); whole holding
  1,513 files / 1,608,270,131 B (walk + find); Hypno_card
  member census 424 files / 2,218,847,223 B (two methods).
- Engine: **Unity 2019.4.40f1c1**, Mono. Product:
  **"HyponsisCard"** (sic), company Naku Kinoko.
- Prior estate RE (cleanroom archive): decompilation of the
  v1.02 build (688 files, 51,558 lines, the FishChain
  framework) and a per-file intake hash manifest.

## Mechanisms found (mapped to the fleet)

- **Data-driven card battler (FishChain):** CardSystem /
  Deck / Hands over DataMgr / DictTable tables, an HStone
  battle layer, and a Fungus flowchart layer for story
  scenes — cards and battles are table rows, not code.
- **Spine-animated characters:** GirlView / GirlState state
  machines with audio synced to Spine animation events.
- **Content as AssetBundles:** 595 bundles indexed by an
  asset-bundle config; localization ships as bundles too
  (I2 language-source prefabs).

## Fleet additions

Source resolution, reconciled census, and mappings banked in
the per-title record; no fleet code built by this pass.

## Translation

Complete-by-origin for the source of record: the v1.02 build
is the English release (Steam settings declare English only;
all player-facing text routes through the I2 language
source). The CJK in the build is developer-side only (1,443
characters in inspector headers and debug logs across the
decompilation). The compressed language-source bundles were
not decompressed — caveat named in the record.

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
