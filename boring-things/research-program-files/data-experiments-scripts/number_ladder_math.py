from mpmath import mp,mpf,e,pi,sqrt,log,exp,euler,lambertw,zeta,catalan,polylog,gamma,e1,agm,atan,fib,nsum,inf,factorial,zetazero,mpc
import json
mp.dps=40
O=lambertw(1).real; g=+euler; phi=(1+sqrt(5))/2
def tower(b,n=4000):
    t=mpf(1)
    for _ in range(n): t=b**t
    return t
def itower():
    t=mpc(1)
    for _ in range(3000): t=mpc(0,1)**t
    return t
ti=itower()
C=[
("Middle of row 100 of Pascal's triangle",mpf(100891344545564193334812497256),"count","The number of ways to choose 50 things from 100. The bell curve estimate 2^100 ÷ √(50π) gives about 1.0114 × 10^29."),
("e^(π√163)",exp(pi*sqrt(163)),"near","Misses a whole number by less than a trillionth because 163 is the largest of the nine special numbers whose number systems split into primes one way."),
("Partitions of 100",mpf(190569292),"count","The number of ways to split 100 into smaller whole numbers. The growth formula with e and π estimates about 199 million."),
("Fifth busy beaver value",mpf(47176870),"rules","The longest run of a five-state rule-following machine that stops. Proven in 2024."),
("Collatz check bound",mpf(3)*mpf(10)**20,"rules","Every Collatz starting number up to about this size has been checked and reaches 1."),
("Kissing number in 24 dimensions",mpf(196560),"space","How many equal balls can touch one ball at once in twenty-four dimensions."),
("Partition growth estimate for 100",exp(pi*sqrt(mpf(200)/3))/(400*sqrt(3)),"count","The formula e^(π√(2n/3)) ÷ (4n√3) at n = 100 against the true 190569292."),
("Area estimate of primes below one million",mpf(78628),"primes","The area under 1 ÷ ln t from 2 to one million which lands within 0.2 percent of the true count."),
("x ÷ ln x estimate of primes below one million",mpf(10)**6/log(mpf(10)**6),"primes","The simpler estimate which lands about 8 percent low."),
("5x + 1 path from 7 after 40 steps",mpf(273416),"rules","Swapping 3 for 5 in the Collatz rule lets some paths climb away."),
("Primes below one million",mpf(78498),"primes","The true count. The area under 1 ÷ ln t estimates 78628."),
("Collatz peak from 27",mpf(9232),"rules","The highest value the Collatz path from 27 reaches before falling to 1."),
("Kissing number in 8 dimensions",mpf(240),"space","How many equal balls can touch one ball at once in eight dimensions."),
("Prime sign walk at one million",mpf(212),"primes","Adding +1 or −1 or 0 for each whole number by its prime factors up to one million gives 212 against the 1000 a coin-flip walk would wander."),
("Largest special number 163",mpf(163),"primes","The last of the nine numbers 1 2 3 7 11 19 43 67 163."),
("Average Collatz steps for odd non-primes",mpf("137.82"),"rules","Odd starting numbers that are not prime up to one million."),
("Average Collatz steps for odd primes",mpf("136.41"),"rules","Odd prime starting numbers up to one million."),
("Factorial estimate for 5!",sqrt(2*pi*5)*(5/e)**5,"growth","√(2πn) × (n ÷ e)^n at n = 5 against the true 120."),
("Collatz steps from 27",mpf(111),"rules","27 takes 111 steps to reach 1 while its neighbors 26 and 28 take 10 and 18."),
("Kissing number in 4 dimensions",mpf(24),"space","How many equal balls can touch one ball at once in four dimensions."),
("e^π",exp(pi),"turn","Equals (−1)^(−i) and is proven algebraically independent of π."),
("First zeta zero height",zetazero(1).imag,"primes","The first point where the zeta function equals zero sits at height 14.1347 on the one-half line."),
("Kissing number in 3 dimensions",mpf(12),"space","Twelve equal balls can touch one ball in space."),
("Ball volume peak in five dimensions",pi**mpf(2.5)/gamma(mpf(3.5)),"space","A ball of radius 1 holds the most volume in five dimensions."),
("Chaos constant",mpf("4.669201609102990671853203820466"),"lone","How fast doubling patterns speed up before chaos."),
("Γ(1/4)",gamma(mpf(1)/4),"growth","The smooth factorial at 1/4. Proven algebraically independent of π and e^π."),
("Fibonacci reciprocal sum",nsum(lambda n:1/fib(n),[1,inf]),"lone","1/1 + 1/1 + 1/2 + 1/3 + 1/5 + … proven irrational with no closed formula."),
("π",+pi,"turn","The half turn of the circle. e^(iπ) = −1."),
("e",+e,"growth","The number whose growth curve equals its own slope."),
("Continued fraction constant",mpf("2.685452001065306445309714835481795693820"),"lone","The typical average step size in the continued fraction of a random number."),
("Lemniscate constant",gamma(mpf(1)/4)**2/(2*sqrt(2*pi)),"growth","Measures a figure-eight curve the way π measures a circle."),
("Second chaos constant",mpf("2.502907875095892822283902873218"),"lone","How fast the widths shrink in the doubling patterns before chaos."),
("Tower of 3^(1/3)",tower(mpf(3)**(mpf(1)/3)),"tower","The endless tower of 1.44225 settles here instead of on 3."),
("√5",sqrt(5),"poly","Lives inside phi = (1 + √5) ÷ 2."),
("Tower of √2",tower(sqrt(2)),"tower","The endless tower of √2 settles on 2."),
("Tower of 3^(1/3) three levels tall",(mpf(3)**(mpf(1)/3))**((mpf(3)**(mpf(1)/3))**(mpf(3)**(mpf(1)/3))),"tower","The peak value among towers of n^(1/n) that are n levels tall."),
("e^gamma",exp(g),"near","Sits beside 1/omega = 1.7632 because gamma sits beside omega."),
("√π",sqrt(pi),"growth","The factorial of −1/2 and the area under the bell curve."),
("1/omega",1/O,"near","Equals e^omega exactly. Also where e^(−x) × ln x peaks."),
("1/gamma",1/g,"near","Sits just 0.0004 above √3."),
("√3",sqrt(3),"poly","Lives inside the hexagon arrows 1/2 ± i√3/2."),
("e − 1",e-1,"near","Sits 0.0142 below 1/gamma."),
("zeta(2)",zeta(2),"primes","1 + 1/4 + 1/9 + … = π² ÷ 6."),
("phi",phi,"poly","The golden ratio. phi = 2cos(π/5) and phi² = phi + 1."),
("ln 3 ÷ ln 2",log(3)/log(2),"rules","How close powers of 2 and 3 can get depends on fractions near this number which limits hidden Collatz loops."),
("Tower at the ceiling after 200000 levels",mpf("2.71825464657404389855084983176"),"tower","The tower of e^(1/e) creeps toward e and still sits below e after 200000 levels."),
("Tower ceiling e^(1/e)",exp(1/e),"tower","The largest base whose endless tower settles. That tower creeps toward e."),
("1 + 2 × E1(1)",1+2*e1(1),"near","Sits 0.0059 below the tower ceiling e^(1/e)."),
("√2",sqrt(2),"poly","The diagonal of a unit square."),
("zeta(3)",zeta(3),"lone","1 + 1/8 + 1/27 + … proven irrational with no formula tying it to π."),
("Averaging meeting point of 1 and √2",agm(1,sqrt(2)),"growth","Repeatedly taking the ordinary average and the square root of the product of 1 and √2 meets here."),
("gamma × e^gamma",g*exp(g),"near","Lands 2.8 percent above the value 1 that defines omega."),
("Catalan constant",+catalan,"lone","1 − 1/9 + 1/25 − 1/49 + … and the imaginary part of the polylogarithm of order 2 at i."),
("Coin packing density",pi/sqrt(12),"space","Equal coins on a table cover this share of the surface."),
("Averaging constant",1/agm(1,sqrt(2)),"growth","The lemniscate constant divided by π."),
("π ÷ 4",pi/4,"turn","1 − 1/3 + 1/5 − 1/7 + …"),
("Orange stacking density",pi/sqrt(18),"space","Stacked oranges fill this share of space which was proven best in 1998."),
("ln 2",log(2),"growth","1 − 1/2 + 1/3 − 1/4 + …"),
("1/phi",1/phi,"poly","phi − 1 and the ratio of smaller to larger Fibonacci neighbors."),
("6 ÷ π²",6/pi**2,"primes","The chance two random whole numbers share no prime factor."),
("Gompertz constant",e*e1(1),"growth","e × E1(1) which appears in growth curves and the lifetimes of things that wear out faster with age."),
("Polylog of order 2 at 1/2",polylog(2,mpf(1)/2),"growth","π²/12 − (ln 2)²/2."),
("1/√3",1/sqrt(3),"near","Sits only 0.000135 above gamma."),
("gamma",+g,"lone","The leftover from 1 + 1/2 + … + 1/n minus ln n. No closed tie known."),
("omega",+O,"tower","Where e^x meets 1/x and where the endless tower of 1/e settles."),
("One-half",mpf(1)/2,"primes","The line where every known zeta zero sits and the exponent of the square root."),
("Area under arctan from 0 to 1",pi/4-log(2)/2,"turn","π/4 − (ln 2)/2."),
("Real part of the tower of i",ti.real,"tower","The endless tower of i spirals into 0.438283 + 0.360592i."),
("2 × E1(1)",2*e1(1),"near","Twice the positive area under e^(−x) × ln x from 1 to infinity. Sits 0.0000567 below the arctan area."),
("1/e",1/e,"growth","The base whose endless tower settles on omega."),
("Imaginary part of the tower of i",ti.imag,"tower","The sideways part of the point the tower of i spirals into."),
("The 1/4 ceiling",mpf(1)/4,"poly","x(1 − x) = c has real answers only while c stays at or below 1/4."),
("Eight-dimensional packing density",pi**4/384,"space","Proven best in 2016."),
("E1(1)",e1(1),"growth","The positive area under e^(−x) × ln x from 1 to infinity."),
("i^i",exp(-pi/2),"turn","A real number made from two imaginary pieces."),
("Peak of e^(−x) × ln x",exp(-1/O)*log(1/O),"near","The curve peaks at x = 1/omega with this height."),
("Tower floor base e^(−e)",exp(-e),"tower","The smallest base whose endless tower still settles."),
("Gap between gamma and omega",g-O,"near","gamma − omega."),
("24-dimensional packing density",pi**12/factorial(12),"space","Proven best in 2016."),
("Gap between the arctan area and 2 × E1(1)",pi/4-log(2)/2-2*e1(1),"near","About 1 part in 7700."),
("Zero",mpf(0),"poly","The dividing line between positive and negative."),
("Sum of all whole numbers through zeta",zeta(-1),"primes","1 + 2 + 3 + … has no ordinary sum but the zeta function assigns it −1/12 by stretching its formula past where the sum works."),
("zeta(0)",zeta(0),"primes","1 + 1 + 1 + … gets the value −1/2 the same stretched way."),
("Total signed area under e^(−x) × ln x",-g,"growth","Equals minus gamma."),
("ln omega",log(O),"tower","Equals −omega exactly."),
("Other answer of x² = x + 1",-1/phi,"poly","The partner of phi which makes Fibonacci numbers whole."),
("Slope of zeta at 0",zeta(0,derivative=1),"primes","Equals −ln(2π)/2."),
("e^(iπ)",mpf(-1),"turn","A half turn lands on −1."),
("First trivial zeta zero",mpf(-2),"primes","The zeta function equals zero at every negative even number."),
]
out=[]
SP={"Collatz check bound":"3 × 10^20","Sum of all whole numbers through zeta":"−0.0833333333 (−1/12)","Middle of row 100 of Pascal's triangle":"100891344545564193334812497256"}
for n,v,gp,t in C:
    v=mpf(v)
    if n in SP: s=SP[n]
    elif v==int(v) and abs(v)<1e30: s=str(int(v))
    elif abs(v)>1e15: s=mp.nstr(v,32)
    elif abs(v)>=100: s=mp.nstr(v,10).rstrip('0').rstrip('.')
    else: s=mp.nstr(v,10)
    s=s.replace('-','−')
    out.append([n,float(v),s,gp,t])
out.sort(key=lambda r:-r[1])
json.dump(out,open('data.json','w'),ensure_ascii=False)
print(len(out))
for r in out: print(r[2],'|',r[0])
