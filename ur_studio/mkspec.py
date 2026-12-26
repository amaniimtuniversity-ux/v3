#!/usr/bin/env python3
"""EP84 spec — 'Titan Par Helicopter' (Dragonfly). 4K master + vertical shorts."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep84')
AU = W / 'audio'
PL = W / 'plate'

# interlude beds: 60 s of silence so a music-only chapter has a fixed span
for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '60.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)


def hero(img, cap, credit, note, stat=None, kicker=None):
    d = {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': credit,
         'note': note, 'stat': stat, 'dim': None}
    if kicker:
        d['kicker'] = kicker
    return d


CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


TITLES = {
    'S00': 'Ek Chaand, Methane Ki Barish', 'S01': 'Titan Kya Hai', 'X1': 'Titan Ki Zameen',
    'S02': 'Gaadi Kyun Nahi, Helicopter Kyun', 'S03': 'Huygens: Pehla Mehmaan',
    'X2': 'Neeli Jheelein, Barfeele Pathar', 'S04': 'Machine: Dragonfly',
    'S05': 'Bijli: Plutonium Ki Garmi', 'X3': 'Hardware, Haath Mein',
    'S06': '2028 Se 2034 Tak Ka Safar', 'S07': 'Teen Saal Titan Par',
    'S08': 'Kahan Utregi', 'S09': 'Zindagi Nahi, Uska Rasayan', 'X4': 'Aage Kya',
}
SUBS = {
    'S00': 'Saturn ka sabse bada chaand', 'S01': 'Nitrogen, methane, barf',
    'X1': 'Cassini ke radar se bani tasveerein', 'S02': 'Ghani hawa, kam gravity',
    'S03': '14 January 2005', 'X2': 'North pole ka ilaka',
    'S04': '8 rotors, 875 kg', 'S05': 'MMRTG: ~70 watt Titan par',
    'X3': 'Goddard, Johns Hopkins APL', 'S06': 'Falcon Heavy, Earth flyby',
    'S07': '20-30 sites, 115 km', 'S08': 'Ahmakiq Undae se Selk',
    'S09': 'Prebiotic chemistry', 'X4': 'Sources description mein',
}

GSFC = ('NASA/GSFC · Mike Guinto', 'DRAMS mass spectrometer, Goddard, 20 Oct 2026 — yahan sirf hardware.')
APL = 'NASA/Johns Hopkins APL'
CASS_UA = 'NASA/JPL-Caltech/Univ. of Arizona'
CASS_ASI = 'NASA/JPL-Caltech/ASI'
CASS_USGS = 'NASA/JPL-Caltech/ASI/USGS'
CASS_LAKES = 'NASA/JPL-Caltech/USGS'
CASS_MAP = 'NASA/JPL-Caltech/ASU'
CASS_SSI = 'NASA/JPL/Space Science Institute'
ESA_H = 'ESA/NASA/JPL/University of Arizona'

chap('S00', [
    hero('titanmosaic', 'Titan: dhundh ke neeche ki zameen.', CASS_UA,
         'Cassini ka 938 nm infrared mosaic — Titan ki satah, dhundh ke paar.', ['938 nm', 'surface mosaic'], '01 · TITAN'),
    hero('lakes', 'Yahan jheelein methane se bhari hain.', CASS_LAKES,
         'Cassini radar: north polar lakes. Kaala = liquid, bhoora = barf.', ['methane', 'ethane'], '01 · TITAN'),
    hero('gsfc', 'Aur ab wahan ek drone jaa raha hai.', *GSFC[:1], GSFC[1], ['Dragonfly', '2028'], '01 · TITAN'),
])

chap('S01', [
    hero('mosaic2005', 'Titan: Saturn ka sabse bada chaand.', CASS_SSI,
         'Cassini mosaic, Feb 2005 — Mercury se bada, phir bhi dhundh mein chhupa.', ['5,150 km', 'diameter'], '02 · DUNIYA'),
    hero('titannorth', 'Uttar mein jheelein aur samundar.', CASS_USGS,
         'Cassini colorized radar mosaic — liquid methane-ethane.', ['north pole', 'seas'], '02 · DUNIYA'),
    hero('mountains', 'Pahaad barf ke, ret ke teele organic ke.', CASS_ASI,
         'Cassini radar mosaic: Xanadu ke kinare parallel pahaad.', ['radar', 'Xanadu'], '02 · DUNIYA'),
    hero('huygensmap', 'Nadiyon jaise nishan — barf par.', ESA_H,
         'Huygens, 14 Jan 2005: 10 km unchai se liya gaya nazara.', ['10 km', '2005'], '02 · DUNIYA'),
])

chap('X1', [
    hero('geolmap', 'Titan ka pehla poora geological naksha.', CASS_MAP,
         'Cassini radar + infrared data se bana global geologic map.', ['Mollweide', 'map'], 'DATA · 1'),
    hero('mountains', 'Har rang ek alag tarah ki satah.', CASS_ASI,
         'Radar pahaadon ko ujagar karta hai, chahe dhundh ho.', ['SAR', 'terrain'], 'DATA · 1'),
    hero('lakes', 'Aur jahan methane bahta hai.', CASS_LAKES,
         'Ontario Lacus jaise chhote lake bhi radar se dikhte hain.', ['lakes', 'radar'], 'DATA · 1'),
])

chap('S02', [
    hero('geolmap', 'Itni badi zameen — ek jagah se nahi dekhi ja sakti.', CASS_MAP,
         'Mission ka plan: 20-30 alag sites, ek hi lander se.', ['20-30', 'sites'], '03 · KYUN'),
    hero('tap', 'Hawa ghani hai — rotor ko pakad milti hai.', APL,
         'Dragonfly structure suspended tap test, 12 May 2026.', ['4x', 'air density'], '03 · KYUN'),
    hero('navcam', 'Gravity saatva hissa — udna sasta hai.', APL,
         'NavCam installation — landing ke waqt zameen dekhega.', ['~40x', 'less hover power'], '03 · KYUN'),
])

chap('S03', [
    hero('huygensmap', '14 January 2005: pehli landing.', ESA_H,
         'ESA ka Huygens probe — outer solar system ki pehli soft landing.', ['2h 27m', 'descent'], '04 · HUYGENS'),
    hero('mosaic2005', 'Do ghante sattais minute, parachute par.', CASS_SSI,
         'Huygens ka data Cassini ke through dharti tak pahuncha.', ['2005', 'Titan'], '04 · HUYGENS'),
    hero('titannorth', 'Barf ke gol pathar, aur orange dhundh.', CASS_USGS,
         'Probe ne 72 minute tak kaam kiya, phir battery thandi ho gayi.', ['72 min', 'surface ops'], '04 · HUYGENS'),
])

chap('X2', [
    hero('lakes', 'Methane ki jheel — Ontario Lacus.', CASS_LAKES,
         'Dakshin Titan mein ek chhoti jheel, radar se napi gayi.', ['Ontario Lacus', '~235 km'], 'DATA · 2'),
    hero('titannorth', 'Aur uttar mein bade samundar.', CASS_USGS,
         'Kraken aur Ligeia Mare — dharti ke Great Lakes se bade.', ['Kraken', 'Ligeia'], 'DATA · 2'),
    hero('huygensmap', 'Barf, paani nahi.', ESA_H,
         'Titan par paani itna thanda hai ki woh pathar jaisa barf hai.', ['-179 °C', 'water ice'], 'DATA · 2'),
])

chap('S04', [
    hero('gsfc', 'Aath rotors, chaar coaxial jode.', *GSFC[:1], GSFC[1], ['8', 'rotors'], '05 · MACHINE'),
    hero('tap', 'Har rotor 1.35 meter ka.', APL,
         'Coaxial jode mein do rotor ulte ghoomte hain — torque balance.', ['1.35 m', 'per rotor'], '05 · MACHINE'),
    hero('hga', 'Wazan: takreeban 875 kilo.', APL,
         'High-gain antenna chamber test — dharti se baat karne ke liye.', ['875 kg', '3.85 m'], '05 · MACHINE'),
    hero('navcam', 'Upar: 4 km. Speed: 10 m/s.', APL,
         'Ek flight: ~30 minute, ~8 km. Phir zameen par utar kar sample.', ['10 m/s', '4 km'], '05 · MACHINE'),
])

chap('S05', [
    hero('gsfc', 'Bijli kahaan se? Dhoop bahut kam hai.', *GSFC[:1], GSFC[1], ['~1%', 'sunlight'], '06 · POWER'),
    hero('hga', 'MMRTG: plutonium-238 ka decay.', APL,
         '110 watt launch par, ~70 watt Titan par; ~2,000 watt garmi bhi.', ['110 W', '70 W'], '06 · POWER'),
    hero('tap', 'Aur woh garmi electronics ko zinda rakhti hai.', APL,
         'Battery ~134-147 Ah — har flight ke beech charge hoti hai.', ['134 Ah', 'Li-ion'], '06 · POWER'),
])

chap('X3', [
    hero('gsfc', 'Goddard: spectrometer ka transducer.', *GSFC[:1], GSFC[1], ['DRAMS', 'GSFC'], 'DATA · 3'),
    hero('tap', 'APL: structure ka tap test.', APL,
         'Launch ki thartharahat jhelne ke liye suspended test.', ['structure', '2026'], 'DATA · 3'),
    hero('hga', 'Antenna chamber test.', APL,
         'X-band radio, Deep Space Network se seedha link.', ['X-band', 'DSN'], 'DATA · 3'),
])

chap('S06', [
    hero('fheavy', 'Launch: 5-25 July 2028, Falcon Heavy.', 'NASA/Aubrey Gemignani',
         'Yeh tasveer Falcon Heavy ki hai (Psyche, 2023) — Dragonfly usi rocket se jayega.', ['July 2028', 'LC-39A'], '07 · SAFAR'),
    hero('mosaic2005', 'Raaste mein Earth ka gravity assist.', CASS_SSI,
         'Dharti ke paas se guzar kar speed lena — ~6.5 saal ka cruise.', ['6.5 yr', 'cruise'], '07 · SAFAR'),
    hero('titanmosaic', 'December 2034: Titan ka atmosphere.', CASS_UA,
         'Direct entry — koi orbit nahi. Aeroshell, drogue, main parachute.', ['2034', 'EDL'], '07 · SAFAR'),
    hero('huygensmap', '900 meter par lander alag, phir rotors.', ESA_H,
         'Autonomous landing: NavCam dekhega, computer khud site chunega.', ['~900 m', 'sep'], '07 · SAFAR'),
])

chap('S07', [
    hero('titannorth', 'Teen point teen saal surface par.', CASS_USGS,
         'Ek Tsol = 16 Earth din. Ek flight har 1-2 Tsol.', ['3.3 yr', '16-day Tsol'], '08 · MISSION'),
    hero('lakes', '20-30 sites, takreeban 115 km.', CASS_LAKES,
         'Har landing ke baad sample, tasveer, aur agla raasta.', ['115 km', 'total'], '08 · MISSION'),
    hero('geolmap', 'Aur beech mein: charge, data, plan.', CASS_MAP,
         'DSN ke through X-band data — Titan se dharti tak ~1.5 ghanta.', ['DSN', 'X-band'], '08 · MISSION'),
])

chap('S08', [
    hero('titanmosaic', 'Pehli landing: Ahmakiq Undae.', CASS_UA,
         'Shangri-La ke dunes — organic dhool, hawa se jami.', ['Ahmakiq Undae', 'dunes'], '09 · SITE'),
    hero('mountains', 'Phir Selk crater ki taraf.', CASS_ASI,
         'Selk: impact crater, jahan paani aur organic mile honge.', ['Selk', 'crater'], '09 · SITE'),
    hero('lakes', 'Yeh raasta gaadi se nahi ho paata.', CASS_LAKES,
         'Isliye helicopter: ud kar naya sample, wapas ud kar agla.', ['rotorcraft', 'mobility'], '09 · SITE'),
])

chap('S09', [
    hero('gsfc', 'Zindagi nahi — zindagi ka kaccha maal.', *GSFC[:1], GSFC[1], ['prebiotic', 'chemistry'], '10 · MATLAB'),
    hero('titanmosaic', 'Titan: dharti ka purana, thanda version.', CASS_UA,
         'Same tarah ke organic molecules, magar -179 °C par.', ['-179 °C', 'organics'], '10 · MATLAB'),
    hero('mosaic2005', '2034 mein wahan pehla helicopter udega.', CASS_SSI,
         'Sources aur image credits description mein.', ['Dragonfly', '2034'], '10 · MATLAB'),
])

chap('X4', [
    hero('titanmosaic', 'Dhundh ke neeche kya hai?', CASS_UA,
         'Cassini ne 13 saal mein Titan ka naksha banaya.', ['Cassini', '2004-2017'], 'DATA · 4'),
    hero('lakes', 'Methane ki jheelon ka chakkar.', CASS_LAKES,
         'Barish, nadi, jheel, wapas barish — Titan ka jal chakra.', ['methane', 'cycle'], 'DATA · 4'),
    hero('fheavy', 'Aur ab agla kadam.', 'NASA/Aubrey Gemignani',
         'Falcon Heavy (Psyche launch, 2023) — 2028 mein Dragonfly.', ['2028', 'launch'], 'DATA · 4'),
])

SPEC = {
    'ep': 84,
    'title': 'Titan Par Helicopter',
    'tagline': 'Saturn ke chaand par methane ki barish, aur ek drone jo udega',
    'cta': 'Dragonfly ke baare mein aap kya jaanna chahenge? Comments mein likhiye.',
    'outro_sub': 'Sources, image credits aur music attribution description mein.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep83/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 34.0,
    'gap': 5.0,
    'out': '/home/user/ep84_titan_par_helicopter.mp4',
    'short_prefix': '/home/user/ep84_short',
    'short_chapters': ['S02', 'S04', 'S05'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep84_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
