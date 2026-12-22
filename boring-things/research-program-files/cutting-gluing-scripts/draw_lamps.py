# Draws the three lamps picture. Run with: python3 draw_lamps.py   (needs cairosvg for a PNG copy)
import math, random
random.seed(4); INK = '#1d2433'; r3 = math.sqrt(3); W, Hh = 1200, 1180; out = []
def text(x, y, s, size=24, weight='normal', anchor='middle', color=INK): out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def line(a, b, c, w): out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
COL = ['#e4572e', '#1789c9', '#8a5cd1']
def lamps(P):
    for p, n, c in zip(P, 'ABC', COL): out.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="21" fill="{c}" stroke="{INK}" stroke-width="3"/>'); text(p[0], p[1] + 8, n, 23, 'bold', color='#ffffff')
def tri(cx, cy, s): return [(cx - s / 2, cy + s * r3 / 6), (cx + s / 2, cy + s * r3 / 6), (cx, cy - s * r3 / 3)]
text(W / 2, 58, 'Three lamps one step apart', 42, 'bold')
text(W / 2, 98, 'How much wire does one shared on or off setting need?', 26, color='#3c4557')
P = tri(210, 260, 210); [line(P[2], P[i], INK, 6) for i in (0, 1)]; lamps(P); text(210, 395, 'two cables: 2', 27, 'bold')
P = tri(600, 260, 210); [line((600, 260), p, INK, 6) for p in P]; lamps(P); text(600, 395, 'three spokes: 1.732', 27, 'bold')
P = tri(990, 260, 210); g = 33
out.append(f'<polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in P)}" fill="none" stroke="#f0b429" stroke-width="70" stroke-linejoin="round"/><polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in P)}" fill="#ffffff" stroke="#ffffff" stroke-width="56" stroke-linejoin="round"/>')
lamps(P); text(990, 395, 'half the rope around: 1.5', 27, 'bold')
text(990, 427, '(the long-run price)', 20, color='#5b6475')
text(W / 2, 500, 'The same 1.5 counted with random straight cuts', 34, 'bold')
P = tri(600, 810, 420); box = (150, 540, 1050, 1010); n = 0; miss = 0
while n < 66:
    th = random.uniform(0, math.pi); c = random.uniform(-330, 330); nx, ny = math.cos(th), math.sin(th); s = [(p[0] - 600) * nx + (p[1] - 790) * ny - c > 0 for p in P]
    if min(abs((p[0] - 600) * nx + (p[1] - 790) * ny - c) for p in P) < 24: continue
    pts = []
    for t in range(-7000, 7001, 4):
        x, y = 600 + c * nx - ny * t / 10, 790 + c * ny + nx * t / 10
        if box[0] < x < box[2] and box[1] < y < box[3]: pts.append((x, y))
    if len(pts) < 2: continue
    k = sum(s)
    if k in (0, 3):
        if miss < 16: line(pts[0], pts[-1], '#d3d7de', 2); miss += 1
    else: line(pts[0], pts[-1], COL[s.index(k == 1)], 2.6)
    n += 1
lamps(P)
for i, (nm, x) in enumerate((('A', 230), ('B', 600), ('C', 970))): text(x, 1062, f'cuts with {nm} alone: 0.5', 25, 'bold', color=COL[i])
text(W / 2, 1106, '0.5 + 0.5 + 0.5 = 1.5', 31, 'bold'); text(W / 2, 1146, 'Gray cuts miss the group of lamps and count for nothing.', 21, color='#5b6475')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}"><rect width="100%" height="100%" fill="#ffffff"/>' + ''.join(out) + '</svg>'
open('lamp-picture.svg', 'w').write(svg); import cairosvg; cairosvg.svg2png(bytestring=svg.encode(), write_to='lamp.png'); print(len(svg))
