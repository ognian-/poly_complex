"""Independent actual-polynomial and monomial-chart reconstruction."""
from sage.all import *
from pathlib import Path
from itertools import product
from fractions import Fraction
import json
R0=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
K=CyclotomicField(8,'z');z=K.gen();R=PolynomialRing(K,names=('x','y','w','d','s'));x,y,w,d,s=R.gens()
C=w**8-x**8-y**8-s*x**4*y**4
f=[d*y*w*w,2*x*x*(2*x**4+(s+d**4)*y**4),4*x*(w**4+d*d*x*x*y*y)*(2*x**4+(s+d**4)*y**4)]
G=[(b,d0,q,h) for b,d0,q,h in product(range(8),repeat=4) if (2*q+2*h-b-d0)%8==0]
S=[g for g in G if g[2]%2==0 and(g[1]-g[0])%4==0 and(g[3]-g[0])%2==0]
assert len(G)==512 and len(S)==128
for b,d0,q,h in S:
 eps=(-1)**(q//2);scale=z**(3*b)
 left={w:z**q*w};right={x:z**b*x,y:z**d0*y,w:z**h*w}
 assert C.subs(left)==C and C.subs(right)==C
 assert [v.subs(left) for v in f]==[eps*f[0],f[1],f[2]]
 assert [v.subs(right) for v in f]==[scale*eps*f[0],scale**2*f[1],scale**3*f[2]]
# Independent homogeneous actual-graph reconstruction from pinned coefficient data.
data=json.loads((R0/'campaign-code/theory418/root/octic/native-source-graph-output-v1.json').read_text())
par=json.loads((R0/'campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json').read_text())
Re=PolynomialRing(K,'ell');ell=Re.gen();Ke=Re.fraction_field();Ar=PolynomialRing(Ke,names=('T','X','Y','U','V','Z','lam'));T,X,Y,U,V,Z,lam=Ar.gens()
r=Ke(sage_eval(par['parameters']['r'],locals={'ell':ell}))
def hom(info,key):return sum(Ke(sage_eval(co,locals={'ell':ell}))*X**i*T**(2*(info['degree']-i)) for i,co in enumerate(info[key]))
xinfo,yinfo=data['x_map_homogenization'],data['y_multiplier_homogenization']
Nx,Dx=hom(xinfo,'numerator_coefficients'),hom(xinfo,'denominator_coefficients');Ny,Dy=hom(yinfo,'numerator_coefficients'),hom(yinfo,'denominator_coefficients')
Fx=(lam*lam*V+r*U*U)*Dx-U*U*Nx;Fy=lam**3*Z*T**3*Dy-U**3*Y*Ny;den=T*U*Dx*Dy
for b,d0,q,h in S:
 eps=(-1)**(q//2);scale=z**(3*b);m={T:eps*T,U:scale*eps*U,V:scale**2*V,Z:scale**3*Z}
 assert Fx.subs(m)==scale**2*Fx and Fy.subs(m)==scale**3*eps*Fy and den.subs(m)==scale*den
assert Fy.subs({T:-T}) not in [Fy,-Fy]
# Exact group ring collection, using addition (not overwrite) for all original terms.
def rep(v):return min(tuple((a+b)%8 for a,b in zip(v,h)) for h in S)
recipes=[]
for p,q in [(Fraction(1),Fraction(0)),(Fraction(8),Fraction(0)),(Fraction(1,2),Fraction(3,5))]:
 accum={}
 for g in G:
  for shift,num in [(0,q-p),(2,p-q),(1,-p-q),(3,p+q)]:
   v=list(g);v[2]=(v[2]+shift)%8;k=rep(v);accum[k]=accum.get(k,Fraction(0))+num/16384
 accum={k:v for k,v in accum.items() if v}
 bound=lcm(v.denominator for v in accum.values())
 assert bound==lcm(((q-p)/128).denominator,((p+q)/128).denominator)
 recipes.append(dict(p=str(p),q=str(q),terms=len(accum),denominator=int(bound)))
for delta in range(8):
 sub1={y:z**delta*y};sub2={d:z**delta*d,s:(-1)**delta*s}
 assert all(v.subs(sub1)==v.subs(sub2) for v in [C]+f)
 if delta%2:assert C.subs(sub1)!=C
# Independent toric monomial principalization of I=(Aw,Bz,zw).
I=[(1,0,0,1),(0,1,1,0),(0,0,1,1)]
def chart(ideal,center,pivot):
 result=[]
 for mon in ideal:
  v=list(mon);v[pivot]=sum(mon[i] for i in center);result.append(v)
 common=min(v[pivot] for v in result)
 return [tuple(e-common if i==pivot else e for i,e in enumerate(v)) for v in result]
charts=[]
for first in [2,3]:
 J=chart(I,[2,3],first)
 center=[1,3] if first==2 else [0,2]
 for second in center:
  L=chart(J,center,second)
  if (0,0,0,0) in L:charts.append(dict(first=first,second=second,unit=True));continue
  # The residual ideal has the three coordinate variables complementary to the free P1 parameter.
  singles={i for m in L for i,e in enumerate(m) if e==1 and sum(m)==1}
  assert len(singles)==3 and all(sum(m)==1 for m in L)
  for third in singles:assert (0,0,0,0) in chart(L,list(singles),third)
  charts.append(dict(first=first,second=second,residual_generators=L,final_three_charts_unit=True))
out=dict(schema='Theory439IndependentMovingGeometry-v1',status='PASS',group_order=512,actual_stabilizer_order=128,native_and_actual_saturated_graph_identities=128,compressed_changed_recipes=recipes,all_eight_native_component_identities=True,two_base_signs=True,principalization_charts=charts,global_centers=[64,16,512],global_center_count_authority="Independent written global-center argument",final_tate_summands=1024,isolated_boundary_milnor_number=2401,boundary_count_authority="Independent written regular-sequence argument",marked_exceptional_coefficients_computed=False,moving_optimality=False,automatic_promotions=0)
(H/'independent-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','recipes':recipes,'charts':charts}))
