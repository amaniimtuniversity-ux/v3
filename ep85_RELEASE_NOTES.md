# EP85 — Bennu: Zindagi Ka Kaccha Maal

**Release:** `ep85` · **Repo:** `amaniimtuniversity-ux/v3` · **Date:** 2026-12-26
**Master:** `ep85_bennu_zindagi_ka_kaccha_maal.mp4` — **4K UHD (3840×2160)**, 30 fps, H.264 High, AAC 48 kHz
**Runtime:** 614.53 s (10:14) · **Size:** 1,922,104,770 B (1.79 GiB) · 24.9 Mbps video · **Loudness:** -17.3 LUFS integrated, -1.6 dBTP (measured)

## What this episode is

24 September 2023: a capsule from asteroid Bennu lands in the Utah desert with
121.6 g of 4.5-billion-year-old rock — more than twice what the mission required.
Three years of lab work later, two papers (Nature, 2 Dec 2026; Nature Astronomy,
11 Dec 2026) report that the sample contains 14 of the 20 amino acids, all five
nucleobases, sugars including ribose, and now phosphorus chains up to
heptaphosphate — plus the first phosphoester C-O-P bond ever seen in an
extraterrestrial sample.

The episode is explicit about what that does **not** mean: ATP itself was not
found, and there is no sign of life on Bennu. It is prebiotic chemistry, not life.

## Contents

| Beat | Title |
|---|---|
| S00 | Ek Capsule, Utah Ke Registan Mein (hook) |
| S01 | Bennu Kya Hai |
| X1 | Malba, Patthar, Dhool (data interlude) |
| S02 | 2016 Se 2018: Safar |
| S03 | 20 October 2020: Sirf Chhoona |
| X2 | Sample Ka Safar Lab Tak |
| S04 | 121.6 Gram |
| S05 | Sample Mein Kya Hai |
| X3 | Microscope Ke Neeche |
| S06 | Phosphorus: ATP Ka Dil |
| S07 | Zindagi Nahi — Uska Kaccha Maal |
| S08 | Khatra Aur Agla Mission |
| S09 | Abhi Khola Nahi Gaya |
| X4 | Aage Kya |

## Quality (second consecutive 4K episode)

- 12 plates rendered at a true 3840×2160 from native-resolution NASA files:
  MapCam Bennu surface (6418×4267), TAGSAM head (8256×5504), sample canister
  (8736×11648), sample vial (6161×6035), recovery frames (8256×5504 and
  8256×4422), NanoSIMS lab (8050×5367), sample slides and team portraits
  (4608×3456), spacecraft TVAC (4256×2832), Atlas V liftoff (3000×1996).
  Ten of twelve plates are downsampled from larger sources; only the liftoff
  frame is upscaled (1.28×).
- Native 4K typography, scrims and stat cards.
- Same `EP_HQ=1` two-pass path as EP84 (ultrafast crf 18 → veryfast crf 20),
  with the memory fix that frees every layer before the second pass.
- Thumbnail delivered at 3840×2160.

## Chapter starts

| 00:00 | Opening |
| 00:11 | Ek Capsule, Utah Ke Registan Mein |
| 00:32 | Bennu Kya Hai |
| 01:04 | Malba, Patthar, Dhool |
| 02:18 | 2016 Se 2018: Safar |
| 02:46 | 20 October 2020: Sirf Chhoona |
| 03:15 | Sample Ka Safar Lab Tak |
| 04:29 | 121.6 Gram |
| 04:54 | Sample Mein Kya Hai |
| 05:26 | Microscope Ke Neeche |
| 06:40 | Phosphorus: ATP Ka Dil |
| 07:14 | Zindagi Nahi — Uska Kaccha Maal |
| 07:39 | Khatra Aur Agla Mission |
| 08:04 | Abhi Khola Nahi Gaya |
| 08:27 | Aage Kya |
| 09:41 | Closing |

## Technical

- Video: H.264 High, 3840×2160, 30.000 fps, yuv420p, ~15 Mbps, 2-pass per shot
- Audio: AAC-LC, 48 kHz stereo
- Container: MP4, faststart
- Shorts: 1080×1920 — 27.17 s / 31.13 s / 33.67 s
- Thumbnail: 3840×2160 JPEG

## Accuracy notes

- ATP not detected; only its three components. Stated on screen and in voice-over.
- No life evidence — said twice, once in the pinned comment.
- Bennu risk: 1 in 2,700 on 24 September 2182; cumulative ~1 in 1,750 (2178–2290);
  Palermo scale −1.4 (most hazardous known asteroid).
- Apophis rendezvous given only as "2029" because published sources disagree on
  the month.
- No artist's concepts: every visual is real spacecraft data or real NASA
  photography from JSC, GSFC, KSC and the Utah recovery.

## Publish verification

- Commit `e49bb80` on `main` (v3), tag `ep85`
- Release **498384690** — 5 assets uploaded (video/mp4 ×4, image/jpeg)
- Range-GET on every asset: **HTTP 206** × 5
- Master asset: 1,922,104,770 B (under the 2 GiB per-asset limit) ·
  shorts 8,385,995 / 10,102,068 / 9,297,109 B · thumbnail 1,912,805 B
