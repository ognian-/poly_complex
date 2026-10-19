"""Independent Kummer and literal cycle-dictionary review, not admission."""
from pathlib import Path
from itertools import product
import hashlib,json
from sage.all import QQ,PolynomialRing,CyclotomicField,sage_eval

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
path='campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json'
raw=(ROOT/path).read_bytes();data=json.loads(raw)
K=CyclotomicField(8,'z');z=K.gen();ii=z**2;omega=z+z**3
R=PolynomialRing(K,'ell');ell=R.gen();F=R.fraction_field()
par={k:F(sage_eval(v,locals={'ell':ell})) for k,v in data['parameters'].items()}
u,ut,L=par['u'],par['target_u'],par['lambda2']
D=ell**2-3;A=ell**2+12*ell+9;M=(ell-3)*(2*ell+3)
ds8=4/(u**2-1);dt8=4/(ut**2-1)
assert ds8==-D**4/(4*(ell+1)**3*M)
assert dt8==-A**4/(4*(ell+1)*M**3)
assert dt8==L**4*ds8**3*((ell+1)/D)**8
assert ds8.numerator().valuation(ell-3)-ds8.denominator().valuation(ell-3)==-1
assert A.gcd(A.derivative())==1 and A.gcd(D*(ell+1)*M)==1
central=-1-omega
def ev(f):return f.numerator()(central)/f.denominator()(central)
assert z*(omega-2)*(1+ii)*ev(F((ell+1)/D))==1
assert ev(u)==ev(ut)==0

# Independent enumeration from d_t=z lambda d_s^3 (ell+1)/D.
retained=[(a,b,e) for a,b,e in product(range(4),range(4),range(2))
          if ii**b==(-1)**e*ii**(3*a)]
assert len(retained)==8
G=[(0,0,q,b,d,h) for b,d,q,h in product(range(8),repeat=4)
   if (2*(q+h)-b-d)%8==0]
assert len(G)==512
def shift(v,q=0,h=0,k=1):return tuple((k*a+(q if j==2 else h if j==5 else 0))%8 for j,a in enumerate(v))
def projector_seed(offset):
    out={}
    for g in G:
        for q,co in [(offset,QQ(1)/1024),(offset+2,-QQ(1)/1024)]:
            v=shift(g,q=q);out[v]=out.get(v,0)+co
    return out
E=projector_seed(0);RE=projector_seed(1)
recipes=[]
for p,q in [(1,0),(0,1)]:
    recipe={v:((q-p)*E.get(v,0)-(p+q)*RE.get(v,0))/16 for v in set(E)|set(RE)}
    recipe={v:co for v,co in recipe.items() if co}
    assert len(recipe)==2048 and all(co.denominator()==16384 for co in recipe.values())
    recipes.append(recipe)
def transform(recipe,k,q,h):
    out={}
    for v,co in recipe.items():
        w=shift(v,q=q,h=h,k=k);out[w]=out.get(w,0)+co
    return {v:co for v,co in out.items() if co}
chars={1:(1,1),3:(-1,1),5:(-1,-1),7:(1,-1)}
for j,recipe in enumerate(recipes):
    for a,b,e in retained:
        assert transform(recipe,1,-a,a)==recipe
    for k in (1,3,5,7):
        assert transform(recipe,k,0,-(k-1)//2)=={v:chars[k][j]*co for v,co in recipe.items()}
# A nominal independent target sheet fails the retained-component equation.
assert (0,1,0) not in retained
# An opposite quotient phase changes the actual map, by the Y/T^3 ratio.
S=PolynomialRing(K,names=('x','y','w','d','s'));x,y,w,d,s=S.gens()
T=d*y*w**2;Y=4*x*(w**4+d**2*x**2*y**2)*(2*x**4+(s+d**4)*y**4)
sig=S.hom([x,y,w,ii*d,s],S);wrong=S.hom([x,y,z*w,d,s],S)
assert wrong(Y)*sig(T)**3!=sig(Y)*wrong(T)**3

out=dict(schema='Theory438IndependentMovingCoverReview-v1',status='PASS',automatic_promotions=0,
 retained_component='d_t=zeta8 lambda d_s^3 (ell+1)/(ell^2-3)',
 primitive_valuation=-1,lambda_simple_zero_unramified=True,retained_group=[list(v) for v in retained],
 projected_terms_each=2048,deck_dictionary_checks=16,arithmetic_dictionary_checks=8,
 arithmetic_characters={str(k):list(v) for k,v in chars.items()},
 hostiles=['independent target deck is off retained component','opposite quotient phase changes Y/T^3'],
 pins=[dict(path=path,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())])
(HERE/'moving-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
