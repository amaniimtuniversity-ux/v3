#!/usr/bin/env python3
"""Build ONE 4K plate: python3 oneplate.py <name>"""
import sys, gc, os
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
TW, TH = 3840, 2160

# name: (file, crop box as fractions or None, brightness multiplier)
SPEC = {
    'bennusurf': ('bennusurf.jpg', (0.0, 0.0, 0.40, 1.0), 1.0),   # left wide-angle panel of the trio
    'tagflip':   ('tagflip.jpg', None, 1.0),
    'canister':  ('canister.jpg', (0.0, 0.18, 1.0, 0.74), 1.0),   # landscape band from the tall frame
    'vial':      ('vial.jpg', None, 1.0),
    'gravel':    ('gravel.jpg', None, 1.0),
    'arrives':   ('arrives.jpg', None, 1.0),
    'team':      ('team.jpg', None, 1.0),
    'capsule1':  ('capsule1.jpg', None, 1.0),
    'capsule2':  ('capsule2.jpg', None, 1.0),
    'liftoff':   ('liftoff.jpg', None, 1.0),
    'tvac':      ('tvac.jpg', None, 1.0),
    'lab2025':   ('lab2025.jpg', None, 1.0),
}

name = sys.argv[1]
fn, box, gamma = SPEC[name]
im = Image.open(f'/home/user/.cache/ep85/raw/{fn}')
im.draft('RGB', (TW * 2, TH * 2))
src = im.convert('RGB')
if box:
    src = src.crop((int(box[0] * src.width), int(box[1] * src.height),
                    int(box[2] * src.width), int(box[3] * src.height)))
sc = max(TW / src.width, TH / src.height)
sw, sh = max(TW, int(src.width * sc + 0.5)), max(TH, int(src.height * sc + 0.5))
out = src.resize((sw, sh), Image.LANCZOS)
del src, im
gc.collect()
l, t = (sw - TW) // 2, (sh - TH) // 2
out = out.crop((l, t, l + TW, t + TH))
out = out.filter(ImageFilter.UnsharpMask(radius=1.8 if sc > 1.0 else 1.4,
                                         percent=70 if sc > 1.0 else 45, threshold=3))
os.makedirs('/home/user/.cache/ep85/plate', exist_ok=True)
out.save(f'/home/user/.cache/ep85/plate/{name}.jpg', quality=93, subsampling=1)
print(f'{name}: {TW}x{TH} scale {sc:.2f}')
