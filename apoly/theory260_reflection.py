"""Actual finite cochain arrow reflection and its natural double-cone comparison.

This is the elementary A2 derived reflection, not arbitrary poset-cut mutation.
Convention: Cone(f)^n = Y^n + X^(n+1), d(y,x)=(dy+fx,-dx).
"""
from dataclasses import dataclass
from theory258_constructors import (Matrix,Q,fields,integer,matrix,zero,identity,
    require,GuardError)

def block(rs,cs,entries):
    parts=[[entries.get((i,j),zero(r,c)) for j,c in enumerate(cs)] for i,r in enumerate(rs)]
    assert all((v.rows,v.cols)==(rs[i],cs[j]) for i,row in enumerate(parts) for j,v in enumerate(row))
    return Matrix(sum(rs),sum(cs),tuple(tuple(v for b in row for v in b.data[k])
        for i,row in enumerate(parts) for k in range(rs[i])))

@dataclass
class Complex:
    ranks:dict
    ds:dict
    def rank(self,n):return self.ranks.get(n,0)
    def d(self,n):return self.ds.get(n,zero(self.rank(n+1),self.rank(n)))
    def degrees(self):return range(min(self.ranks,default=0)-2,max(self.ranks,default=0)+3)
    def check(self):
        for n in self.degrees():
            assert self.d(n+1)*self.d(n)==zero(self.rank(n+2),self.rank(n))
        return self
    def encode(self):
        return {'coefficient':'Q','ranks':{str(n):v for n,v in sorted(self.ranks.items())},
          'differentials':{str(n):self.d(n).encoded() for n in self.ranks if self.rank(n+1)}}

def complex_input(p,*,degree_bound=32,rank_bound=32,total_rank_bound=256):
    fields(p,'coefficient ranks differentials');require(p['coefficient']=='Q','exact Q cochains required')
    require(type(p['ranks']) is dict and type(p['differentials']) is dict,'degree-indexed dictionaries required')
    require(all(type(k) is str and str(int(k))==k for k in p['ranks']),'canonical integer degree keys required')
    ranks={int(k):integer(v) for k,v in p['ranks'].items()}
    require(all(-degree_bound<=k<=degree_bound and 0<=v<=rank_bound for k,v in ranks.items())
            and sum(ranks.values())<=total_rank_bound,'finite degree/rank budget')
    require(all(k in p['ranks'] for k in p['differentials']),'differential requires a named source degree')
    ds={int(k):matrix(v,ranks.get(int(k)+1,0),ranks[int(k)]) for k,v in p['differentials'].items()}
    c=Complex(ranks,ds)
    for n in c.degrees():require(c.d(n+1)*c.d(n)==zero(c.rank(n+2),c.rank(n)),'d squared is nonzero')
    return c

@dataclass
class Arrow:
    X:Complex
    Y:Complex
    fs:dict
    def f(self,n):return self.fs.get(n,zero(self.Y.rank(n),self.X.rank(n)))
    def degrees(self):return sorted(set(self.X.degrees())|set(self.Y.degrees()))
    def check(self):
        self.X.check();self.Y.check()
        for n in self.degrees():assert self.Y.d(n)*self.f(n)==self.f(n+1)*self.X.d(n)
        return self
    def encode(self):
        return {'source':self.X.encode(),'target':self.Y.encode(),
          'map':{str(n):self.f(n).encoded() for n in self.degrees() if self.X.rank(n) or self.Y.rank(n)}}

def arrow_input(p,*,degree_bound=32,rank_bound=32,total_rank_bound=256):
    fields(p,'source target map')
    bounds=dict(degree_bound=degree_bound,rank_bound=rank_bound,total_rank_bound=total_rank_bound)
    x,y=complex_input(p['source'],**bounds),complex_input(p['target'],**bounds)
    require(type(p['map']) is dict,'map dictionary required')
    require(all(type(k) is str and str(int(k))==k and -degree_bound<=int(k)<=degree_bound for k in p['map']),'canonical bounded map degrees required')
    a=Arrow(x,y,{int(k):matrix(v,y.rank(int(k)),x.rank(int(k))) for k,v in p['map'].items()})
    for n in a.degrees():require(y.d(n)*a.f(n)==a.f(n+1)*x.d(n),'supplied map is not a cochain map')
    return a

def cone(a):
    x,y=a.X,a.Y
    ns=set(y.ranks)|{n-1 for n in x.ranks}
    ranks={n:y.rank(n)+x.rank(n+1) for n in ns}
    ds={n:block([y.rank(n+1),x.rank(n+2)],[y.rank(n),x.rank(n+1)],
       {(0,0):y.d(n),(0,1):a.f(n+1),(1,1):-x.d(n+1)}) for n in ns}
    return Complex(ranks,ds).check()

