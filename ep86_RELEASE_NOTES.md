# EP86 — The Rock Mars Kept

**Release:** `ep86` · **Repo:** `amaniimtuniversity-ux/v3` · **Date:** 2026-12-26
**Master:** `ep86_the_rock_mars_kept.mp4` — **4K UHD (3840×2160)**, 30 fps, H.264 High, AAC 48 kHz
**Runtime:** 526.43 s (8:46) · **Size:** 1,933,740,136 B (1.80 GiB) · **Loudness:** -16.2 LUFS, -1.6 dBTP

## First episode in the new format

The channel's standard changed with this episode, on the user's direction:

- **English on screen, Hinglish in the voice.** Every title, caption, stat card,
  chapter name, thumbnail line and kit document in this release is English. Only
  the voice-over is Hinglish.
- **Shorter, faster cut for retention.** 51 shots in 8:46 (average ~8 s per
  shot) instead of 45 shots in 10:14. The hook is four shots in the first
  30 seconds.
- **Punchier script.** Short sentences, direct questions, one stake ("no way
  home") repeated in different words. The word count per beat dropped by about
  40% versus EP85 while the fact density stayed the same.
- **New effect:** a 0.18 s dark flash-in on the first shot of every chapter and
  on the hook shots, so hard cuts register without a transition build
  (`flash: true` in the spec, implemented in `motion.py`).
- **Original score.** The old library bed is gone from the workspace, so this
  episode uses a bed generated inside the pipeline (layered sine drones in A
  minor, brown-noise texture, slow tremolo, echo, compression). No library
  track, no Content ID risk.

## What the episode is

Jezero crater, sol 1215: Perseverance cores a mudstone called **Cheyava Falls**
and seals it as sample 25, "Sapphire Canyon". The rock has millimetre-scale
"leopard spot" rims of vivianite and greigite — a texture that on Earth is
often shaped by microbes. In June 2026 a paper reports **hundreds of detections
of macromolecular carbon** across the Bright Angel mudstones. And in January
2026 the FY2026 budget **ended Mars Sample Return**, so the sealed tubes have no
funded ride home.

The episode states plainly, in voice and on screen, that NASA calls this a
*potential* biosignature and that organic carbon can form without biology.

## Contents

| Beat | Title |
|---|---|
| S00 | A Rock, and No Way Home |
| S01 | The Rock: Cheyava Falls |
| X1 | What the Instruments Saw |
| S02 | Jezero: An Ancient River |
| S03 | The Carbon Paper |
| X2 | Spots Under the Lens |
| S04 | Organics Are Not Life |
| S05 | 43 Tubes, 30 Sealed |
| X3 | Sealed for Earth |
| S06 | The Mission That Was Cancelled |
| S07 | The Rover Keeps Driving |
| X4 | Still Working |
| S08 | The Bigger Picture |
| S09 | So, What Now? |

## Chapter starts

00:00 Opening · 00:11 A Rock, and No Way Home · 00:30 The Rock: Cheyava Falls ·
00:59 What the Instruments Saw · 02:00 Jezero: An Ancient River ·
02:24 The Carbon Paper · 02:53 Spots Under the Lens · 03:54 Organics Are Not Life ·
04:18 43 Tubes, 30 Sealed · 04:40 Sealed for Earth ·
05:41 The Mission That Was Cancelled · 06:12 The Rover Keeps Driving ·
06:35 Still Working · 07:36 The Bigger Picture · 07:57 So, What Now? ·
08:16 Closing

## Technical

- Video: H.264 High, 3840×2160, 30 fps, yuv420p, ~29 Mbps (two-pass per shot)
- Audio: AAC-LC 114 kbps, 48 kHz stereo, -16.2 LUFS / -1.6 dBTP
- Shorts: 1080×1920 — 28.58 s / 23.13 s / 30.47 s
- Thumbnail: 3840×2160 — "MARS KEPT IT / AND CAN'T BRING IT HOME"
- 15 plates, all native 4K or downsampled from 4784–27,174 px NASA sources
  (only the WATSON tube composite is upscaled, 1.30×)

## Accuracy notes

- Potential biosignature ≠ life. Said in voice-over and printed on screen.
- Sample counts match the December 2026 public table: 30 of 38 filled, five
  empty, ten at Three Forks.
- Mars Sample Return is described as cancelled (FY2026, Public Law 119-74),
  with the 2027 architecture study as the only forward path.
- No artist's concepts; all imagery is Mastcam-Z/Navcam data or NASA
  photography.

## Known limitation (for EP87)

Several plates are wide Martian terrain, so a third of the shots read as
"brown ground" even though every photo is different. EP87 should use tighter
spec-level crops per shot (zoom into hardware, drill holes, textures) and prefer
sources with mixed subjects.

## Publish verification (checked after upload)

| Asset | HTTP | Bytes |
|---|---|---|
| ep86_the_rock_mars_kept.mp4 | 206 | 1,933,740,136 |
| ep86_short1.mp4 | 206 | 16,786,365 |
| ep86_short2.mp4 | 206 | 9,982,573 |
| ep86_short3.mp4 | 206 | 11,200,735 |
| ep86_thumbnail.jpg | 206 | 2,171,734 |
| ep86_RELEASE_NOTES.md | 206 | 4,229 |

Range request `-r 0-1023` returned 206 on all six assets, and the release
reports 6 assets on tag `ep86`. Commit `f4126fc` on `main`.

