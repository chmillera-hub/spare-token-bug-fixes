"""Generate both scientific figures after node run.cjs. Standard library only."""
from collections import defaultdict
import csv, math
from pathlib import Path
root=Path(__file__).parent
def read(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))
data=defaultdict(list)
props={p['shape']:p for p in read('properties')}
for row in read('traces'):
    data[row['shape'],row['test']].append([float(row[k]) for k in ('time_s','departure_deg','pole_x','pole_y','pole_z')])
paper='#0e1420'
ink='#eef3ff'
muted='#b4c4d6'
grid='#344052'
orange='#ff995c'
cyan='#66e1d1'
lav='#c2aaff'
out=[]
def begin(w,h,title):
    out.clear()
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DejaVu Sans,Arial,sans-serif"><title>{title}</title><rect width="{w}" height="{h}" fill="{paper}" rx="14"/>')
def label(x,y,content,size=19,color=ink,anchor='start',weight=400):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{content}</text>')
def line(x,y,X,Y,color=grid):
    out.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{color}" fill="none" stroke-width="1.3"/>')
def circle(x,y,r,stroke=grid,fill='none'):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" stroke="{stroke}" fill="{fill}"/>')
def path(pts,color,width=2.5,opacity=.94):
    points=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
    out.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"/>')
def save(name):
    (root/name).write_text('\n'.join(out+['</svg>\n']))
begin(830,930,'Paths of the marked axis after one upward impulse')
label(34,52,'Where does the axis point after a tap?',31,weight=700)
label(35,89,'Looking down the launch axis  ·  120 rpm  ·  2 N·s edge lift',21,muted)
for i,(name,title,col) in enumerate([('ring','Donut',cyan),('tee','T-bar',orange),('strip','Möbius strip',lav),('oval','Oval noodle','#ffd16d')]):
    x,y=213+(i%2)*404,275+(i//2)*369
    R=150
    for deg in [10,20,30,40]:circle(x,y,deg*R/40)
    line(x-R,y,x+R,y);line(x,y-R,x,y+R)
    theta=math.radians(float(props[name]['max_axis_offset_deg']))
    points=[]
    for t,d,a,b,c in data[name,'lift']:
        if theta:
            a,b=b,-math.cos(theta)*a-math.sin(theta)*c
        div=math.hypot(a,b) or 1
        points.append((x+R*d*a/(40*div),y-R*d*b/(40*div)))
    path(points,col,1.85,.88)
    path(points[:16],ink,3)
    circle(x,y,4,ink,ink)
    label(x,y+184,title,24,col,'middle',700)
    label(x,y+213,f"Peak {max(v[1] for v in data[name,'lift']):.1f}° in 12 s",18,muted,'middle')
label(36,880,'The white dot is the start. White traces the first 0.125 s.',20,muted)
label(36,908,'Each ring adds 10° of tilt. The outer ring marks 40°.',20,muted)
save('axis-paths.svg')
begin(880,854,'Reversals near the middle principal axis')
label(37,50,'A one-degree error, three different clocks',31,weight=700)
label(38,90,'Tilt from the original direction  ·  120 rpm  ·  no tap',22,muted)
for i,(name,title,col) in enumerate([('tee','T-bar',orange),('strip','Möbius strip',lav),('oval','Oval noodle',cyan)]):
    top=173+i*217
    left=96
    width=742
    label(left,top-23,title,23,col,weight=700)
    pts=data[name,'near_middle']
    first=next(r['first_150_s'] for r in read('summary') if r['shape']==name and r['test']=='near_middle')
    label(left+width,top-23,f'First 150° crossing at {float(first):.2f} s',19,muted,'end')
    for j in [0,90,180]:
        y=top+(180-j)*.76
        label(left-12,y+6,str(j)+'°',18,muted,'end')
        line(left,y,left+width,y)
    for j in range(0,13,2):
        x=left+j*width/12
        line(x,top,x,top+137)
        if i==2:label(x,top+170,str(j)+' s',18,muted,'middle')
    path([(left+t*width/12,top+(180-d)*.76) for t,d,*_ in pts],col,3)
    circle(left+float(first)*width/12,top+30*.76,5,ink,ink)
label(36,827,'A return to 30° counts as the next reversal. All three traces use the same scale.',18,muted)
save('reversals.svg')
