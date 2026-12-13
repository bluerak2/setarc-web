#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SETARC v4.9 - restore the missing cable wire on the cable upright row END frame.

The v4.8 END art has the man, the straight bar and the cable machine, but the
steel cable running from the bar clip down to the low pulley was erased by the
alpha matte step. This script re-draws that wire in the same steel-grey tone on
top of the existing 384px RGBA WebP and bumps the version strings to 4.9.
"""
import base64, io, re, sys

from PIL import Image, ImageDraw, ImageFilter

KEY = '케이블 업라이트 로우'
PATH = [(0.4455, 0.6250), (0.4390, 0.6650), (0.4372, 0.7050), (0.4395, 0.7400),
        (0.4480, 0.7700), (0.4650, 0.7890), (0.4950, 0.7990), (0.5300, 0.8010),
        (0.5600, 0.8000), (0.5790, 0.7970)]
R = 1536
COLOR = (132, 138, 150, 255)
WIDTH = 5

def catmull(pts, n=80):
    pts = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x * R, y * R))
    return out

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
    t = open(path, encoding='utf-8').read()
    i = t.find('const EX_ART_END_MAP = {')
    j = t.find('\n};', i)
    if i < 0 or j < 0:
        raise SystemExit('EX_ART_END_MAP not found')
    seg = t[i:j]
    pat = re.compile(r'("%s": "data:image/webp;base64,)([A-Za-z0-9+/=]+)(")' % re.escape(KEY))
    m = pat.search(seg)
    if not m:
        raise SystemExit('END entry not found')
    old_b64 = m.group(2)
    end_im = Image.open(io.BytesIO(base64.b64decode(old_b64)))

    pts = catmull(PATH)
    layer = Image.new('RGBA', (R, R), (0, 0, 0, 0))
    ImageDraw.Draw(layer).line(pts, fill=COLOR, width=WIDTH, joint='curve')
    layer = layer.filter(ImageFilter.GaussianBlur(0.6)).resize((384, 384), Image.LANCZOS)
    out = Image.alpha_composite(end_im.convert('RGBA').resize((384, 384), Image.LANCZOS), layer)
    buf = io.BytesIO()
    out.save(buf, 'WEBP', quality=72, method=6, alpha_quality=26)
    new_b64 = base64.b64encode(buf.getvalue()).decode('ascii')
    print('b64 %d -> %d chars' % (len(old_b64), len(new_b64)))

    t = t[:i] + seg[:m.start(2)] + new_b64 + seg[m.end(2):] + t[j:]
    t = t.replace('<title>SETARC v4.8</title>', '<title>SETARC v4.9</title>')
    t = t.replace("const APP_VERSION = '4.8';", "const APP_VERSION = '4.9';")
    t = t.replace('id="setup-ver-pill">v4.8<', 'id="setup-ver-pill">v4.9<')
    open(path, 'w', encoding='utf-8').write(t)
    print('written', path, len(t), 'chars')


if __name__ == '__main__':
    main()



