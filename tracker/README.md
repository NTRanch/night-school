# Consolidated corpus tracker — night-school home

The tracker of record for the estate's game RE corpus, built
2026-12-15 by Phase 3 of the RE consolidation programme
(coordinator record: `~/workspace/re-consolidation-20261215/`,
Lane P3 record in `phase3-tracker/RECORD.md` there; programme
plan in `PLAN.md` there). The primo `/opt/netorare/tracker/`
was an INPUT to this consolidation (before-state TRACKER.md,
639 rows, sha256
`a75b84f4fa010d9da1e226109ff625711c3c005404527fee01583162f8c0df5a`),
not the edit target, and is no longer the tracker home.

A game is complete only when (a) its three-target (Linux
native / Android / Windows) clean-room build capability is
PROVEN with fleet-general tooling and the proof is banked,
(b) the E-21 preflight over every path it occupies is CLEAN,
and (c) it is then removed in its entirety. Nothing in this
tracker claims (a) for any title yet: Build proof reads
`not proven` everywhere, as a plain fact of record.

## Files

- `TRACKER.md` — the consolidated index, one row per game.
- `games/<slug>.md` — the per-game page (extraction detail,
  fleet additions, canonical source, tier, decision).

## Row schema

| Column | Meaning |
|---|---|
| Title | the holding name of record (originals directory or archive name; for titles with no originals holding, the name in the determination/register of record) |
| Slug | the row's key, per the slug rule below |
| §3 | determination of record (CLEARED / EXCLUDED / UNDETERMINED / —). The Owner's alone; carried exactly, never made by a lane |
| Extraction | not started / in flight / complete (record named in the game page) |
| Capability present | fleet-general capability this title's RE has produced or consumed, from DISTANCE.tsv / the worklist capability column |
| Gap to proof | what still stands between this title and a banked three-target build proof, from DISTANCE.tsv |
| Build proof | `not proven` for every title (see above) |
| E-21 | blank, except titles on the E-21 candidate list (named `candidate`, with the class) or the protect list (named `protect`, with the class) |
| Bloch | the title's bloch registration id: `bloch:re-<slug>` (Phase 2 registration convention) |
| Decision | the Owner's build-or-delete ruling. Blank for every row — no determination of record exists for any title; blank means "not yet", never a default |
| Canonical paths | holding path(s) of record plus the canonical extracted tree / canonical source where one is named. A merged row names BOTH holdings where two holdings map to one slug — holdings are never deleted by a tracker merge |

Tier (A–F) is set at the documentation pass and lives on the
per-game pages, not as an index column; it is blank for every
title — no tier determination of record exists.

## Slug rule

Slug = the originals directory name (or title of record),
lowercased, non-alphanumerics folded to `-`, runs collapsed,
leading/trailing `-` stripped. **camelCase clause:** a
camelCase hump is NOT split — the hump's letters stay joined
(`HypnoGenV0.1.2` → `hypnogenv0-1-2`, never `hypno-gen-v0-1-2`).
This clause is what makes the HypnoGen row ↔ page link resolve
(worklist W-E1: the page file was renamed to the rule-derived
slug; the rule now states the hump behaviour explicitly so the
derivation is unambiguous). One named exception: Zenless Zone
Zero's slug is its register title key `zenless-zone-zero`,
because its holding is an install directory outside originals
whose literal name does not key the register.

## Provenance rule

Rows change only from sealed records — never from memory, never
from a lane's summary. Every change to this index cites, in the
execution record that makes it, the sealed record (path + seal)
or census of record it derives from. §3, Tier and Decision are
the Owner's: a lane carries a determination of record exactly
as it stands, flags a conflict between records in the open
rather than resolving it silently, and leaves the field blank
where no determination exists.
