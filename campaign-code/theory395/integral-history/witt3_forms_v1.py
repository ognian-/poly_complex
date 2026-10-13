from pathlib import Path
import json
from sage.all import PolynomialRing,ZZ,matrix,vector,GF
D=Path(__file__).parent
# Real length3Witt operations; retain integral universal polynomials before reduction.
s=Path('campaign-code/theory394/integral-history/witt3_v1.py').read_text();ns={};exec(s[s.index('U=PolynomialRing'):s.index('basis=[]')],dict(ns,PolynomialRing=PolynomialRing,ZZ=ZZ,GF=GF))if False else None
ns={'PolynomialRing':PolynomialRing,'ZZ':ZZ,'GF':GF};exec(s[s.index('U=PolynomialRing'):s.index('basis=[]')],ns)
R,e,a,add,mul,scalar,zero,one=[ns[k]for k in['R','e','a','add','mul','scalar','zero','one']]
t=(e,R.zero(),R.zero());v=(R.zero(),e,R.zero());w=(R.zero(),R.zero(),e);u=(R.zero(),R.zero(),e**3)
def power(x,n):
 z=one
 for _ in range(n):z=mul(z,x)
 return z
basis=[power(t,i)for i in range(10)]+[mul(power(t,i),v)for i in range(5)]+[mul(power(t,i),w)for i in range(3)]+[mul(power(t,i),u)for i in range(2)]
mods=[8]*3+[4]*2+[2]*5+[4]*2+[2]*3+[2]*3+[2]*2
assert len(basis)==20 and sum(q.bit_length()-1 for q in mods)==30
for z,q in zip(basis,mods):assert scalar(z,q)==zero and scalar(z,q//2)!=zero
# Coefficient basis is triangular in the Witt coordinates at e weights: cardinality8^3*4^4*2^13 per F4 basis = 2^60.
A=PolynomialRing(ZZ,'t,v,w,u');tt,vv,ww,uu=A.gens();mons=[tt**i for i in range(10)]+[tt**i*vv for i in range(5)]+[tt**i*ww for i in range(3)]+[tt**i*uu for i in range(2)]
rels=[tt**10,2*tt**5,4*tt**3,tt**5*vv,2*tt**2*vv,4*vv,tt**3*ww,2*ww,tt**2*uu,2*uu,vv**2-4*tt,vv*ww,vv*uu,ww**2,ww*uu,uu**2]
def normal(poly):
 out=vector(ZZ,20)
 for ex,c in poly.dict().items():
  it,j,k,l=ex
  if j>=2:
   if j==2 and k==l==0:it+=1;c*=4;j=0
   else:continue
  if k+l+j>1:continue
  if j and it<5:idx=10+it
  elif k and it<3:idx=15+it
  elif l and it<2:idx=18+it
  elif j+k+l==0 and it<10:idx=it
  else:continue
  out[idx]+=c
 return vector(ZZ,[int(x)%q for x,q in zip(out,mods)])
def val(vec):
 z=zero
 for c,b in zip(vec,basis):z=add(z,scalar(b,int(c)))
 return z
checks=0
for i,x in enumerate(mons):
 for j,y in enumerate(mons):assert val(normal(x*y))==mul(basis[i],basis[j]);checks+=1
for r in rels:assert val(normal(r))==zero
# Universal relative Kahler moduleOmega on this actual finite ring: four drgenerators, all d(relation), Rmultiples, coefficientmoduli.
N=80;relations=[]
for q in range(4):
 for i,m in enumerate(mods):z=vector(ZZ,N);z[q*20+i]=m;relations.append(z)
for r in rels:
 for b in mons:
  row=vector(ZZ,N)
  for q,x in enumerate(A.gens()):row[q*20:(q+1)*20]=normal(b*r.derivative(x))
  relations.append(row)
L=matrix(ZZ,relations).transpose();S,U,V=L.smith_form();kahler=[abs(int(x))for x in S.diagonal()if abs(x)>1]
# Actual Witt projectionformula demands vdv=2dt, whose failureinuniversalKahlerpresentationis measured exactly.
rel=vector(ZZ,N);rel[20+10]=1;rel[0]=-2;rr=U*rel;obstruction=[i for i in range(N)if rr[i]%S[i,i]];assert obstruction
# Additional forced relations vdt=2t dv and vdv=2dt, plus V² data not vanishingcoefficient generators.
wr=[]
z=vector(ZZ,N);z[10]=1;z[20+1]=-2;wr.append(z)
z=vector(ZZ,N);z[20+10]=1;z[0]=-2;wr.append(z)
for z in wr:assert z
out=dict(schema='Theory395Witt3UniversalKahlerBoundary-v1',test=48,coefficient_presentation='W3(F4)[t,v,w,u]/relations; t=[e],v=V([e]),w=V²(e),u=V²(e³)',relations=list(map(str,rels)),additive_monomials=list(map(str,mons)),additive_orders=mods,coefficient_checks=checks,coefficient_cardinality='2^60; exact original W3(F4[e]/e10)',relative_Kahler_generators=['dt','dv','dw','du'],relative_Kahler_smith_per_Z8_constant_basis=kahler,universal_property='The coefficient presentation is surjective by successive Witt-coordinate weights and its additive size equals|R|³. Hence it is isomorphic to actual W3(R). Differentiating its displayed ideal and taking all Rmultiples gives the universal relative Kahler module by the standard derivation universal property; both independent constant-basis copies retained.',new_Witt_relations=['v*dv=2*dt','v*dt=2*t*dv'],derivation='Projectionformula v dv=V([e]F(dv))=V([e]d[e])=V(F(dt))=2dt. Also vdt=V([e]^2d[e])=(2/3)dV([e]^3)=(2/3)d(tv), so vdt=2t dv. Here3isunit; all equalitiesareatcorrectWittlength.',naive_Kahler_hostile={'vdv_minus_2dt_nonzero':True,'smith_coordinates_failing':obstruction},guard='This supplies the full coefficient presentation, universal ordinary Kahler module and two necessary genuinelylength3Wittformrelations. It does NOT establish initiality of the quotient as a Wittcomplex: V²,dV² projectionrelations and higherform relations must still be completed. Source smoothproperNygaardhypotheses are not met by nonreducedR.',next='Use this actual finite presentation to impose all V²,dV² Wittprojection identities, verify F/V/restriction, then construct an eligible prismatic derived comparison; do not label I_i dI_j asNygaard.',automatic_promotions=0)
(D/'witt3-forms-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('W3basis',len(basis),'checks',checks,'kahler',kahler,'obstruction',obstruction)
