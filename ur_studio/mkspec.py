#!/usr/bin/env python3
"""EP83 spec + music bed — Psyche: Ek Grah Ka Dil."""
import json, os, subprocess
EP = 83
W = '/home/user/.cache/ep83'
IMG = f'{W}/plate'
FADE, GAP, LEAD, OUTRO = 0.45, 5.5, 11.0, 34.0
INTER = 57.0
FS = '/home/user/ur_studio/bin/ffprobe'


def dur(p):
    return float(subprocess.check_output([FS, p]).decode().strip().split(': ')[-1])


def shot(img, cap, stat=None):
    return {'type': 'hero', 'img': f'{IMG}/{img}.jpg', 'caption': cap, 'credit': '', 'note': '',
            'stat': stat, 'dim': None}


MET, LAU, THR = 'meteorite', 'launch', 'thruster'
CER, PRE, MOS = 'ceres', 'launchprep', 'marsmosaic'
THR2, DSC, DSN = 'thrusters2', 'dsoc', 'dsnhybrid'
MAG, GRN, IMGR, LSR = 'magnetometer', 'grns', 'imager', 'laserbeacon'

chapters = [
 ('S00', [
   shot(MET, 'Ek pathar jo loha jaisa dikhta hai.', ['metal meteorite', 'analogue']),
   shot(LAU, 'Ab ek spacecraft uski taraf ja raha hai.', ['Psyche', '2023']),
   shot(CER, 'Belt mein — Mars aur Jupiter ke beech.', ['main belt', '2.5-3.3 AU']),
 ]),
 ('S01', [
   shot(PRE, 'Athara sau bawan: pehli baar dekha.', ['17 Mar 1852', 'de Gasparis']),
   shot(MET, 'Loha aur nickel: Mars par mila sample.', ['iron meteorite', 'Curiosity']),
   shot(CER, 'Ek chakkar, chaar point do ghante.', ['4.2 h', 'rotation']),
 ]),
 ('X1', [
   shot(IMGR, 'Do aankhein.'),
   shot(MAG, 'Ek mast.'),
   shot(DSN, 'Ek dish.'),
 ]),
 ('S02', [
   shot(MET, 'Das hazaar quadrillion: ek thought experiment.', ['2017', 'estimate']),
   shot(GRN, 'Sirf tees se saath percent metal.', ['30-60%', 'by volume']),
   shot(CER, 'Itna metal aaya to keemat zero.', ['supply', 'price']),
 ]),
 ('S03', [
   shot(MET, 'Core: do hazaar nau sau kilometer neeche.', ['2,900 km', '5,400 C']),
   shot(GRN, 'Elements: yahi andar se aate hain.', ['spectrometer', 'gamma + neutron']),
   shot(LAU, 'Jawab 2029 mein.', ['Psyche', 'arrival']),
 ]),
 ('X2', [
   shot(DSC, 'Ek laser.'),
   shot(IMGR, 'Ek camera.'),
   shot(PRE, 'Ek safed kamra.'),
 ]),
 ('S04', [
   shot(THR, 'Chaar Hall thrusters, ek samay ek.', ['SPT-140', 'Hall effect']),
   shot(LAU, 'Terah October, do hazaar teis.', ['13 Oct 2023', 'Falcon Heavy']),
   shot(THR2, 'Do sau pachaas millinewton.', ['250 mN', '≈ 1 AA battery']),
 ]),
 ('S05', [
   shot(MOS, 'Mars, Psyche ki camera se.', ['15 May 2026', 'flyby']),
   shot(IMGR, 'Char hazaar chhe sau nau kilometer se.', ['4,609 km', 'closest']),
   shot(DSN, 'Doppler: raasta sahi hai.', ['DSN', 'confirmed']),
 ]),
 ('X3', [
   shot(THR2, 'Ek nozzle.'),
   shot(MAG, 'Ek magnetometer.'),
   shot(DSN, 'Ek bada antenna.'),
 ]),
 ('S06', [
   shot(MET, 'Asteroid pehli baar: paanch sau pixel.', ['2029', 'first image']),
   shot(GRN, 'Chhabbis mahine, paanch orbits.', ['Aug 2029', 'Nov 2031']),
   shot(THR, 'July ke aakhir: capture.', ['Jul 2029', 'arrival']),
 ]),
 ('S07', [
   shot(IMGR, 'Do imager, alag wavelength.', ['imager', 'pair']),
   shot(MAG, 'Purana field? Dynamo ka nishaan.', ['magnetometer', 'dynamo']),
   shot(GRN, 'Elements ki list, orbit se.', ['GRNS', 'composition']),
 ]),
 ('S08', [
   shot(DSC, 'DSOC: laser, radio ki jagah.', ['first light', 'Nov 2023']),
   shot(DSN, 'Goldstone: hybrid antenna.', ['DSS-23', 'optical + radio']),
   shot(LSR, 'Do sau sarsath megabit, deep space se.', ['Dec 2023', '267 Mbps']),
 ]),
 ('S09', [
   shot(LAU, 'Ek pathar, ek sawaal.', ['2029', 'Psyche']),
   shot(MET, 'Na khadaan, na sona.', ['science', 'not mining']),
   shot(PRE, 'Aur ek dil, jo abhi bhi khula hai.', ['core?', '2029']),
 ]),
 ('X4', [
   shot(DSN, 'Ek dish, aasman ki taraf.'),
   shot(MOS, 'Ek nazara.'),
   shot(CER, 'Aur ek pathar.'),
 ]),
]
ch = [{'id': cid, 'audio': f'{W}/audio/{cid}.mp3', 'shots': s} for cid, s in chapters]
spec = {
 'ep': EP,
 'title': 'Psyche: Ek Grah Ka Dil',
 'tagline': 'Ek pathar, 1852 se, jo shayad kisi duniya ka core hai',
 'cta': 'Agar woh sach mein core hai — aap kya jaanna chahenge? Comments mein likhiye.',
 'outro_sub': 'Sources and image credits: description.',
 'chapter_cards': False, 'motion': True,
 'workdir': W, 'music': f'{W}/music/bed.mp3', 'music_vol': 1.0, 'duck': True,
 'lead': LEAD, 'outro': OUTRO, 'gap': GAP,
 'out': '/tmp/ep83_psyche.mp4',
 'short_prefix': '/home/user/ep83_short',
 'short_chapters': ['S02', 'S04', 'S06'],
 'chapters': ch,
}
json.dump(spec, open('/home/user/ur_studio/ep83_spec.json', 'w'), indent=1)

