#!/usr/bin/env python3
"""EP85 spec — 'Bennu: Zindagi Ka Kaccha Maal'. 4K master + vertical shorts."""
import json, subprocess
from pathlib import Path

W = Path('/home/user/.cache/ep85')
AU = W / 'audio'
PL = W / 'plate'
AU.mkdir(exist_ok=True)

for i in (1, 2, 3, 4):
    f = AU / f'X{i}.mp3'
    if not f.exists():
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', '68.0', '-c:a', 'libmp3lame', '-b:a', '96k', str(f)], check=True)

CR = {
    'bennusurf': 'NASA/Goddard/Univ. of Arizona',
    'tagflip': 'NASA/Johnson Space Center',
    'canister': 'NASA/JSC · Blumenfeld & Aebersold',
    'vial': 'NASA/Goddard',
    'gravel': 'NASA/Goddard · Molly Wasser',
    'arrives': 'NASA/Goddard · Molly Wasser',
    'team': 'NASA/Goddard · Molly Wasser',
    'capsule1': 'NASA/Keegan Barber',
    'capsule2': 'NASA/Keegan Barber',
    'liftoff': 'NASA/Sandy Joseph & Tim Terry',
    'tvac': 'NASA/Marina Behabetz',
    'lab2025': 'NASA/JSC · James Blair',
}


def hero(img, cap, note, stat=None, kicker=None, dim=None):
    d = {'type': 'hero', 'img': str(PL / f'{img}.jpg'), 'caption': cap, 'credit': CR[img],
         'note': note, 'stat': stat, 'dim': dim}
    if kicker:
        d['kicker'] = kicker
    return d


TITLES = {
    'S00': 'Ek Capsule, Utah Ke Registan Mein', 'S01': 'Bennu Kya Hai',
    'X1': 'Malba, Patthar, Dhool', 'S02': '2016 Se 2018: Safar',
    'S03': '20 October 2020: Sirf Chhoona', 'X2': 'Sample Ka Safar Lab Tak',
    'S04': '121.6 Gram', 'S05': 'Sample Mein Kya Hai', 'X3': 'Microscope Ke Neeche',
    'S06': 'Phosphorus: ATP Ka Dil', 'S07': 'Zindagi Nahi — Uska Kaccha Maal',
    'S08': 'Khatra Aur Agla Mission', 'S09': 'Abhi Khola Nahi Gaya', 'X4': 'Aage Kya',
}
SUBS = {
    'S00': '24 September 2023', 'S01': '500 m, 4.5 arab saal purana',
    'X1': 'Carbonaceous rubble pile', 'S02': 'Atlas V se Bennu tak',
    'S03': 'TAGSAM ka 5-second touch', 'X2': 'Utah se Houston se Goddard',
    'S04': 'Requirement se do guna', 'S05': 'Amino acids, nucleobases, sugar',
    'X3': 'NanoSIMS aur ion microprobe', 'S06': 'Nature, 2 December 2026',
    'S07': 'Prebiotic chemistry', 'S08': '2182 aur Apophis 2029',
    'S09': 'Sample JSC mein surakshit', 'X4': 'Sources description mein',
}

CH = []


def chap(cid, shots):
    CH.append({'id': cid, 'num': len(CH) + 1, 'audio': str(AU / f'{cid}.mp3'),
               'title': TITLES[cid], 'sub': SUBS[cid], 'shots': shots})


chap('S00', [
    hero('capsule1', 'Utah: capsule cleanroom mein.', 'Curation team, 24 Sept 2023 — capsule abhi garam tha.', ['24 Sep 2023', 'UTTR'], '01 · WAPSI'),
    hero('bennusurf', 'Andar se aaya maal: patthar aur dhool.', 'Bennu ki satah, MapCam se — 500 m ka asteroid.', ['500 m', 'Bennu'], '01 · WAPSI'),
    hero('canister', 'Aur canister khola — to andar yeh tha.', 'TAGSAM head, canister ke andar; upar fine dust ki coating.', ['121.6 g', 'sample'], '01 · WAPSI'),
])

