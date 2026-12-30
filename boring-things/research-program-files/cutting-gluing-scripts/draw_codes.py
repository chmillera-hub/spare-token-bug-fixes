# Draws one example of every unique code for one shape as a tall picture. Run with: python3 draw_codes.py triangle   (or square or circle)
import pickle, sys, math, cairosvg
import unique_codes
from unique_codes import CORNERS, spot, pieces, sides, H
unique_codes.RIM = 240; shape = sys.argv[1]; INK = '#1d2433'
COL = {2: '#f7a8c9', 3: '#ffd166', 4: '#7cc6fe', 5: '#ff9f80', 6: '#b9a2f5', 7: '#8fdcb0', 8: '#c9b18f', 9: '#d9d9d9'}
top = {'triangle': H, 'square': 1, 'circle': 1}[shape]; W, cols = 1200, 6; gx = 188; size = {'triangle': 156, 'square': 138, 'circle': 142}[shape]; gy = size * top + 48; out = []; y = 62
data = {k: pickle.load(open(f'placed_{shape}_{k}.pkl', 'rb')) for k in (1, 2, 3, 4)}
def text(x, y, s, size=30, weight='normal', anchor='start', color=INK): out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def cell(cx, y, code, cuts):
    f = lambda p: f'{cx + (p[0] - .5) * size:.1f},{y + (top - p[1]) * size:.1f}'
    P = pieces(shape, cuts); assert ''.join(map(str, sorted(map(sides, P)))) == code
    for Q in P: out.append(f'<polygon points="{" ".join(f(p) for p, _ in Q)}" fill="{COL[sides(Q)]}"/>')
    for a, b in cuts: A, B = f(spot(shape, a)).split(','), f(spot(shape, b)).split(','); out.append(f'<line x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    if shape == 'circle': out.append(f'<circle cx="{cx:.1f}" cy="{y + size / 2:.1f}" r="{size / 2:.1f}" fill="none" stroke="{INK}" stroke-width="3.2"/>')
    else: out.append(f'<polygon points="{" ".join(f(p) for p in CORNERS[shape])}" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>')
    text(cx, y + top * size + 27, code, 22, 'bold', 'middle')
n = [len(data[k]) for k in (1, 2, 3, 4)]
text(W / 2, y, f'Unique {shape} codes', 42, 'bold', 'middle'); y += 42; text(W / 2, y, f'1 cut = {n[0]}   |   2 cuts = {n[1]}   |   3 cuts = {n[2]}   |   4 cuts = {n[3]}', 28, anchor='middle', color='#3c4557')
used = sorted({int(c) for k in data for code in data[k] for c in code}); y += 30; step = 1100 / len(used); lx = (W - step * len(used)) / 2 + 10
for s in used: out.append(f'<rect x="{lx:.0f}" y="{y}" width="28" height="28" rx="5" fill="{COL[s]}" stroke="{INK}" stroke-width="1.5"/>'); text(lx + 37, y + 23, f'{s} sides', 23); lx += step
y += 62; ex = {'triangle': 'Code 334 means two pieces with 3 sides and one piece with 4 sides.', 'square': 'Code 335 means two pieces with 3 sides and one piece with 5 sides.', 'circle': 'Code 223 means two pieces with 2 sides and one with 3. A curved edge counts as one side.'}[shape]
text(W / 2, y, ex, 21, anchor='middle', color='#5b6475')
for k in (1, 2, 3, 4):
    codes = sorted(data[k], key=lambda c: (len(c), c)); y += 58; out.append(f'<rect x="30" y="{y - 38}" width="{W - 60}" height="54" rx="10" fill="{INK}"/>'); text(52, y, f'{k} cut{"s" if k > 1 else ""}: {len(codes)} unique code{"s" if len(codes) > 1 else ""}', 31, 'bold', color='#ffffff'); y += 30
    for m in sorted({len(c) for c in codes}):
        sub = [c for c in codes if len(c) == m]; y += 24; text(45, y, f'{m} pieces: {len(sub)} code{"s" if len(sub) > 1 else ""}', 25, 'bold', color='#3c4557'); y += 20
        for i, c in enumerate(sub): cell(130 + (i % cols) * gx, y + (i // cols) * gy, c, data[k][c][1])
        y += math.ceil(len(sub) / cols) * gy
y += 14; svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {y:.0f}" width="{W}" height="{y:.0f}"><rect width="100%" height="100%" fill="#ffffff"/>' + ''.join(out) + '</svg>'
open(f'{shape}-codes.svg', 'w').write(svg); cairosvg.svg2png(bytestring=svg.encode(), write_to=f'Unique {shape} codes.png'); print(shape, n, round(y), len(svg))
