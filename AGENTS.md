# make.fun news image entry

## The artwork
The canonical finished render lives in this repo as `entry.png`. It is the
operator-verified deliverable and must never be re-rendered or regenerated.
- sha256: `f8760e42cebe50c0c20a944e64c04315eb00d00763f57ef23556a0047b5023aa`
- size: 275293 bytes
- dimensions: 1024x1024

## The entry
A single-page news briefing artwork dated Monday 7 December 2026. It follows a
"wide-first" lead layout and carries a standfirst, a stats strip, a regional
distribution bar, and a set of ledes/mids/briefs. Every story was reported on
Monday 7 December 2026, with claims attributed to the listed outlet.

## Story counts
- **33 stories total** split into:
  - **3 leads** (`leads`, n=1..3)
  - **10 mids** (`mids`, n=4..13)
  - **20 briefs** (`briefs`, n=14..33)

## Regions (33 across 7 regions)
- Europe: 8
- Asia: 10
- Middle East: 4
- Africa: 2
- Americas: 3
- Oceania: 2
- Global: 4

The per-region colors used in the bar are recorded in `regions_bar`.

## Verification
The deliverable is gated on fixed checksums and counts that must never drift.
- hard-gate sha256: `f8760e42cebe50c0c20a944e64c04315eb00d00763f57ef23556a0047b5023aa` (twice, once per output copy)
- image bytes: 275293
- region sum: 33

## How to verify
`main.py` copies the repo's `entry.png` (resolved relative to the script's own
location, so it works from any working directory and in a read-only repo) into
the output directory as `entry.png`. The output directory comes from
`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`. It validates the PNG header
(8 bytes) and exits nonzero on failure, then prints the copied byte count.

Hard gate:
```
rm -rf /tmp/verify1 /tmp/verify2
mkdir -p /tmp/verify1 /tmp/verify2
MAKEFUN_OUTPUT_DIR=/tmp/verify1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/verify2 python3 main.py
sha256sum /tmp/verify1/entry.png /tmp/verify2/entry.png   # both == f8760e42cebe50c0c20a944e64c04315eb00d00763f57ef23556a0047b5023aa
stat -c %a /tmp/verify1/entry.png /tmp/verify2/entry.png   # both print 644
```
