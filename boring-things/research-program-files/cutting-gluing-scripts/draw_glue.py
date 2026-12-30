# Draws the glued shapes from glue_catalog.py and the four exact recipes from glue_recipes.py. Run with: python3 draw_glue.py   (needs cairosvg for a PNG copy)
import json, math
D = json.load(open('glue_catalog.json')); r3 = math.sqrt(3); W = 1200; out = []; INK = '#1d2433'
FAM = {'triangle': '#ffd166', 'square': '#7cc6fe', 'circle': '#ff9f80'}
def text(x, y, s, size=26, weight='normal', anchor='start', color=INK): out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def fam(n): return FAM['triangle' if 'triangle' in n else 'square' if 'square' in n else 'circle']
def rot(P, a): return [(math.cos(a) * x - math.sin(a) * y, math.sin(a) * x + math.cos(a) * y) for x, y in P]
def draw(parts, cols, cx, cy, box, scale=None):
    best = min((k * math.pi / 12 for k in range(12)), key=lambda a: (round(max(y for P in parts for _, y in rot(P, a)) - min(y for P in parts for _, y in rot(P, a)), 6)))
    parts = [rot(P, best) for P in parts]; X = [x for P in parts for x, _ in P]; Y = [y for P in parts for _, y in P]
    s = scale or box / max(max(X) - min(X), max(Y) - min(Y)); mx, my = (max(X) + min(X)) / 2, (max(Y) + min(Y)) / 2
    for P, c in zip(parts, cols): out.append(f'<polygon points="{" ".join(f"{cx + (x - mx) * s:.1f},{cy - (y - my) * s:.1f}" for x, y in P)}" fill="{c}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')
def bar(y, s): out.append(f'<rect x="30" y="{y - 38}" width="{W - 60}" height="54" rx="10" fill="{INK}"/>'); text(52, y, s, 29, 'bold', color='#ffffff')
text(W / 2, 62, 'Shapes made by gluing cut pieces together', 42, 'bold', 'middle'); lx = 120
for n, s in (('triangle', 'from the triangle'), ('square', 'from the square'), ('circle', 'from the circle')): out.append(f'<rect x="{lx}" y="86" width="30" height="30" rx="5" fill="{FAM[n]}" stroke="{INK}" stroke-width="1.5"/>'); text(lx + 42, 110, s, 25); lx += 340
y = 186; bar(y, 'Cut a shape in half and glue the halves: 11 different shapes')
rows = [('half triangle', 'Triangle cut in half: 6 shapes'), ('half square (corner to corner)', 'Square cut corner to corner: 3 shapes'), ('half square (rectangle)', 'Square cut down the middle: 2 shapes (the square again and a long bar)'), ('half circle', 'Circle cut in half: 1 shape')]
y += 50
for nm, label in rows:
    text(45, y, label, 24, 'bold', color='#3c4557'); P = D[nm]; col = fam(nm)
    for i, p in enumerate(P): draw(p, [col, col], 130 + (i % 6) * 188, y + 92, 0, 78 if 'square' in nm else 88)
    y += 212
y += 16; bar(y, 'Glue any two of the six pieces: 30 different shapes'); y += 22
for i, (p, ab, d) in enumerate(D['two']): draw(p, [fam(a) for a in ab], 130 + (i % 6) * 188, y + 88 + (i // 6) * 176, 0, 74)
y += 5 * 176 + 52; bar(y, 'Exact recipes with special powers'); y += 40
def sector(c, r, a0, a1, m=60): return [c] + [(c[0] + r * math.cos(a0 + (a1 - a0) * k / m), c[1] + r * math.sin(a0 + (a1 - a0) * k / m)) for k in range(m + 1)]
T = [(0, 0), (1, 0), (.5, r3 / 2)]; big = [T]; bc = [FAM['triangle']]; reu = [T]; rc = [FAM['triangle']]
for i in range(3):
    a, b, p = T[i], T[(i + 1) % 3], T[i - 1]; d = (b[0] - a[0], b[1] - a[1]); o = (d[1], -d[0]); big.append([a, b, (b[0] + o[0], b[1] + o[1]), (a[0] + o[0], a[1] + o[1])]); bc.append(FAM['square'])
    e = (a[0] - p[0], a[1] - p[1]); s = math.atan2(-e[0], e[1]); big.append(sector(a, 1, s, s + 2 * math.pi / 3)); bc.append(FAM['circle'])
    s = math.atan2(d[1], d[0]); q = T[i - 1]; c = T[i - 1]; a0 = math.atan2(a[1] - c[1], a[0] - c[0]); reu.append(sector(c, 1, a0, a0 + math.pi / 3)[1:]); rc.append(FAM['circle'])
hc = lambda cx, s: [(cx + .5 * math.cos(s + math.pi * k / 60), .5 * math.sin(s + math.pi * k / 60)) for k in range(61)]
stad = [[(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)], hc(.5, -math.pi / 2), hc(-.5, math.pi / 2)]
hexa = [[(0, 0), (math.cos(k * math.pi / 3), math.sin(k * math.pi / 3)), (math.cos((k + 1) * math.pi / 3), math.sin((k + 1) * math.pi / 3))] for k in range(6)]
items = [(big, bc, 'Rounded triangle', ['1 triangle + 3 squares', '+ 1 circle in 3 wedges', 'keeps every formula simple']), (reu, rc, 'Same-width roller', ['1 triangle + 3 thin', 'circle slices: same width', 'in every direction']), (stad, [FAM['square'], FAM['circle'], FAM['circle']], 'Racetrack', ['1 square + 2 half circles:', 'bouncing balls turn', 'unpredictable']), (hexa, [FAM['triangle'], '#ffe6a8'] * 3, 'Hexagon', ['triangle slid over its', 'upside-down copy:', 'rope lengths add exactly'])]
for i, (p, c, t, ls) in enumerate(items):
    cx = 165 + i * 290; draw(p, c, cx, y + 130, 220); text(cx, y + 282, t, 25, 'bold', 'middle')
    for k, l in enumerate(ls): text(cx, y + 312 + 27 * k, l, 19, anchor='middle', color='#3c4557')
y += 400
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {y:.0f}" width="{W}" height="{y:.0f}"><rect width="100%" height="100%" fill="#ffffff"/>' + ''.join(out) + '</svg>'
open('glue-picture.svg', 'w').write(svg)
import cairosvg; cairosvg.svg2png(bytestring=svg.encode(), write_to='glue.png'); print(y, len(svg))
