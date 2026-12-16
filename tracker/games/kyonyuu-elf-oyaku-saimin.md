Bloch: `bloch:re-kyonyuu-elf-oyaku-saimin`
Canonical paths: /mnt/bulk2/dot/re-pass-20261213/staged/022-kyonyuu-elf-oyaku-saimin (Dot STAGED-VERIFIED staged tree; W-D1) — original .7z of record not found in originals census

# Kyonyuu_Elf_Oyaku_saimin

§3: CLEARED (Pax Addendum 9 / Owner walk).
Extraction: complete — record `~/workspace/dot-repass-titles-20261214/022-kyonyuu-elf-oyaku-saimin.md`
(Pax takeover lane batch 5, 2026-12-14; seal `07619ea1…`).

## Source resolution

The row sat on HOLD: the originals holding is a lone
`.7z` (2,851,430,993 B, SHA-256 `32b0aa83…`), hash-pinned
**unopened**. Source of record: Dot's STAGED-VERIFIED
staged tree (staging record: 13 files / 3,455,132,127 B,
names match, spot hashes OK), confirmed by this pass's
dual census.

## What was extracted

- Census AGREE (walk + hashes, GNU find, staging record):
  13 files / 3,455,132,127 B — one executable, an
  uninstaller, a readme, and ten `.pac` archives.
- Format: proprietary `.pac` archive set; per-file hashes
  for all 13 files are in the record's workdir manifest.

## Mechanisms found (mapped to the fleet)

- **Named-entry virtual filesystem:** each `.pac` opens
  with a plaintext entry index (fixed header + 32-byte
  name field; first entries read directly: "sys_mode_menu_base_a01",
  "C03a_00_00_00_10", "BGM04", "SEH_F_03_S22_B", "00_01").
- **Content-class archives:** graphics in four graded
  archives (`Agrd`–`Dgrd`, 2.53 GB combined), voice
  `vic.pac`, SE `se.pac`/`sse.pac`, music `mus.pac`,
  scripts `srp.pac`/`srp_2.pac`.
- **OGG audio behind the index:** `vic.pac` carries
  153,913 `OggS` page signatures, `se.pac` 29,696 — voice
  and SE are OGG streams; graphics and script payloads
  are compressed/encoded (no plaintext signatures).
- **Movie population absent:** the exe references
  `mov.pac`…`mov_10.pac`; none is in this holding.

## Fleet additions

Census and mappings banked in the per-title record.

## Translation

NOT proven: the source archive's filename claims an ENG
build, but the shipped readme is Japanese and the script
payloads are encoded — no English text surface was read.
The claim is recorded as a claim. Follow-on named in the
record: decode the `.pac` payload layer and read the
`srp` corpus (Owner eye gate).

## Tier

(blank — set at the documentation pass)

## Decision

(blank — Owner walk)
