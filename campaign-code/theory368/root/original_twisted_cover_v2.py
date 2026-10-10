"""Actual original rank-one local system, signed cover and derived field ranks."""
from literal_cover_transfer_v1 import *

def sign(c):return(-1)**(c[0][0]//3)
def db(c):
    v,I=c;out=Counter()
    for j,a in enumerate(I):
        J=I[:j]+I[j+1:];w=list(v);w[a]=(w[a]+1)%3
        s=(-1)**j;t=-1 if a==0 and v[a]==2 else 1
        out[(tuple(w),J)]+=s*t;out[(v,J)]-=s
    return {a:n for a,n in out.items()if n}
def Ps(c):return{P(c):sign(c)}
def Ts(c):return{a:sign(a)for a in T(c)}
def rank_mod(matrix,p):
    # Independent column elimination on sparse actual boundary vectors.
    pivots={}
    for col in matrix:
        v={a:n%p for a,n in col.items()if n%p}
        while v:
            k=min(v)
            if k not in pivots:
                inv=pow(v[k],-1,p);pivots[k]={a:n*inv%p for a,n in v.items()};break
            m=v[k]
            for a,n in pivots[k].items():
                z=(v.get(a,0)-m*n)%p
                if z:v[a]=z
                else:v.pop(a,None)
    return len(pivots)
def main():
    goal=D/'original-twist-independent-goal-v1.json';assert json.load(open(goal))['before_code']
    checks=Counter();domain={d:list(cells(3,d))for d in range(4)}
    for d in range(4):
        for c in domain[d]:
            assert apply(Ps,Ts(c))=={c:16};checks['PT_signed']+=1
            actual=Counter()
            for a,n in Ts(c).items():
                for b,m in boundary(6,a).items():actual[b]+=n*m
            assert {a:n for a,n in actual.items()if n}==apply(Ts,db(c));checks['dT_signed']+=1
            assert apply(db,db(c))=={};checks['d_squared']+=1
        for c in cells(6,d):
            decksum=Counter()
            for a in DECK:decksum[deck(c,a)]+=(-1)**a[0]
            assert apply(Ts,Ps(c))==dict(decksum);checks['TP_character']+=1
            assert apply(Ps,boundary(6,c))==apply(db,Ps(c));checks['dP_signed']+=1
    rows=[]
    for p in (2,3):
        ranks=[0]+[rank_mod([db(c)for c in domain[d]],p)for d in range(1,4)]+[0]
        betti=[len(domain[d])-ranks[d]-ranks[d+1]for d in range(4)]
        assert betti==([1,4,6,84]if p==2 else[0,0,0,81])
        rows.append(dict(prime=p,boundary_ranks=ranks[1:4],derived_homology_ranks=betti))
    r=dict(schema='Theory368OriginalIntegralTwistedCover-v2',status='PASS',automatic_promotions=0,
           goal=pin(goal),code=pin(Path(__file__).resolve()),necessary_cover_code=pin(D/'literal_cover_transfer_v1.py'),
           checks=dict(checks),coefficient='Z',local_system={'axis0':-1,'axis1':1,'axis2':1,'axis3':1},
           exact_field_rows=rows,integral_homology_authority='writtenproductlocal-system and truncatedpair proof',
           integral_homology=['Z/2','(Z/2)^3','(Z/2)^3','Z^81'],native_checker_calls=0,broader_parent_closed=False)
    with(D/'original-twisted-cover-receipt-v2.json').open('x')as f:json.dump(r,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS literal signedcover identities and actual derivedfieldranks',rows)
if __name__=='__main__':main()
