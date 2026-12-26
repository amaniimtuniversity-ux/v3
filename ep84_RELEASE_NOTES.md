# EP84 — Titan Par Helicopter (NASA Dragonfly)

**Release:** `ep84` · **Repo:** `amaniimtuniversity-ux/v3` · **Date:** 2026-12-26
**Master:** `ep84_titan_par_helicopter.mp4` — **4K UHD (3840×2160)**, 30 fps, H.264 High, AAC 48 kHz
**Runtime:** 610.50 s (10:10) · **Size:** 1,273,131,538 B (1.27 GB) · 15.6 Mbps video · **Loudness:** -17.2 LUFS integrated, -1.6 dBTP (measured)

## What this episode is

NASA's Dragonfly — the first rotorcraft ever sent to another world. Titan, Saturn's
largest moon: methane rain, methane lakes, organic dunes, −179 °C, air 4× denser than
Earth's and gravity at 1/7. Launch window 5–25 July 2028 on Falcon Heavy, arrival
December 2034, 3.3 years flying between 20–30 landing sites from Ahmakiq Undae toward
Selk crater.

## Why this episode is different: 4K

Every previous episode was mastered at 1920×1080. EP84 is the channel's first
**3840×2160** master, built for the "better quality, 4K" brief:

- **12 plates rendered at a true 3840×2160**, from source mosaics that are genuinely
  larger than the output — Cassini 938 nm surface mosaic (5760×2880), Titan North
  radar mosaic (5000×4891), the first global geologic map (6604×3746), Xanadu
  mountains (6344×4920), Huygens descent mosaic (14,997×10,830) — instead of the
  2800×1575 plates used up to EP83, which would have upscaled in 4K.
- Only four plates are upscaled at all (the 2026 Dragonfly hardware photographs and
  the Falcon Heavy launch frame, 1.5–3× with unsharp masking); the rest are
  downsampled from real data.
- **Two-pass 4K encode per shot:** a single-threaded ultrafast pass (crf 18) then a
  veryfast delivery pass (crf 20), ~11–12 Mbps — roughly 3× the bitrate of the 1080p
  masters.
- All typography, scrims and stat cards are drawn on the 4K canvas, so text is native
  2160p, not upscaled.
- Thumbnail delivered at **3840×2160**.

The 2 GB render box still can't run the old five-input overlay graph at 4K (it gets
SIGKILLed), so `motion.py` grew an `EP_HQ=1` path: scrim + caption + branding + stat
card are composited into one overlay PNG (two ffmpeg inputs), the zoompan input is
pre-cropped to 1.15× the output, and the encoder is pinned to a single thread with
`rc-lookahead=0:bframes=0:ref=1`. That recipe is now reusable for every future 4K
episode.

## Contents

| Beat | Title |
|---|---|
| S00 | Ek Chaand, Methane Ki Barish (hook) |
| S01 | Titan Kya Hai |
| X1 | Titan Ki Zameen (data interlude) |
| S02 | Gaadi Kyun Nahi, Helicopter Kyun |
| S03 | Huygens: Pehla Mehmaan |
| X2 | Neeli Jheelein, Barfeele Pathar |
| S04 | Machine: Dragonfly |
| S05 | Bijli: Plutonium Ki Garmi |
| X3 | Hardware, Haath Mein |
| S06 | 2028 Se 2034 Tak Ka Safar |
| S07 | Teen Saal Titan Par |
| S08 | Kahan Utregi |
| S09 | Zindagi Nahi, Uska Rasayan |
| X4 | Aage Kya (closing data interlude) |

## Deliverables

- `ep84_titan_par_helicopter.mp4` — 4K master
- `ep84_short1.mp4` (kyun helicopter) · `ep84_short2.mp4` (machine) · `ep84_short3.mp4` (power) — 1080×1920
- `ep84_thumbnail.jpg` — 3840×2160
- `ep84_fact_check_and_sources.txt` · `ep84_CREDITS_AND_LICENSES.txt` ·
  `ep84_duplicate_check.txt` · `ep84_youtube_upload_kit.txt` ·
  `ep84_shorts_reels_kit.txt` · `ep84_narration_hinglish.txt` ·
  `ur_studio/ep84_spec.json`, `ep84_short_spec.json`, build scripts

## Accuracy notes

- "MMRTG is a nuclear battery, not a reactor" is stated on screen and in the pinned
  comment — decay heat, no fission.
- Battery capacity is given as 134–147 Ah because published sources disagree.
- The Falcon Heavy frame is the 2023 Psyche launch and the caption says so;
  Dragonfly's own launch hasn't happened.
- No artist's concepts anywhere: every visual is Cassini/Huygens data or a 2026
  NASA hardware photograph.

## Pipeline state

`ur_studio/motion.py` (EP_HQ path), `ur_studio/build_ep.py` (`EP_W`/`EP_H`),
`ur_studio/brand.py` (single-threaded 4K frame encoder) — all committed with this
release, plus `ep84_production_notes/NARRATION_HINGLISH_voice00.txt`.

## Publish verification

- Commit `5d83ba7` → follow-up `6066202` on `main` (v3), tag `ep84`
- Release **498285209** — 5 assets uploaded (video/mp4 ×4, image/jpeg)
- Range-GET check on every asset: **HTTP 206** × 5
- Master asset: 1,273,131,538 B · shorts 18,594,361 / 7,928,877 / 7,789,677 B ·
  thumbnail 3,401,652 B

## Chapter starts

| time | chapter |
|---|---|
| 00:11 | Ek Chaand, Methane Ki Barish |
| 00:36 | Titan Kya Hai |
| 01:09 | Titan Ki Zameen |
| 02:15 | Gaadi Kyun Nahi, Helicopter Kyun |
| 02:50 | Huygens: Pehla Mehmaan |
| 03:19 | Neeli Jheelein, Barfeele Pathar |
| 04:25 | Machine: Dragonfly |
| 04:58 | Bijli: Plutonium Ki Garmi |
| 05:32 | Hardware, Haath Mein |
| 06:38 | 2028 Se 2034 Tak Ka Safar |
| 07:08 | Teen Saal Titan Par |
| 07:39 | Kahan Utregi |
| 08:05 | Zindagi Nahi, Uska Rasayan |
| 08:31 | Aage Kya |
| 09:36 | Closing |

## Technical

- Video: H.264 High, 3840×2160, 30.000 fps, yuv420p, ~15.6 Mbps, 2-pass per shot
  (pass 1 ultrafast crf 18 single-thread → pass 2 veryfast crf 20)
- Audio: AAC-LC 114 kbps, 48 kHz stereo, -17.2 LUFS / -1.6 dBTP
- Container: MP4, faststart
- Shorts: 1080×1920, 34.20 s / 33.00 s / 33.20 s
- Thumbnail: 3840×2160 JPEG (92)
