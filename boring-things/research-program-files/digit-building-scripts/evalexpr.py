# Exact evaluator for expressions with + − × ÷ ^ ! and parentheses.
from fractions import Fraction as Fr
import math,re
def tokens(s):
    s=s.replace('−','-').replace('×','*').replace('÷','/')
    return re.findall(r'\d+|[-+*/^()!]',s)
class P:
    def __init__(s,t): s.t=t;s.i=0
    def peek(s): return s.t[s.i] if s.i<len(s.t) else None
    def eat(s): s.i+=1;return s.t[s.i-1]
    def expr(s):
        v=s.term()
        while s.peek() in ('+','-'):
            op=s.eat();w=s.term();v=v+w if op=='+' else v-w
        return v
    def term(s):
        v=s.power()
        while s.peek() in ('*','/'):
            op=s.eat();w=s.power();v=v*w if op=='*' else v/w
        return v
    def power(s):
        b=s.post()
        if s.peek()=='^':
            s.eat();e=s.power()
            if e.denominator==1: return b**int(e)
            n=e.denominator
            rn=round(b.numerator**(1/n));rd=round(b.denominator**(1/n))
            assert rn**n==b.numerator and rd**n==b.denominator
            return Fr(rn,rd)**e.numerator
        return b
    def post(s):
        v=s.atom()
        while s.peek()=='!':
            s.eat();assert v.denominator==1 and v>=0;v=Fr(math.factorial(int(v)))
        return v
    def atom(s):
        t=s.eat()
        if t=='(':
            v=s.expr();assert s.eat()==')';return v
        return Fr(int(t))
def evaluate(e):
    p=P(tokens(e));v=p.expr();assert p.i==len(p.t);return v
def digits_used(e): return sorted(re.findall(r'\d',e))
