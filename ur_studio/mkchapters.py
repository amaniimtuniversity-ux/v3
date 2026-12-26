#!/usr/bin/env python3
"""Chapter start times for EP84 from the rendered segment durations."""
import json, subprocess
from pathlib import Path

SPEC = json.load(open('/home/user/ur_studio/ep85_spec.json'))
SEG = Path('/home/user/.cache/ep85/seg_master')


def dur(p):
    try:
        return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
                                             'format=duration', '-of', 'csv=p=0', str(p)]).strip())
    except Exception:
        return None


t = dur(SEG / '000_intro.mp4')
rows = [('00:00', 'Opening')]
out = []
for c in SPEC['chapters']:
    d = dur(SEG / f"{c['id']}.mp4")
    if d is None:
        print('MISSING', c['id'])
        continue
    m, s = divmod(int(round(t)), 60)
    rows.append((f'{m:02d}:{s:02d}', c['title']))
    out.append((c['id'], t, d, c['title']))
    t += d
mo, so = divmod(int(round(t)), 60)
rows.append((f'{mo:02d}:{so:02d}', 'Closing'))
tot = t + dur(SEG / '999_outro.mp4')
print('total', f'{int(tot)//60}:{int(tot) % 60:02d}', f'{tot:.2f}s')
for r in rows:
    print(r[0], r[1])
print()
for cid, st, d, title in out:
    print(cid, f'{int(st)//60}:{int(st) % 60:02d}', f'{d:.2f}s', title)
Path('/home/user/.cache/ep85/chapters.txt').write_text(
    '\n'.join(f'{a} {b}' for a, b in rows) + f'\nTOTAL {tot:.2f}\n')
