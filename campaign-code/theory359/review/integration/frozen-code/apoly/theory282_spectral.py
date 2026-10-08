"""Exact bounded matrix free-group moments; analytic proof is separate."""
from collections import defaultdict
from fractions import Fraction
import sympy as sp
from theory257_adjudication import ROOT,install,json_data,file_sha

def reduce_word(w):
    out=[]
    for a in w:
        if out and out[-1]==-a:out.pop()
        else:out.append(a)
    return tuple(out)

def add(a,b):
    r=defaultdict(int,a)
    for w,c in b.items():r[w]+=c
    return {w:c for w,c in r.items() if c}

def scale(a,c):return {w:v*c for w,v in a.items() if v*c}
def mul(a,b):
    r=defaultdict(int)
    for w,c in a.items():
        for v,d in b.items():r[reduce_word(w+v)]+=c*d
    return dict(r)
def mm(a,b):
    return [[add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]

def radial(n):
    d={0:1}
    for _ in range(n):
        e=defaultdict(int)
        for r,v in d.items():
            if r:e[r-1]+=v
            e[r+1]+=(4 if r==0 else 3)*v
        d=e
    return d.get(0,0)

def polynomial_moment(c,p):
    x=sp.Symbol('x');u=4-x
    M=sp.Matrix([[u*u,c*u],[c*u,u*u+c*c]])**p
    poly=sp.Poly(sp.expand(sp.trace(M)/2),x)
    return sum(Fraction(int(v.p),int(v.q))*radial(m[0]) for m,v in poly.terms())

def receiver(c,p):
    if type(c) is not int or not 1<=c<=4:raise ValueError('integer c=1..4 required, not bool')
    if type(p) is not int or not 0<=p<=4:raise ValueError('integer moment_order=0..4 required')
    v=polynomial_moment(c,p)
    return {'c':c,'moment_order':p,'moment':{'numerator':v.numerator,'denominator':v.denominator},
       'group':'F2','trace_normalization':'one-half matrix trace tensor canonical group trace',
       'source_record_binding':False,'analytic_limit_executed':False,'finite_cover_supplied':False}

def build():
    S={(i,):1 for i in (1,-1,2,-2)};L=add({():4},scale(S,-1));L2=mul(L,L)
    rows=[]
    # Independent free words are deliberately bounded; no exponential long walk census.
    for c in (1,2,3):
        D=[[L2,scale(L,c)],[scale(L,c),add(L2,{():c*c})]]
        P=[[{():1},{}],[{},{():1}]]
        for p in range(4):
            v=Fraction(P[0][0].get((),0)+P[1][1].get((),0),2)
            assert v==polynomial_moment(c,p)
            rows.append({'c':c,'p':p,'moment':str(v)})
            if p<3:P=mm(P,D)
    W={():1}
    for n in range(9):
        assert W.get((),0)==radial(n)
        if n<8:W=mul(W,S)
    assert radial(4)==28
    # Independently enumerate the abelianized fourth moment.
    from itertools import product
    steps=((1,0),(-1,0),(0,1),(0,-1))
    abelian=sum(all(sum(v[j] for v in path)==0 for j in (0,1)) for path in product(steps,repeat=4))
    assert abelian==36
    x,c,z,h=sp.symbols('x c z h',positive=True);u=4-x
    M=sp.Matrix([[u*u,c*u],[c*u,u*u+c*c]])
    assert sp.expand(M.det()-u**4)==0
    assert sp.simplify(sp.diff(-sp.log(h)-sp.log(1-h*h),h)-h/(1-h*h)*sp.diff(1/h+3*h,h))==0
    # K5 is a finite four-regular graph, intentionally not a large-girth limit.
    A=sp.ones(5)-sp.eye(5);G=4*sp.eye(5)-A;I=sp.eye(5)
    finite=[]
    for ci in (1,2,3):
        B=G.row_join(ci*I).col_join(sp.zeros(5).row_join(G));D=B.T*B
        cp=D.charpoly(z);pd=cp.all_coeffs()[-2]*(-1)**9
        assert D.rank()==9 and pd==ci**2*5**16
        finite.append({'c':ci,'rank':9,'pdet':str(pd)})
    hostile=0
    for ci,pi in [(True,1),(0,1),(5,1),(1,True),(1,-1),(1,5)]:
        try:receiver(ci,pi)
        except ValueError:hostile+=1
        else:raise AssertionError('guard accepted')
    install('theory282-spectral.json',json_data({'schema':'Theory282Spectral-v1','proof':{'path':'theory282-spectral.md','sha256':file_sha(ROOT/'theory282-spectral.md')},
      'exact_moments':rows,'radial_word_checks':9,'finite_checks':finite,'abelianization_control':[28,36],
      'symbolic_determinant_and_resolvent':True,'hostile_rejections':hostile,'automatic_promotions':0,
      'analytic_authority':'written proof, not executed by this companion','infinite_determinant':'729/64'}))
    print({'moments':len(rows),'finite_checks':len(finite),'hostile':hostile},flush=True)

if __name__=='__main__':build()
