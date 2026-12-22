#!/usr/bin/env python3
"""Génère assets/monde.svg : carte du monde en points, avec des arcs illustratifs vers le Canada (aucune donnée de clientèle).
Source des terres : Natural Earth (domaine public), paquet npm world-atlas, land-110m.json. À lancer à la main : build_world_map.py <land-110m.json>"""
import json, sys, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
t = json.load(open(sys.argv[1])); sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
arcs = []
for a in t['arcs']:
    x = y = 0; pts = []
    for dx, dy in a: x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)
rings = []
def ring(ids):
    out = []
    for i in ids: p = arcs[i] if i >= 0 else arcs[~i][::-1]; out += p[1:] if out else p
    return out
for g in t['objects']['land']['geometries']:
    for poly in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]): rings += [ring(r) for r in poly]
def land(x, y):
    c = False
    for r in rings:
        for (x1, y1), (x2, y2) in zip(r, r[1:]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c
W, L0, L1, T, B = 1000, -168, 180, 78, -56
k = W / (L1 - L0); H = round((T - B) * k * 1.12)
P = lambda lon, lat: ((lon - L0) * k, (T - lat) * k * 1.12)
S = 9.2; dots = []; can = []; row = 0; y = S / 2
while y < H:
    x = S / 2 + (S / 2 if row % 2 else 0)
    while x < W:
        if land(x / k + L0, T - y / (k * 1.12)): dots.append('M%.1f %.1fh0' % (x, y))
        x += S
    y += S * .87; row += 1
MTL = P(-73.6, 45.5)
C = [(-99, 19), (-74, 4.7), (-47, -23), (-7.6, 33.6), (2.3, 48.9), (-17, 14.7), (-4, 5.3), (15, -4.3), (31, 30), (55, 25), (73, 19), (121, 14.6), (104, 1.3), (151, -33.9)]
paths = pins = ''
for i, (lo, la) in enumerate(C):
    x, y = P(lo, la); mx, my = (x + MTL[0]) / 2, (y + MTL[1]) / 2 - (abs(x - MTL[0]) * .24 + 12)
    paths += f'<path d="M{x:.0f} {y:.0f}Q{mx:.0f} {max(my, 14):.0f} {MTL[0]:.0f} {MTL[1]:.0f}" style="animation-delay:-{i * .7 % 5:.1f}s"/>'
    pins += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4"/>'
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><style>.a path{{stroke-dasharray:5 7;animation:f 5s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-60}}}}'
       f'@keyframes p{{0%{{r:8px;opacity:.75}}100%{{r:34px;opacity:0}}}}.p{{animation:p 2.6s ease-out infinite}}@media (prefers-reduced-motion:reduce){{.p,.a path{{animation:none}}}}</style><path d="{"".join(dots)}" stroke="#B4BDCD" stroke-width="5" stroke-linecap="round"/>'
       f'<g class="a" fill="none" stroke="#E1232B" stroke-width="1.8" stroke-opacity=".75">{paths}</g><g fill="#16233D">{pins}</g>'
       f'<circle class="p" cx="{MTL[0]:.0f}" cy="{MTL[1]:.0f}" r="8" fill="#FF4D55"/><circle cx="{MTL[0]:.0f}" cy="{MTL[1]:.0f}" r="17" fill="#E1232B" fill-opacity=".2"/><circle cx="{MTL[0]:.0f}" cy="{MTL[1]:.0f}" r="8" fill="#E1232B" stroke="#fff" stroke-width="2.5"/></svg>')
open(R + 'assets/monde.svg', 'w').write(svg)
# version pour fond bleu marine (accueil)
open(R + 'assets/monde-sombre.svg', 'w').write(svg.replace('#B4BDCD', '#5A6D96').replace('<g fill="#16233D">', '<g fill="#fff">')
    .replace('stroke="#E1232B" stroke-width="1.8" stroke-opacity=".75"', 'stroke="#FF4D55" stroke-width="2.2" stroke-opacity=".95"').replace('fill-opacity=".2"', 'fill-opacity=".35"'))
print(W, H, len(dots), len(svg) // 1024, 'Ko')
