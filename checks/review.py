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
    if i==1: assert P.is_irreducible and not P.is_cyclotomic and P.LC()==1 and abs(P.TC())==1
    y=s.Symbol('y')
    Q=s.Poly(s.resultant(P.as_expr(),x**i-y,x),y).monic()
    D=abs(int(Q.discriminant()))
    assert D and Q.degree()==P.degree()
    return Q,D
@cache
def source(name):
    """Convert a reciprocal input to its trace polynomial by the Dickson recurrence."""
    coeff=inputs[name]
    if coeff!=coeff[::-1]: return poly(coeff)
    m=(len(coeff)-1)//2
    a,b=s.Poly(2,x),s.Poly(x,x)
    out=s.Poly(coeff[m],x)
    for c in coeff[m+1:]:
        out+=b*c
        a,b=b,b*s.Poly(x,x)-a
    return out

def same_count(name,a,b,p,g,k):
    # Keep the original modulus fixed and union all qualifying factors by lcm.
    H=source(name).set_modulus(p)
    X=s.Poly(x,x,modulus=p)
    one=X**0
    def power(A,n):
        result=one
        while n:
            if n&1: result=(result*A).rem(H)
            n//=2
            if n: A=(A*A).rem(H)
        return result
    def phi(i):
        if k==1: return power(X,i)
        S,T=one*2,X
        for _ in range(i): S,T=T,(T*X-S).rem(H)
        return S
    U,V=phi(a),phi(b)
    assert H.gcd(H.diff()).degree()==0
    common=one
    for j in range(g):
        if j: V=power(V,p)
        common=common.lcm(H.gcd(U-V))
    return common.degree()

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
        else:
            g=A.set_modulus(p).gcd(B.set_modulus(p)).degree()
            assert g==k*len(e) and d==0
            assert f==same_count(name,a,b,p,g//k,k)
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
paths={(r['name'],tuple(r['path'])) for r in rows('scores')}
assert len(paths)==27
assert set(tab)=={(name,I) for name,path in paths for j in range(2,len(path)+1)
                  for I in itertools.combinations(sorted(path),j)}
assert sum(len(c) for c in edges.values())==1456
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
# Direct comparison of the two index-six constructions.
y=s.Symbol('y')
def powered(i):
    return s.Poly(s.resultant(x**3-x-1,x**i-y,x),y).monic().as_expr().subs(y,x)
def tensor(i,j):
    return s.resultant(powered(i),s.expand(x**3*powered(j).subs(x,y/x)),x)
assert abs(s.resultant(tensor(1,6),tensor(2,3),y))==370895092880611737600
assert abs(s.resultant(powered(1)*powered(6),powered(2)*powered(3),x))==5832000
print('Index-six comparison passed')

# Independently bracket the profile root by rational atanh-series bounds.
def root_sign(c):
    z = 1/(2*c+1)
    terms = 40
    lower = c-1+2*c*sum(z**j/j for j in range(1,2*terms,2))
    upper = lower + 2*c*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    if upper < 0: return -1
    if lower > 0: return 1
    raise ArithmeticError("Root enclosure inconclusive")
assert root_sign(Fraction("0.46594127238499288550")) == -1
assert root_sign(Fraction("0.46594127238499288551")) == 1

# Verify the unequal-fibre example from the powers of its degree-four input.
P1=x**4-4*x**2+1
assert s.Poly(P1,x).is_irreducible
P2=x**2-4*x+1
P4=x**2-14*x+1
for i,P in [(2,P2),(4,P4)]:
    assert s.resultant(P1,y-x**i,x)==s.expand(P.subs(x,y)**2)
assert [abs(s.discriminant(H,x)) for H in (P1*P2,P2*P4,P2)]==[276480000,23040000,12]
assert 17280000 <= 2**4*1440000*12
print('Rational profile bracket and unequal-fibre example passed')
