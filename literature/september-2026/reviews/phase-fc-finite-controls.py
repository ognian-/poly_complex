"""Small exact mechanism controls; no analytic/categorical theorem certification."""
from fractions import Fraction as Q
from itertools import product
import json

def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))

def tr(a):
    return tuple(zip(*a))

def main():
    sign = lambda n: (-1)**(n%2)
    g = tuple(product((0,1),repeat=2))
    add = lambda x,y: ((x[0]+y[0])%2,(x[1]+y[1])%2)
    mu = lambda x: sign(x[0]*x[1])
    j = lambda x,y: sign(x[1]*y[0])
    swap = lambda x: (x[1],x[0])
    pairs=triples=0
    for x,y in product(g,repeat=2):
        assert mu(x)*mu(y)*mu(add(x,y)) == j(x,y)*j(swap(x),swap(y))
        pairs+=1
    for x,y,z in product(g,repeat=3):
        assert j(x,y)*j(add(x,y),z) == j(y,z)*j(x,add(y,z))
        triples+=1
    assert all(mu(swap(x))==mu(x) for x in g)
    assert mu((1,1))==-1
    # Trivial quadratic function on C2: nonzero Gauss sum, degenerate pairing.
    quadratic=(1,1)
    polarization=tuple(tuple(quadratic[(x+y)%2]*quadratic[x]*quadratic[y] for y in range(2)) for x in range(2))
    assert sum(quadratic)==2 and polarization==((1,1),(1,1))
    # The printed sporadic bound excludes its own first table entry.
    bound=3/(1-Q(1,2))-Q(1,3)
    assert bound==Q(17,3)<7
    # Complementary traces reconstruct separated products and sums, not general fields.
    face_cases=0
    for y,t in product((Q(0),Q(1,2),Q(2)),(Q(0),Q(1),Q(3))):
        f=lambda y,t:(y+1)*(t+2)
        s=lambda y,t:y*y+2+t*t
        assert f(y,t)==f(y,0)*f(0,t)/f(0,0)
        assert s(y,t)==s(y,0)+s(0,t)-s(0,0)
        face_cases+=1
    h=lambda y,t:y*t
    assert h(Q(0),Q(1))==h(Q(1),Q(0))==0 and h(Q(1),Q(1))!=0
    # Formal finite characters: alias frequencies modulo the exact grid size.
    alias_cases=0
    for n in range(1,6):
        m=2*n+1
        retained=range(-n,n+1)
        assert len({k%m for k in retained})==m
        for freq in range(-3*m,3*m+1):
            assert sum(k%m==freq%m for k in retained)==1
            alias_cases+=1
        assert m%m==0 and m not in retained
    # Balanced common-positive factorization retains layer order and telescopes.
    ident=((1,0),(0,1));rot=((0,-1),(1,0));neg=((-1,0),(0,-1))
    p=((2,0),(0,3));balanced_cases=0
    for n in range(2,6):
        vs=[ident]+[ (rot,neg,ident)[k%3] for k in range(n)]
        ws=[mul(mul(vs[k],p),tr(vs[k-1])) for k in range(1,n+1)]
        for k in range(n-1):assert mul(ws[k],tr(ws[k]))==mul(tr(ws[k+1]),ws[k+1])
        value=ident;pn=ident
        for w in ws:value=mul(w,value);pn=mul(p,pn)
        assert value==mul(vs[n],pn)
        balanced_cases+=1
    singular=((1,0),(0,0));kernel_rot=((1,0),(0,-1))
    assert kernel_rot!=ident and mul(kernel_rot,singular)==singular
    # Cyclic symmetry alone permits a repeated skew block, removed by transpose.
    skew=((0,1),(-1,0))
    assert skew!=tr(skew)
    print(json.dumps({
      "schema":"SeptemberExactFiniteControls-v1","phase":"PhaseFC",
      "coherence_pairs":pairs,"tensorator_triples":triples,
      "separated_face_cases":face_cases,"alias_residue_cases":alias_cases,
      "balanced_factorization_cases":balanced_cases,
      "degenerate_nonzero_gauss_sum":2,"printed_sporadic_bound":"17/3<7",
      "singular_terminal_nonuniqueness":"PASS","one_symmetry_hostile":"PASS",
      "authority":"exact-bounded-computation","source_theorems_verified":False,
      "native_checker_calls":0,"automatic_promotions":0
    },indent=2))

if __name__=="__main__":main()