def shift(c,k):
    sign=-1 if k%2 else 1
    return Complex({n-k:v for n,v in c.ranks.items()},
       {n-k:(d if sign==1 else -d) for n,d in c.ds.items()}).check()

def reflect(a):
    c=cone(a)
    return Arrow(a.Y,c,{n:block([a.Y.rank(n),a.X.rank(n+1)],[a.Y.rank(n)],
           {(0,0):identity(a.Y.rank(n))}) for n in c.ranks}).check()

def unreflect(g):
    c=shift(cone(g),-1)
    return Arrow(c,g.X,{n:block([g.X.rank(n)],[g.Y.rank(n-1),g.X.rank(n)],
           {(0,1):-identity(g.X.rank(n))}) for n in c.ranks}).check()

def roundtrip(a):
    """T S(a), with canonical strict arrow unit and underlying SDR."""
    b=unreflect(reflect(a));x,y=a.X,a.Y
    j={};r={};h={}
    for n in b.degrees():
        j[n]=block([y.rank(n-1),x.rank(n),y.rank(n)],[x.rank(n)],
                    {(1,0):identity(x.rank(n)),(2,0):-a.f(n)})
        r[n]=block([x.rank(n)],[y.rank(n-1),x.rank(n),y.rank(n)],{(0,1):identity(x.rank(n))})
        h[n]=block([y.rank(n-2),x.rank(n-1),y.rank(n-1)],
                    [y.rank(n-1),x.rank(n),y.rank(n)],{(2,0):-identity(y.rank(n-1))})
    for n in b.degrees():
        assert r[n]*j[n]==identity(x.rank(n))
        assert b.f(n)*j[n]==a.f(n)
        if n+1 in j:
            assert b.X.d(n)*j[n]==j[n+1]*x.d(n)
            assert x.d(n)*r[n]==r[n+1]*b.X.d(n)
            assert b.X.d(n-1)*h[n]+h[n+1]*b.X.d(n)==identity(b.X.rank(n))+-j[n]*r[n]
    return b,j,r,h

def other_roundtrip(g):
    """S T(g) -> g with strict arrow comparison and target SDR."""
    b=reflect(unreflect(g));y,z=g.X,g.Y
    j={};r={};h={}
    for n in b.degrees():
        j[n]=block([y.rank(n),z.rank(n),y.rank(n+1)],[z.rank(n)],{(1,0):identity(z.rank(n))})
        r[n]=block([z.rank(n)],[y.rank(n),z.rank(n),y.rank(n+1)],{(0,0):g.f(n),(0,1):identity(z.rank(n))})
        h[n]=block([y.rank(n-1),z.rank(n-1),y.rank(n)],
           [y.rank(n),z.rank(n),y.rank(n+1)],{(2,0):-identity(y.rank(n))})
    for n in b.degrees():
        assert r[n]*j[n]==identity(z.rank(n))
        assert r[n]*b.f(n)==g.f(n)
        if n+1 in j:
            assert b.Y.d(n)*j[n]==j[n+1]*z.d(n)
            assert z.d(n)*r[n]==r[n+1]*b.Y.d(n)
            assert b.Y.d(n-1)*h[n]+h[n+1]*b.Y.d(n)==identity(b.Y.rank(n))+-j[n]*r[n]
    return b,j,r,h

def encode_maps(d):return {str(n):a.encoded() for n,a in sorted(d.items())}

def construct(payload):
    try:
        a=arrow_input(payload);b,j,r,h=roundtrip(a);c,j2,r2,h2=other_roundtrip(a)
        return {'status':'constructed','receiver':'elementary A2 cochain reflection',
          'reflected_arrow':reflect(a).encode(),'inverse_reflected_arrow':unreflect(a).encode(),
          'TS_arrow':b.encode(),'ST_arrow':c.encode(),
          'TS_comparison':{'inclusion':encode_maps(j),'retraction':encode_maps(r),'homotopy':encode_maps(h)},
          'ST_comparison':{'inclusion':encode_maps(j2),'retraction':encode_maps(r2),'homotopy':encode_maps(h2)},
          'identities':['rj=1','dh+hd=1-jr','strict arrow unit X→TS(X)','strict arrow counit ST(Y)→Y'],
          'scope':'finite exact Q cochain arrows; natural objectwise homotopy equivalences, not strict inverse arrows',
          'not_claimed':['general admissible-poset cut','geometric realization','automatic atlas binding'],
          'automatic_promotions':0}
    except (GuardError,ValueError,TypeError,KeyError) as e:
        return {'status':'rejected','reason':str(e),'automatic_promotions':0}
