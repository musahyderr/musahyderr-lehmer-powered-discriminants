"""Exact replay of the fixed sample. Run from repository root with Python 3.11+."""
import json, math, itertools, collections
from fractions import Fraction
from pathlib import Path
from functools import cache
import sympy as s
if not __debug__: raise RuntimeError('Assertions required')
x=s.Symbol('x')
def rows(f):
    return [json.loads(line) for line in Path('data/'+f+'.jsonl').read_text().splitlines()]
def poly(a): return s.Poly.from_list(a[::-1],x,domain=s.ZZ)
inputs=json.loads(Path('data/inputs.json').read_text())
names={tuple(P):name for name,P in inputs.items()}
assert len(names)==len(inputs)==23
for p in (7,11):
    for u in range(1,p+1):
        a=Fraction(p*p*u**u,(u+1)**(u+1))
        z=(a-1)/(a+1)
        assert 0<z<1 and 74*sum(z**j/j for j in range(1,40,2))>4*p+2+Fraction(2*p,u)
@cache
def block(name,i):
    P=poly(inputs[name])
    if i==1: assert P.is_irreducible and P.LC()==1 and abs(P.TC())==1
    y=s.Symbol('y')
    Q=s.Poly(s.resultant(P.as_expr(),x**i-y,x),y).monic()
    D=abs(int(Q.discriminant()))
    assert D and Q.degree()==P.degree()
    return Q,D
edges={}
tot=collections.Counter()
for P,a,b,R,diag,cols in rows('edges'):
    name=names[tuple(P)]
    k=1+(P==P[::-1])
    A,da=block(name,a)
    B,db=block(name,b)
    assert abs(A.resultant(B))==R**k and R==math.prod(diag)>0
    assert len({c[0] for c in cols})==len(cols)
    assert R==math.prod(p**sum(e) for p,e,*_ in cols)
    for p,e,f,d,c in cols:
        assert s.isprime(p) and min(f,d,c)>=0 and sum(e)==f+d+c
        if a*b%p==0: assert d+c==0
        elif da*db%p==0: assert f+c==0
        else: assert d==0 and f<=len(e)
        tot.update(F=f,D=d,C=c)
    assert (name,a,b) not in edges
    edges[name,a,b]=cols
assert len(edges)==511 and tot==dict(F=4264,D=453,C=846)
print('18 rational tests, 511 full resultants, exponent totals',tot)
tab={}
for row in rows('sets'):
    name=row['name']
    I=tuple(row['I'])
    assert I==tuple(sorted(set(I))) and (name,I) not in tab
    P=inputs[name]
    k=1+(P==P[::-1])
    N=len(I)*(len(P)-1)
    D=math.prod(block(name,i)[1] for i in I)
    T=N**N
    F=H=Q=1
    for a,b in itertools.combinations(I,2):
        omit=any(a%g==b%g==0 and a//g in I and b//g in I for g in range(2,a+1))
        for p,e,f,d,c in edges[name,a,b]:
            F*=p**(f+c*omit)
            H*=p**d
            Q*=p**(c*(not omit))
    assert [F,H,Q]==row['parts'] and k==row['k'] and D==row['D']
    n=D*Q**(2*k)
    assert (n,T)==(row['num'],row['den'])
    assert row['gain']==(D<=T<n)
    tab[name,I]=(D>T,D<=T<n)
counts=collections.Counter()
for (name,I),(base,hit) in tab.items():
    if len(I)<3: continue
    sub=[tab[name,J] for m in range(2,len(I)) for J in itertools.combinations(I,m)]
    counts['base' if base else 'miss' if not hit else 'smaller residual' if any(h for b,h in sub) else 'smaller base' if any(b for b,h in sub) else 'first']+=1
assert len(tab)==3653 and counts=={'base':343,'miss':77,'smaller residual':2641,'smaller base':81}
print('3653 sets. Larger sets',counts)
seeds=[r for r in rows('scores') if r['old'] and len(r['I'])==2]
assert len(seeds)==15
for r in seeds:
    name=r['name']
    I=tuple(r['I'])
    assert tab[name,I]==(False,True) and len(r['sig'])>=2
    assert all(r['D']*p**(2*r['k']*e)<=r['T'] for p,e in r['sig'])
    assert math.prod(p**e for p,e in r['sig'])==r['parts'][2]
    assert (r['D'],r['T'],r['parts'],r['k'])==next(tuple(q[i] for i in ('D','den','parts','k')) for q in rows('sets') if q['name']==name and q['I']==list(I))
print('15 joint pairs passed')
