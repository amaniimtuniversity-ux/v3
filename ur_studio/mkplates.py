#!/usr/bin/env python3
"""EP83: normalise the raw pulls into 2800x1575 plates."""
import os
from PIL import Image, ImageFilter

RAW = '/home/user/.cache/ep83/raw'
OUT = '/home/user/.cache/ep83/plate'
TW, TH = 2800, 1575
MOSAIC = 'E2_PIA26749_Psyche_Imager_Mars_Mosaic1_F247E.jpg'
SPEC = {
    'meteorite':    ('ironmet.jpg', None),
    'launch':       ('launch.jpg', (0.0, 0.10, 1.0, 0.92)),
    'thruster':     ('thruster.jpg', (0.0, 0.0, 0.70, 1.0)),
    'ceres':        ('ceres.jpg', None),
    'launchprep':   ('launchprep.jpg', None),
    'marsmosaic':   (MOSAIC, (0.03, 0.09, 0.97, 0.97)),
    'thrusters2':   ('thrusters2.jpg', None),
    'laserbeacon':  ('laserbeacon.jpg', None),
    'dsoc':         ('dsoc.jpg', None),
    'dsnhybrid':    ('dsnhybrid.jpg', None),
    'magnetometer': ('magnetometer.jpg', None),
    'grns':         ('grns.jpg', None),
    'imager':       ('imager.jpg', None),
}
os.makedirs(OUT, exist_ok=True)
for name, (fn, box) in SPEC.items():
    src = Image.open(f'{RAW}/{fn}').convert('RGB')
    if box:
        src = src.crop((int(box[0] * src.width), int(box[1] * src.height),
                        int(box[2] * src.width), int(box[3] * src.height)))
    sc = max(TW / src.width, TH / src.height)
    sw, sh = max(TW, int(src.width * sc + 0.5)), max(TH, int(src.height * sc + 0.5))
    im = src.resize((sw, sh), Image.LANCZOS)
    l, t = (sw - TW) // 2, (sh - TH) // 2
    im = im.crop((l, t, l + TW, t + TH))
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=3))
    im.save(f'{OUT}/{name}.jpg', quality=92, subsampling=1)
    print(f'{name}: {src.width}x{src.height} -> {TW}x{TH}')
