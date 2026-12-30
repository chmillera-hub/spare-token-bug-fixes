"""Checks the closed-form hillside height for the page mountain-slopes/slope-equations.md.
Soil creeps at speed D * slope / (1 - (slope/S)^2) so the slope can never pass S. Solving that rule with steady
wearing E gives slope(x) = (S^2/(2 a x)) * (sqrt(1 + (2 a x/S)^2) - 1) with a = E/D and adding up that slope gives
height drop(x) = (S^2/(2a)) * (sqrt(1+u^2) - 1 - ln((1 + sqrt(1+u^2))/2)) with u = 2 a x / S."""
import math
from scipy.integrate import quad
S=0.6; a=0.5
def slope(x): return 0 if x==0 else (S*S/(2*a*x))*(math.sqrt(1+(2*a*x/S)**2)-1)
def drop(x):
    u=2*a*x/S; r=math.sqrt(1+u*u); return (S*S/(2*a))*(r-1-math.log((1+r)/2))
for x in (0.5,1,2,4,8,16):
    print(f"x={x:5}  numeric sum {quad(slope,0,x)[0]:.12f}  formula {drop(x):.12f}  plain parabola a x^2/2 {a*x*x/2:.4f}  slope {slope(x):.4f}")
print('far from the top the slope settles at S =',S,'which is about',round(math.degrees(math.atan(S)),1),'degrees')
xs=[i/2 for i in range(-8,9)]
print('chart heights 4 - x^2/4:',[round(4-0.25*x*x,2) for x in xs])
print('chart heights bending curve:',[round(4-drop(abs(x)),2) for x in xs])
print('chart heights volcano 4 e^(-0.15|x|):',[round(4*math.exp(-0.15*abs(x)),2) for x in xs])
