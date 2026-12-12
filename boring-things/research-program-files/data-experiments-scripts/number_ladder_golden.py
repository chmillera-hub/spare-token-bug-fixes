import json
from mpmath import mp,sqrt,mpf,e,euler,log,nstr,sin,pi
mp.dps=30
p=(1+sqrt(5))/2; r5=sqrt(5); r2=sqrt(2); r3=sqrt(3); q5=mpf(5)**mpf(0.25)
G=[
("√5 ÷ 2",r5/2,"Half of √5 and exactly phi − 1/2 so phi = 1/2 + √5/2."),
("(√5/2 + 1) ÷ 2",(r5/2+1)/2,"The average of √5/2 and 1."),
("(1 + 5^(1/4)) ÷ 2",(1+q5)/2,"The golden recipe (1 + root) ÷ 2 applied to the fourth root of 5."),
("√5 ÷ phi",r5/p,"Equals (5 − √5) ÷ 2."),
("Fourth root of 5",q5,"5^(1/4) which is the square root of √5."),
("5 ÷ (1 + √5)",5/(1+r5),"Equals √5 ÷ (2 × phi) and equals (5 − √5) ÷ ... the author also found 2√phi − 1 = 1.5440 sitting 0.07 percent below it."),
("4 ÷ √5",4/r5,"Twice 2 ÷ √5."),
("(2√5 + 1) ÷ 2",(2*r5+1)/2,"√5 + 1/2."),
("2√5",2*r5,"Twice √5."),
("1 ÷ √5",1/r5,"The factor in front of the Fibonacci formula F(n) = (phi^n − (−1/phi)^n) ÷ √5."),
("1 ÷ (2√5)",1/(2*r5),"Half of 1 ÷ √5 and shares its digits with √5 shifted one place."),
("2(1 + √2)",2*(1+r2),"Twice the silver ratio."),
("√5 ÷ 4",r5/4,"Half of √5/2."),
("1 ÷ √2",1/r2,"Half of √2 and the cosine of an eighth turn."),
("(√5/4 + 1) ÷ 2",(r5/4+1)/2,"The average of √5/4 and 1."),
("2 ÷ √5",2/r5,"The flip of √5/2."),
("√phi",sqrt(p),"The square root of the golden ratio."),
("2√phi",2*sqrt(p),"Twice the square root of the golden ratio."),
("2√phi − 1",2*sqrt(p)-1,"Sits 0.07 percent below 5 ÷ (1 + √5) as the author noticed."),
("phi ÷ 2",p/2,"Equals cos(π/5) which is the cosine of a fifth of a half turn."),
("(phi − 1/2)²",(p-mpf(1)/2)**2,"Exactly 5/4 because phi − 1/2 = √5/2."),
("1 − 2 ÷ √5",1-2/r5,"One minus the flip of √5/2."),
("5√5",5*r5,"Five times √5 and shares its digits with √5/2 shifted one place."),
("(phi + 1) ÷ 2",(p+1)/2,"The average of phi and 1 which also equals phi² ÷ 2."),
("(1 + √3) ÷ 2",(1+r3)/2,"The golden recipe (1 + root) ÷ 2 applied to √3."),
("((1 + √3) ÷ 2)²",((1+r3)/2)**2,"The square of (1 + √3) ÷ 2. Sits 0.11 percent below ((2√5 + 1)/2 + 1) ÷ 2 as the author noticed."),
("((2√5 + 1)/2 + 1) ÷ 2",((2*r5+1)/2+1)/2,"The average of (2√5 + 1)/2 and 1."),
("(√2 + 5^(1/4)) ÷ 2",(r2+q5)/2,"The average of √2 and the fourth root of 5."),
("1 ÷ (2(1 + √2) + 1)",1/(2*(1+r2)+1),"Equals 3 − 2√2 which is the silver ratio to the power −2."),
("((2√6 + 1)/2 + 1) ÷ 2",((2*sqrt(6)+1)/2+1)/2,"The same recipe as the √5 version with √6 in its place."),
("1 ÷ ((2/√5 + 1)/2) + 1",1/((2/r5+1)/2)+1,"The flip of the average of 2/√5 and 1 plus 1."),
("((2√5 + 1)/2 + √5) ÷ 2",((2*r5+1)/2+r5)/2,"The average of (2√5 + 1)/2 and √5."),
("√5/2 + 1 + 1 ÷ (1 + √2)",r5/2+1+1/(1+r2),"Mixes the golden √5/2 with the silver ratio's flip √2 − 1."),
("1 ÷ ((1 + √3) ÷ 2)^4",1/((1+r3)/2)**4,"The flip of the fourth power of (1 + √3) ÷ 2."),
("√6 + √5/4 + 1",sqrt(6)+r5/4+1,"√6 plus √5/4 plus 1."),
("1 ÷ (1 + √2)",1/(1+r2),"Equals √2 − 1 which is the flip of the silver ratio."),
("(√5 ÷ (√5 + 1))²",(r5/(r5+1))**2,"The square of √5 ÷ (2 phi)."),
("√5 + 1 + √5/4 + 1",r5+1+r5/4+1,"2 phi plus √5/4 plus 1."),
("1 ÷ ((1 + √3) ÷ 2)²",1/((1+r3)/2)**2,"Equals 4 − 2√3."),
("1 ÷ (√(√3 + 5))³",1/sqrt(r3+5)**3,"The flip of the cube of √(√3 + 5)."),
("(√5 + 1 ÷ (1 + √2))²",(r5+1/(1+r2))**2,"Mixes √5 with the silver ratio's flip √2 − 1."),
("(√5/4 + 1) ÷ √5",(r5/4+1)/r5,"Equals 1/4 + 1/√5."),
("(1 + √2) ÷ (√5 + 1)",(1+r2)/(r5+1),"The silver ratio divided by twice the golden ratio."),
("√3 ÷ 2",r3/2,"The sine of a third of a half turn."),
("((√5 + 1)/4 + 1) ÷ 2",((r5+1)/4+1)/2,"The average of phi/2 and 1."),
("(1 + √3/2) ÷ 2",(1+r3/2)/2,"The average of 1 and √3/2."),
("(2/√5 + 1) ÷ 2",(2/r5+1)/2,"The average of 2/√5 and 1."),
("1 ÷ (5√2)",1/(5*r2),"Shares its digits with √2 shifted one place."),
("Dark phi",(1+sqrt(mpf("5.4")))/2,"The author's dark phi: the answer of x² − x − 0.1 = 1 which also equals (1 + 3√(3/5)) ÷ 2. Golden phi answers x² − x − 1 = 0."),
("Dark phi partner",(1-sqrt(mpf("5.4")))/2,"The other answer of x² − x − 0.1 = 1."),
("phi⁴",p**4,"Equals (7 + 3√5) ÷ 2."),
("phi⁸",p**8,"Equals (47 + 21√5) ÷ 2."),
("phi¹⁵",p**15,"Equals 610 phi + 377 and sits just above the whole number 1364 because phi¹⁵ − phi^(−15) = 1364 exactly."),
("phi^(−15)",p**-15,"The tiny amount phi¹⁵ sits above 1364."),
("2 phi − e",2*p-e,"The author noticed it sits near gamma 0.5772 and the gap is 0.0594."),
("2phi − √5/4 + √2 − 1 ÷ 10 ... gap to e",2*p-r5/4+(r2-1)/10-e,"How far the author's formula 2 phi − √5/4 + (√2 − 1)/10 lands from e."),
("ln 2 − (1 + √10) ÷ 6",log(2)-(1+sqrt(10))/6,"How far (1 + √10) ÷ 6 lands from ln 2."),
("√5/2 + phi − e + 0.04 − gamma/10",r5/2+p-e+mpf("0.04")-euler/10,"The author's mix of golden numbers with e and gamma that lands near zero."),
("√5/2 − 10 phi ÷ 137",r5/2-10*p/137,"The author's mix of √5/2 with phi and 137 that lands near 1."),
("2 sin(54°)",2*sin(54*pi/180),"Exactly phi because a regular pentagon's angles hold the golden ratio."),
]
d=json.load(open('all.json'))
d=[r for r in d if r[3]!="gold"]
have={r[0] for r in d}
for n,v,t in G:
    t=t.replace("Equals √5 ÷ (2 × phi) and equals (5 − √5) ÷ ... the author also found 2√phi − 1 = 1.5440 sitting 0.07 percent below it.","Equals √5 ÷ (2 × phi). The author found 2√phi − 1 = 1.5440 sitting 0.07 percent below it.")
    s=nstr(v,10)
    if abs(v)<1e-3: s=nstr(v,10).replace('e-',' × 10^−')
    d.append([n,float(v),s.replace('-','−'),"gold","From the author's golden ratio notes. "+t,""])
d.sort(key=lambda r:-r[1])
json.dump(d,open('all.json','w'),ensure_ascii=False)
print(len(d))
for n,v,t in G: print(n, nstr(v,12))