chap('S01', [
    hero('bennusurf', 'Bennu: thos pathar nahi, malbe ka dher.', 'Rubble pile — ek bade asteroid ke tootne ke baad juda.', ['rubble pile', 'C-type'], '02 · ASTEROID'),
    hero('gravel', 'Har daana 4.5 arab saal purana.', 'Sample slide par — suraj ke banne ke waqt ka material.', ['4.5 Gyr', 'pristine'], '02 · ASTEROID'),
    hero('vial', 'Yeh maal dharti ke liye khatra bhi hai.', 'Sabse zyada risk wala known asteroid (Palermo −1.4).', ['1 in 2,700', '24 Sep 2182'], '02 · ASTEROID'),
    hero('capsule2', 'Isliye ise itni mehnat se laaya gaya.', 'Science canister recovery team ko saunpa ja raha hai.', ['OSIRIS-REx', 'NASA'], '02 · ASTEROID'),
])

chap('X1', [
    hero('bennusurf', 'Satah par: boulders, craters, aur dhool.', 'MapCam wide view + close-ups, northern hemisphere.', ['MapCam', '2019'], 'DATA · 1'),
    hero('canister', 'Sample ke saath canister ka dhakkan.', 'Fine dust ne poore andar ko dhak diya tha.', ['dust', 'TAGSAM'], 'DATA · 1'),
    hero('team', 'Goddard: analysis team.', 'Sample 40 se zyada labs mein baanta gaya.', ['40+', 'labs'], 'DATA · 1'),
])

chap('S02', [
    hero('liftoff', '8 September 2016: Atlas V, Cape Canaveral.', 'Atlas V 411, SLC-41 se OSIRIS-REx rukha.', ['2016', 'Atlas V 411'], '03 · SAFAR'),
    hero('tvac', 'Lockheed Martin: thermal vacuum test.', 'Launch se pehle spacecraft ko space jaisa thanda-garam kiya gaya.', ['TVAC', 'testing'], '03 · SAFAR'),
    hero('bennusurf', 'December 2018: Bennu ke paas pahunch.', 'Do jhatke: bade patthar, aur asteroid se nikalta malba.', ['2018', 'arrival'], '03 · SAFAR'),
])

chap('S03', [
    hero('tagflip', '20 October 2020: sirf paanch second.', 'TAGSAM head flip — andar kaala, bhurbhura malba.', ['5 s', 'touch'], '04 · TAG'),
    hero('canister', 'Nitrogen ka jhatka, aur malba andar.', 'Gas ne dhool ko utha kar chamber mein bhar diya.', ['N2 burst', 'TAGSAM'], '04 · TAG'),
    hero('gravel', 'Phir flap atka — sample leak hone laga.', 'Ek patthar ne flap khula rakha; aath din baad seal hua.', ['8 days', 'stow'], '04 · TAG'),
])

chap('X2', [
    hero('vial', 'Utah se Houston, phir Goddard.', 'Sample ke tukde duniya ke labs mein baante gaye.', ['JSC', 'GSFC'], 'DATA · 2'),
    hero('arrives', 'Nitrogen cabinet mein, hamesha.', 'Sample hawa aur paani se bachakar rakha jaata hai.', ['N2 cabinet', 'curation'], 'DATA · 2'),
    hero('gravel', 'Microscope slide par ek daana.', 'Itna chhota, itna purana.', ['slide', 'grain'], 'DATA · 2'),
])

chap('S04', [
    hero('capsule2', '24 September 2023: capsule wapas.', 'Chaar ghante mein atmosphere, parachute, Utah ka registan.', ['2023', 're-entry'], '05 · 121.6 g'),
    hero('capsule1', 'Do din baad: capsule khula.', 'Andar se zyada nikal aaya — 121.6 gram.', ['121.6 g', '2x target'], '05 · 121.6 g'),
    hero('arrives', 'Saat saal, chaar arab kilometer.', 'Mission chhoti thi, safar bada.', ['4 bn km', '7 yr'], '05 · 121.6 g'),
])

chap('S05', [
    hero('gravel', 'Carbon: paanch percent ke aas-paas.', 'Organic-rich — carbonaceous asteroid ka pehchaan.', ['~5%', 'carbon'], '06 · SAMPLE'),
    hero('vial', 'Clay minerals: matlab wahan paani tha.', 'Parent body mein liquid paani, phir sookh gaya.', ['clays', 'water'], '06 · SAMPLE'),
    hero('lab2025', 'Bees mein se chaudah amino acids.', 'Aur DNA-RNA ke paanchon nucleobases.', ['14/20', '5/5'], '06 · SAMPLE'),
    hero('team', 'Ribose, glucose, ammonia, urea.', 'Zindagi ke building blocks, magar zindagi nahi.', ['sugars', 'urea'], '06 · SAMPLE'),
])

