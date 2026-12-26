#!/usr/bin/env python3
"""EP86 spec — 'The Rock Mars Kept' (Perseverance / Jezero).
English on-screen text, Hinglish voice-over, 4K."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep86')
AU, PL = W / 'audio', W / 'plate'
AU.mkdir(exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '55.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'selfie_cheyava': 'NASA/JPL-Caltech/MSSS',
    'cheyava_ws': 'NASA/JPL-Caltech/ASU/MSSS',
    'tubes33': 'NASA/JPL-Caltech/MSSS',
    'jezero_climb': 'NASA/JPL-Caltech/ASU/MSSS',
    'delta': 'NASA/JPL-Caltech/ASU/MSSS',
    'vanzyl': 'NASA/JPL-Caltech/ASU/MSSS',
    'office': 'NASA/JPL-Caltech/ASU/MSSS',
    'tubes_install': 'NASA/JPL-Caltech/KSC',
    'tube241': 'NASA/JPL-Caltech',
    'depot': 'NASA/JPL-Caltech/ASU/MSSS',
    'selfie_tubes': 'NASA/JPL-Caltech/MSSS',
    'dustdevil': 'NASA/JPL-Caltech/MSSS',
    'team': 'NASA/JPL-Caltech',
    'landing': 'NASA/Bill Ingalls',
    'watson': 'NASA/JPL-Caltech/MSSS',
}


def hero(img, cap, note, stat=None, kicker=None, flash=False):
    return {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
            'note': note, 'stat': stat, 'dim': None, 'kicker': kicker, 'flash': flash}


TITLES = {
    'S00': 'A Rock, and No Way Home', 'S01': 'The Rock: Cheyava Falls',
    'X1': 'What the Instruments Saw', 'S02': 'Jezero: An Ancient River',
    'S03': 'The Carbon Paper', 'X2': 'Spots Under the Lens',
    'S04': 'Organics Are Not Life', 'S05': '43 Tubes, 30 Sealed',
    'X3': 'Sealed for Earth', 'S06': 'The Mission That Was Cancelled',
    'S07': 'The Rover Keeps Driving', 'X4': 'Still Working',
    'S08': 'The Bigger Picture', 'S09': 'So, What Now?',
}
SUBS = {
    'S00': 'Mars, 2024-2026', 'S01': 'Iron phosphate, iron sulfide, one mystery',
    'X1': 'SHERLOC, PIXL, Mastcam-Z', 'S02': '45 km wide, one river delta',
    'S03': 'Science Advances, June 2026', 'X2': 'Microscopic, millimetre-scale',
    'S04': 'What the rover cannot tell us', 'S05': 'Two worlds, one depot',
    'X3': 'Sterile tubes, Martian rock', 'S06': 'The FY2026 budget',
    'S07': 'A marathon on Mars', 'X4': 'Sol 2018 and counting',
    'S08': 'Samples, stranded', 'S09': 'The question we should ask',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('cheyava_ws', 'THIS ROCK.', 'A mudstone in Jezero crater, drilled on sol 1215.', ['sol 1215', '2024'], 'MARS · 2026', True),
    hero('selfie_cheyava', 'THESE MOLECULES.', 'Complex carbon, detected hundreds of times on its surface.', ['SHERLOC', 'organics'], 'MARS · 2026', True),
    hero('tubes33', 'AND NO WAY HOME.', 'The sample is sealed in a tube. Nothing is funded to fetch it.', ['0', 'return missions'], 'MARS · 2026', True),
    hero('dustdevil', 'PERSEVERANCE.', 'Still driving. Still drilling. Still waiting.', ['since 2021', 'rover'], 'MARS · 2026'),
])

chap('S01', [
    hero('cheyava_ws', 'Cheyava Falls: red rock, pale rings.', 'The "leopard spots" are millimetre-scale reaction fronts.', ['leopard spots', 'mm-scale'], '01 · THE ROCK', True),
    hero('office', 'Inside the rings: vivianite and greigite.', 'Iron phosphate and iron sulfide, side by side.', ['vivianite', 'greigite'], '01 · THE ROCK'),
    hero('selfie_cheyava', 'On Earth, microbes can make that pattern.', 'Electron transfer between sediment and organic matter.', ['Earth analogue', 'microbes'], '01 · THE ROCK'),
    hero('tube241', 'On Mars? Possible — not proven.', 'NASA calls it a potential biosignature, not evidence of life.', ['potential', 'biosignature'], '01 · THE ROCK'),
])

chap('X1', [
    hero('cheyava_ws', 'SHERLOC: a laser on the arm.', 'Deep-UV Raman mapping of minerals and organics.', ['Raman', 'UV laser'], 'DATA · 1'),
    hero('office', 'PIXL: X-rays at micrometre scale.', 'Element-by-element maps of the same rock.', ['XRF', 'elements'], 'DATA · 1'),
    hero('selfie_cheyava', 'Mastcam-Z: the context.', 'Where the rover stood, and what it was looking at.', ['cameras', 'context'], 'DATA · 1'),
])

chap('S02', [
    hero('delta', 'Jezero crater: 45 km across.', 'A lake once filled it; a river fed it.', ['45 km', 'palaeolake'], '02 · JEZERO', True),
    hero('jezero_climb', 'Neretva Vallis carried the water.', 'Clay and sediment piled up in the delta, 3.5 billion years ago.', ['river delta', '3.5 Gyr'], '02 · JEZERO'),
    hero('vanzyl', 'Water in, mud down, chemistry on.', 'That is why Perseverance landed here in 2021.', ['2021', 'landing site'], '02 · JEZERO'),
    hero('office', 'Bright Angel: the outcrop.', 'Light-toned rock along the old river channel.', ['Bright Angel', 'outcrop'], '02 · JEZERO'),
])

chap('S03', [
    hero('cheyava_ws', 'June 2026: a new paper.', 'Science Advances, hundreds of organic detections.', ['2026', 'Science Advances'], '03 · THE CARBON', True),
    hero('office', 'Macromolecular carbon: big carbon networks.', 'The D and G bands near 1350 and 1600 cm-1.', ['D + G', 'bands'], '03 · THE CARBON'),
    hero('selfie_cheyava', 'Two rocks, two different histories.', 'One with clay; one with carbonate and sulfate.', ['2', 'histories'], '03 · THE CARBON'),
    hero('delta', 'The strongest organic signal in Jezero.', 'Not a one-off delivery — organic chemistry recurred.', ['recurring', 'chemistry'], '03 · THE CARBON'),
])

chap('X2', [
    hero('cheyava_ws', 'Millimetre-scale rings.', 'Iron phosphate rims around iron sulfide cores.', ['mm', 'rings'], 'DATA · 2'),
    hero('tube241', 'A core, sealed and logged.', 'Sample 25: "Sapphire Canyon".', ['sample 25', 'sealed'], 'DATA · 2'),
    hero('office', 'Dust cleared, rock untouched.', 'The shallowest organic detection ever made on Mars.', ['shallowest', 'detection'], 'DATA · 2'),
])

chap('S04', [
    hero('tubes33', 'Read this carefully.', 'Organic carbon is not a fossil.', ['not', 'a fossil'], '04 · NOT LIFE', True),
    hero('selfie_tubes', 'Meteorites, volcanoes, hot water.', 'All three can build the same molecules.', ['abiotic', 'routes'], '04 · NOT LIFE'),
    hero('tube241', 'The rover cannot separate the two.', 'Biology and geology look identical to its instruments.', ['in situ', 'limits'], '04 · NOT LIFE'),
    hero('team', 'NASA says it plainly: not evidence of life.', 'A potential biosignature needs Earth labs.', ['needs', 'Earth labs'], '04 · NOT LIFE'),
])

chap('S05', [
    hero('tubes_install', '43 tubes went to Mars.', '38 for samples, 5 witness tubes.', ['43', 'tubes'], '05 · TUBES', True),
    hero('tubes33', '30 are filled.', 'Rock, regolith, and one atmospheric sample.', ['30', 'filled'], '05 · TUBES'),
    hero('depot', '10 lie on the ground at Three Forks.', 'The first sample depot on another world.', ['Three Forks', 'depot'], '05 · TUBES'),
    hero('watson', 'Each tube has a serial number.', 'Logged, photographed, and left for a future mission.', ['serial', 'logged'], '05 · TUBES'),
])

chap('X3', [
    hero('selfie_tubes', 'A selfie with nine tubes.', 'The rover photographed its own depot.', ['nine', 'tubes'], 'DATA · 3'),
    hero('tubes_install', 'Sterile before launch.', 'Tubes sealed in a clean room, then opened only on Mars.', ['cleanroom', 'sterile'], 'DATA · 3'),
    hero('depot', 'Two worlds, one depot.', 'Backup copies in case the rover fails.', ['backup', 'depot'], 'DATA · 3'),
])

chap('S06', [
    hero('landing', 'Mars Sample Return was the plan.', 'NASA and ESA: bring the tubes home.', ['NASA + ESA', 'plan'], '06 · CANCELLED', True),
    hero('team', 'Cost grew to $8-11 billion.', 'The architecture stayed unaffordable.', ['$8-11B', 'cost'], '06 · CANCELLED'),
    hero('selfie_tubes', 'January 2026: the budget ended it.', 'The FY2026 law did not support the programme.', ['FY2026', 'cancelled'], '06 · CANCELLED'),
    hero('tubes33', '$110M kept the technology alive.', 'A new architecture team reports at the end of 2027.', ['2027', 'new plan'], '06 · CANCELLED'),
])

chap('S07', [
    hero('dustdevil', 'The rover did not stop.', 'A dust devil photobombed its 1,500th sol selfie.', ['sol 1500', 'dust devil'], '07 · STILL HERE', True),
    hero('vanzyl', 'A marathon on Mars.', 'More than 42 km driven by June 2026.', ['42.2 km', 'driven'], '07 · STILL HERE'),
    hero('cheyava_ws', 'October 2026: "Singita".', 'The first new sample in more than a year.', ['sol 2018', 'new core'], '07 · STILL HERE'),
    hero('tube241', 'Five empty tubes left.', 'Room for the best rocks still to come.', ['5', 'empty tubes'], '07 · STILL HERE'),
])

chap('X4', [
    hero('jezero_climb', 'The climb out of Jezero.', 'The crater rim, mapped metre by metre.', ['rim', 'mapped'], 'DATA · 4'),
    hero('dustdevil', 'Wind, dust, and a working rover.', 'Four years past its prime mission.', ['4+ yr', 'extended'], 'DATA · 4'),
    hero('delta', 'And the delta behind it.', 'Where the story started.', ['delta', 'Jezero'], 'DATA · 4'),
])

chap('S08', [
    hero('tubes33', 'One side: samples that could answer it.', 'The best suite of Mars rocks ever collected.', ['best', 'samples'], '08 · PICTURE', True),
    hero('selfie_tubes', 'Other side: no funded way home.', 'The tubes wait on the surface.', ['unfunded', 'return'], '08 · PICTURE'),
    hero('delta', 'China may try in 2028.', 'Tianwen-3 targets its own samples, not these.', ['Tianwen-3', '2028'], '08 · PICTURE'),
    hero('cheyava_ws', 'The rock stays.', 'Sealed, logged, and out of reach.', ['Mars', '2026'], '08 · PICTURE'),
])

chap('S09', [
    hero('selfie_cheyava', 'So: what would you spend it on?', 'Earth problems, or a rock 225 million km away?', ['choice', 'question'], '09 · NOW', True),
    hero('landing', 'Mission control, 18 February 2021.', 'They got the rover there. Getting samples back is harder.', ['2021', 'JPL'], '09 · NOW'),
    hero('team', 'Sources and credits: description.', 'Every number in this episode is referenced.', ['sources', 'linked'], '09 · NOW'),
])

SPEC = {
    'ep': 86,
    'title': 'The Rock Mars Kept',
    'tagline': "Perseverance found the chemistry of life — and no way to bring it home",
    'cta': 'Earth problems first, or a rock 225 million km away? Tell us below.',
    'outro_sub': 'Sources, image credits and music attribution are in the description.',
    'chapter_cards': False,
    'motion': True,
    'workdir': str(W),
    'music': '/home/user/.cache/ep86/music/bed.mp3',
    'music_vol': 1.0,
    'duck': True,
    'lead': 11.0,
    'outro': 30.0,
    'gap': 5.0,
    'out': '/home/user/ep86_the_rock_mars_kept.mp4',
    'short_prefix': '/home/user/ep86_short',
    'short_chapters': ['S01', 'S04', 'S06'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep86_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
