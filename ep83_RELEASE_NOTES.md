# EP83 — Psyche: Ek Grah Ka Dil

**Release:** `ep83` · published 2026-11-24 (first episode on `v3`)
**Runtime:** 10:31 (631.30 s) · 1920×1080 · 30 fps · −16.9 LUFS · 37.8 MB
**Master:** `ep83_psyche_ek_grah_ka_dil.mp4`

---

## What this episode says

1852 mein Naples ke Annibale de Gasparis ne ek chhota pathar dekha — catalog
number 16. Uska naam: Psyche. Yeh Mars aur Jupiter ke beech, main belt mein
hai, takreeban 226 km chaura, aur suraj se 378–497 million km door.

Har headline kehti hai woh das hazaar quadrillion dollar ka hai. Woh number
mission ki head scientist Lindy Elkins-Tanton ne khud banaya tha — ek thought
experiment, yeh dikhane ke liye ki isme kitna metal hai. Aaj woh khud kehti
hain ki woh number "har tarah se bematlab" hai: ise laane ki koi technology
nahi, aur itna metal aaya to keemat zero. NASA ka current hisaab: metal sirf
30–60% volume, baaki pathar.

Asli sawaal: dharti ka core 2,900 km neeche hai — loha, nickel, 5,400 °C — aur
hum wahan kabhi drill nahi kar sakte. Psyche shayad kisi planetesimal ka khula
hua core hai, jo kabhi grah na ban paaya.

Usi ko dekhne NASA ka Psyche spacecraft ja raha hai: 13 October 2023 ko Falcon
Heavy par chala, chaar Hall thrusters par — ek samay par ek, 250 millinewton,
ek AA battery ke wazan jitna push, par saalon tak. 15 May 2026 ko Mars ne
usse 4,609 km se guzarte hue 1,000 mph ki raftaar di aur path ko 1° ghumaya.
Jawab: late July 2029 mein gravity capture, phir 26 mahine ki science paanch
alag orbits mein — aur pehli baar woh pathar, takreeban 500 pixel chaura.

**Thesis:** na khadaan, na sona — sirf ek sawaal: grah kaise bante hain.

---

## Assets in this release

| Asset | Size | Note |
|---|---|---|
| `ep83_psyche_ek_grah_ka_dil.mp4` | 37,783,006 B | master, CRF 35, AAC 128k, faststart |
| `ep83_short1.mp4` | 1,766,974 B | the $10,000 quadrillion beat (S02), 35.80 s |
| `ep83_short2.mp4` | 1,536,540 B | Hall thrusters (S04), 38.37 s |
| `ep83_short3.mp4` | 1,642,868 B | 2029 arrival (S06), 33.20 s |
| `ep83_thumbnail.jpg` | 157,167 B | 1280×720 |

Text kits (repo): spec JSON, narration, fact-check and sources, credits and
licences, duplicate check, YouTube upload kit, shorts kit, this file.

---

## How it was built

- **Script:** 10 spoken beats (S00–S09) in Hinglish, voice-00, numbers spelled
  out. Three beats marked SHORT-SAFE became the shorts.
- **Structure:** 14 chapters × 3 shots = 42 shots, four wordless interludes
  (X1–X4, ~57 s each) between the narrated beats, 11 s open, 34 s outro.
- **Images:** 13 NASA-owned stills, cropped to 16:9 at 2800×1575. The newest
  frame in the episode is the Psyche imager's enhanced-colour Mars mosaic from
  the 15 May 2026 flyby (PIA26749), pulled from NASA's planetary photojournal
  because that asset is not yet in the image library API.
- **Music:** Crypto / Fretless / Snowdrop (Kevin MacLeod, CC-BY 4.0),
  crossfaded to 637.3 s, sidechain-ducked, +4.4 dB in the four interludes.
- **Build:** `build_ep.py ep83_spec.json master` (MASTER_CRF 20 intermediate),
  final CRF 35. Shorts: `SHORT_CRF 20` → final CRF 38.

---

## Fixes made during the build

1. **Variable shadowing bug in `mkspec.py`.** The plate constant `IMG`
   (`/home/user/.cache/ep83/plate`) was overwritten by a plate name
   (`IMG = 'imager'`), so every shot after that line resolved to
   `imager/launch.jpg` and the first render died with a FileNotFoundError.
   Renamed the plate variable to `IMGR`. Caught because the build log was
   being watched, not because the render "looked fine" — nothing was rendered
   from the broken spec.
2. **Licensing swap.** The first meteorite plate, PIA12192, is a Smithsonian
   Institution photograph hosted in NASA's library — not NASA-owned. Replaced
   with PIA18387, an iron meteorite photographed on Mars by Curiosity
   (NASA/JPL-Caltech/MSSS), and the caption changed from "dharti par mila
   sample" to "Mars par mila sample". The whole episode is now NASA-owned
   frames only.
3. **Garbled raw composite.** PIA24030 (Hall thruster) ships as a two-panel
   composite (firing thruster + close-up). Cropped to the left panel so the
   blue xenon ring fills the frame.
4. **Soft plate dropped.** A zoomed crop of the Mars mosaic (422×324 source)
   upscaled to mush; the flyby beat now uses the full mosaic, the imager
   hardware and the DSN dish instead.
5. **Duplicate-gate collisions.** "Ek cleanroom." (EP82) and "Ek antenna."
   (EP72) were rewritten before the build.
6. **Script corrections before recording:** 1952 → 1852, "50 millinewton" →
   250 mN, "100,000 km/h" → "ek lakh se zyada km/h", "three hundred years" →
   "177 years", launch date "13 October" spelled correctly in Hinglish.

---

## Verification

- Master: 631.30 s, −16.9 LUFS, true peak −1.7 dBTP, 37,783,006 B.
- 42 shots, 13 plates, no plate twice in a row, none twice in a chapter.
- Caption duplicate gate: 46 strings vs 1,958 archived strings — 0 collisions
  (one intentional boilerplate sign-off).
- Every spoken number traced to a source in
  `ep83_fact_check_and_sources.txt`.
- Assets re-downloaded from the release with HTTP Range requests: all five
  return **206**.

---

## Publish log

- Repo `amaniimtuniversity-ux/v3` (new repo; v2 is frozen at EP82 by request).
- Tag `ep83`. Release assets: 5 uploaded, 5 verified 206.
