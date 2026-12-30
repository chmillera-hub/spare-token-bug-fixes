# Draws every triangle layout found by count_layouts.py (placed by realize.py) as one tall picture. Run with: python3 draw_cuts.py   (needs cairosvg for the PNG copy)
import pickle, math
from check_layouts import boundary
R = pickle.load(open('realized.pkl', 'rb')); H = math.sqrt(3) / 2
COL = {3: '#ffd166', 4: '#7cc6fe', 5: '#ff9f80', 6: '#b9a2f5'}
W, cols, size, gx, gy, x0 = 1200, 6, 158, 188, 176, 45; y = 0; out = []
def text(x, y, s, size=30, weight='normal', anchor='start', color='#1d2433'): out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def tri(x, y, s, item, label):
    (_, (w, cuts, P)) = item; f = lambda p: f'{x + p[0] * s:.1f},{y + (H - p[1]) * s:.1f}'
    for Q in P: out.append(f'<polygon points="{" ".join(f(p) for p in Q)}" fill="{COL[len(Q)]}"/>')
    for a, b in cuts:
        A, B = f(boundary(a)).split(','), f(boundary(b)).split(','); out.append(f'<line x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" stroke="#1d2433" stroke-width="2.6" stroke-linecap="round"/>')
    out.append(f'<polygon points="{f((0,0))} {f((1,0))} {f((.5,H))}" fill="none" stroke="#1d2433" stroke-width="3.4" stroke-linejoin="round"/>')
    text(x + s * .5, y + H * s + 23, label, 18, anchor='middle', color='#5b6475')
y = 62; text(W / 2, y, 'Every way to cut a triangle with straight cuts', 42, 'bold', 'middle')
y += 42; text(W / 2, y, '1 cut = 2 ways   |   2 cuts = 12 ways   |   3 cuts = 116 ways', 27, anchor='middle', color='#3c4557')
y += 34; lx = 190
for n in (3, 4, 5, 6): out.append(f'<rect x="{lx}" y="{y}" width="30" height="30" rx="5" fill="{COL[n]}" stroke="#1d2433" stroke-width="1.5"/>'); text(lx + 42, y + 24, f'{n} sides', 26); lx += 215
y += 62; text(W / 2, y, 'Turned and flipped copies count as the same way. Cuts may cross and may pass through corners.', 20, anchor='middle', color='#5b6475')
key = lambda it: (len(it[1][2]), sorted(map(len, it[1][2])))
num = 0
def grid(items):
    global y, num
    for i, it in enumerate(items):
        num += 1; tri(x0 + (i % cols) * gx, y + (i // cols) * gy, size, it, str(num))
    y += math.ceil(len(items) / cols) * gy
for k in (1, 2, 3):
    items = sorted(R[k], key=key); num = 0; y += 62
    out.append(f'<rect x="30" y="{y - 38}" width="{W - 60}" height="54" rx="10" fill="#1d2433"/>'); text(52, y, f'{k} cut{"s" if k > 1 else ""}: {len(items)} ways', 31, 'bold', color='#ffffff'); y += 40
    if k == 1: grid(items); continue
    for n in sorted({len(it[1][2]) for it in items}):
        sub = [it for it in items if len(it[1][2]) == n]; y += 26; text(45, y, f'{n} pieces: {len(sub)} ways', 25, 'bold', color='#3c4557'); y += 20; grid(sub)
y += 10
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {y:.0f}" width="{W}" height="{y:.0f}"><rect width="100%" height="100%" fill="#ffffff"/>' + ''.join(out) + '</svg>'
open('cut-picture.svg', 'w').write(svg)
import cairosvg; cairosvg.svg2png(bytestring=svg.encode(), write_to='every-triangle-cut.png'); print(W, round(y), len(svg))