chap('X3', [
    hero('canister', 'Sample ke andar ka namak.', 'Sodium-magnesium phosphate crust — sookhe paani ka nishan.', ['evaporite', 'salts'], 'DATA · 3'),
    hero('tagflip', 'Malba jo ab lab mein hai.', 'Har daana alag kahani; mottled grains sabse ameer.', ['mottled', 'grains'], 'DATA · 3'),
    hero('bennusurf', 'Aur jahan se yeh aaya.', 'Wahi satah, 320 million km door.', ['320 M km', 'Bennu'], 'DATA · 3'),
])

chap('S06', [
    hero('lab2025', 'December 2026: do papers.', 'Nature (2 Dec) aur Nature Astronomy (11 Dec 2026).', ['Nature', '2026'], '07 · PHOSPHORUS'),
    hero('gravel', 'Diphosphate, triphosphate, saat tak.', 'Phosphate chains — ATP ka dil triphosphate hai.', ['triphosphate', '7 links'], '07 · PHOSPHORUS'),
    hero('vial', 'Pehli baar: phosphoester bonds.', 'C-O-P bond — DNA aur RNA ki reedh.', ['C-O-P', 'first'], '07 · PHOSPHORUS'),
    hero('arrives', 'Sabut: namkeen paani sookh gaya.', 'Carbonate 20-40 °C, chains 100 °C se neeche.', ['<100 °C', 'brine'], '07 · PHOSPHORUS'),
])

chap('S07', [
    hero('tagflip', 'ATP ke teen tukde ab poore.', 'Adenine, ribose, triphosphate — teeno sample mein.', ['A + R + P3', 'ATP parts'], '08 · MATLAB'),
    hero('canister', 'Lekin ATP khud nahi mila.', 'Aur zindagi ka koi nishan nahi.', ['no ATP', 'no life'], '08 · MATLAB'),
    hero('gravel', 'Sirf itna: chemistry bina zindagi bhi chalti hai.', 'Prebiotic chemistry — zindagi se pehle ka rasayan.', ['prebiotic', 'chemistry'], '08 · MATLAB'),
])

chap('S08', [
    hero('bennusurf', 'Wohi asteroid, ek khatra bhi.', 'Bennu: sabse zyada risk wala known asteroid.', ['Palermo −1.4', 'risk'], '09 · AAGE'),
    hero('capsule2', '24 September 2182.', 'Takkar ki sambhavna: ek in do hazaar saat sau.', ['1 in 2,700', '2182'], '09 · AAGE'),
    hero('tvac', 'Spacecraft khaali nahi baitha.', 'Ab OSIRIS-APEX: 2029 mein Apophis ke paas.', ['OSIRIS-APEX', 'Apophis 2029'], '09 · AAGE'),
])

chap('S09', [
    hero('vial', '121.6 gram — bada hissa abhi band.', 'Future instruments ke liye surakshit, JSC mein.', ['121.6 g', 'archive'], '10 · OUTRO'),
    hero('team', 'Yeh sample abhi shuruat hai.', 'Nayi generation ke scientists isi par kaam karenge.', ['next gen', 'science'], '10 · OUTRO'),
    hero('liftoff', 'Ek rocket, aur ek sawaal.', 'Zindagi ki chemistry kahaan se aayi?', ['2016', 'OSIRIS-REx'], '10 · OUTRO'),
])

chap('X4', [
    hero('bennusurf', 'Bennu: 500 meter, 4.5 arab saal.', 'Ek chhota asteroid, ek badi kahani.', ['Bennu', '101955'], 'DATA · 4'),
    hero('capsule1', 'Utah, 2023.', 'Capsule ne sample dharti par utara.', ['2023', 'Utah'], 'DATA · 4'),
    hero('canister', 'Aur ab woh lab mein hai.', 'Sources aur credits description mein.', ['121.6 g', 'JSC'], 'DATA · 4'),
])

SPEC = {
    'ep': 85,
    'title': 'Bennu: Zindagi Ka Kaccha Maal',
    'tagline': 'Ek asteroid ka 121 gram malba, aur zindagi ki chemistry',
    'cta': 'Bennu ka khatra, ya uske andar ki chemistry — aap kya jaanna chahenge?',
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
    'out': '/home/user/ep85_bennu_zindagi_ka_kaccha_maal.mp4',
    'short_prefix': '/home/user/ep85_short',
    'short_chapters': ['S02', 'S05', 'S06'],
    'chapters': CH,
}

Path('/home/user/ur_studio/ep85_spec.json').write_text(json.dumps(SPEC, indent=1, ensure_ascii=False))
print('chapters', len(CH), 'shots', sum(len(c['shots']) for c in CH))
