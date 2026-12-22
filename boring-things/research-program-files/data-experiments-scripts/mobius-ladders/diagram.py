"""Render four exact balanced cuts of the eight-rung ladders as SVG."""
from math import pi,cos,sin
from pathlib import Path
from ribbon_checks import edges,histogram
bg='#f7f8fb'
ink='#132c42'
dark='#00665c'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="920" viewBox="0 0 860 920" role="img" aria-labelledby="ttl desc">',
     '<title id="ttl">Can a cut see the twist?</title>',
     '<desc id="desc">Ordinary and Möbius eight-rung ladders. Minimum equal cuts use four edges each. Maximum equal cuts cross 24 and 22 edges respectively. The upper crossed links in the bottom right diagram connect matching colors.</desc>',
     f'<rect x="0" y="0" width="860" height="920" rx="22" fill="{bg}"/>']
def text(x,y,s,size,w=500,color=ink,anchor='middle'):
 out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{w}">{s}</text>')
def line(a,b,color,width):
 out.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')
def node(x,y,group):
 if group:
  out.append(f'<rect x="{x-10:.2f}" y="{y-10:.2f}" width="20" height="20" rx="4" fill="#f6aa41" stroke="#793d06" stroke-width="2"/>')
 else:
  out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="11" fill="#2164ae" stroke="#123e70" stroke-width="2"/>')
text(430,53,'Can a cut see the twist?',36,700)
text(430,91,'Divide 16 points into two groups of eight.',23)
node(101,132,0);node(134,132,1);text(158,139,'Groups',20,500,ink,'start')
line((276,132),(330,132),dark,6);text(347,139,'Crosses groups',20,500,ink,'start')
line((544,132),(596,132),'#9daabb',4);text(614,139,'Same group',20,500,ink,'start')
for col,x in enumerate([220,640]):
 text(x,202,['Ordinary loop','Möbius loop'][col],29,700)
 for row,y in enumerate([381,732]):
  pts=[];group=[]
  for i in range(16):
   station=i%8
   a=(station+.5)*pi/4-pi/2
   r=137 if i<8 else 84
   pts.append((x+r*cos(a),y+r*sin(a)))
   group.append((station+i//8)%2 if row else int(2<=station<=5))
  assert sum(group)==8
  total=0
  for i,j in edges(8,col):
   diff=group[i]!=group[j];total+=diff
   if i==15 and col:line(pts[i],pts[j],bg,13)
   line(pts[i],pts[j],dark if diff else '#9daabb',6 if diff else 4)
  for (u,v),label in zip(pts,group):node(u,v,label)
  counts=histogram(8,col)
  assert total==(max if row else min)(counts)
  text(x,y+2,str(total),46,700,dark)
  text(x,y+29,'links cut',18)
  text(x,y+174,['Minimum','Maximum'][row],23,650)
line((61,584),(799,584),'#d7e1e7',2)
line((430,183),(430,883),'#d7e1e7',2)
out.append('</svg>')
Path(__file__).with_name('ladder-cuts.svg').write_text('\n'.join(out)+'\n')