ss = {k: v for k, v in spec.items() if k != 'chapters'}
ss['chapters'] = [c for c in ch if c['id'] in ('S02', 'S04', 'S06')]
ss['lead'], ss['outro'], ss['gap'] = 2.0, 2.0, 1.2
ss['out'] = '/tmp/ep83_short_master.mp4'
json.dump(ss, open('/home/user/ur_studio/ep83_short_spec.json', 'w'), indent=1)

os.makedirs(f'{W}/audio', exist_ok=True)
for cid in ('X1', 'X2', 'X3', 'X4'):
    p = f'{W}/audio/{cid}.mp3'
    if not os.path.exists(p):
        subprocess.run(['/home/user/ur_studio/bin/ffmpeg', '-v', 'error', '-y', '-f', 'lavfi',
                        '-i', 'anullsrc=r=48000:cl=stereo', '-t', str(int(INTER)),
                        '-c:a', 'libmp3lame', '-b:a', '128k', p], check=True)

t = LEAD
windows = []
for c in ch:
    n = len(c['shots'])
    if c['id'].startswith('X'):
        seg = INTER + GAP + (n - 1) * FADE
        windows.append((t, t + seg))
    else:
        seg = dur(c['audio']) + GAP + (n - 1) * FADE
    t += seg
total = t + OUTRO
print('chapters', len(ch), 'shots', sum(len(c['shots']) for c in ch))
print('interludes', [(round(a, 1), round(b, 1)) for a, b in windows])
print('total %.2f s (%.2f min)' % (total, total / 60))

BASE, LIFT_, Rr = 0.13, 0.215, 1.6
expr = f'{BASE}'
for a, b in windows:
    expr += f'+{LIFT_ - BASE}*(min(max((t-{a:.2f})/{Rr},0),1)-min(max((t-{b:.2f})/{Rr},0),1))'
mf = f'{W}/music'
os.makedirs(mf, exist_ok=True)
A, B, C = f'{mf}/Crypto.mp3', f'{mf}/Fretless.mp3', f'{mf}/Snowdrop.mp3'
if not os.path.exists(A):
    for n in ('Crypto', 'Fretless', 'Snowdrop'):
        subprocess.run(['curl', '-sL', '-o', f'{mf}/{n}.mp3',
                        f'https://incompetech.com/music/royalty-free/mp3-royaltyfree/{n}.mp3'], check=True)
need = total + 6
chain = dur(A) + dur(B) + dur(C) - 10
order = [A, B, C]
while chain < need:
    chain += dur(A) + dur(B) - 10
    order = order + [A, B]
n = len(order)
ins = [x for p in order for x in ('-i', p)]
fg = ''
prev = '0:a'
for i in range(1, n):
    fg += f'[{prev}][{i}:a]acrossfade=d=5:c1=tri:c2=tri[x{i}];'
    prev = f'x{i}'
fg += f"[{prev}]volume=eval=frame:volume='{expr}',afade=t=in:st=0:d=2.5[a2]"
cmd = ['/home/user/ur_studio/bin/ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fg, '-map', '[a2]',
       '-t', f'{need:.2f}', '-ar', '48000', '-ac', '2', '-c:a', 'libmp3lame', '-b:a', '192k', f'{mf}/bed.mp3']
subprocess.run(cmd, check=True)
print('bed %.2f s (%d segments)' % (dur(f'{mf}/bed.mp3'), n))
