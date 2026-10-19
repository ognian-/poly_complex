from pathlib import Path
import json,sys
import itertools
from sage.all import *
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
K=CyclotomicField(8,'zeta');zeta=K.gen()
N=PolynomialRing(K,names=('x','y','z','d','s'));x,y,z,d,s=N.gens()
T=d*y*z**2;X=2*x**2*(2*x**4+(s+d**4)*y**4);Y=4*x*(z**4+d**2*x**2*y**2)*(2*x**4+(s+d**4)*y**4);C=z**8-x**8-y**8-s*x**4*y**4
G=[(B,D,Q,H)for B,D,Q,H in itertools.product(range(8),repeat=4)if(2*(Q+H)-B-D)%8==0]
sub=[w for w in G if w[2]%2==0 and(w[1]-w[0])%4==0 and(w[3]-w[0])%2==0]
assert len(sub)==128
assert all(tuple((a+b)%8 for a,b in zip(v,w))in sub for v in sub for w in sub)
for B,D,Q,H in sub:
 src=N.hom([x,y,zeta**Q*z,d,s],N);tar=N.hom([zeta**B*x,zeta**D*y,zeta**H*z,d,s],N)
 u=(-1)**(Q//2);v=(-1)**(((D-B)%8)//4+((H-B)%8)//2);a=zeta**(3*B)
 assert u==v and src(C)==C and tar(C)==C
 assert(src(T),src(X),src(Y))==(u*T,X,Y)
 assert(tar(T),tar(X),tar(Y))==(a*u*T,a*a*X,a**3*Y)
# Literal pinned actual homogeneous graph and denominator, not only elliptic classes.
data=json.loads((ROOT/'campaign-code/theory418/root/octic/native-source-graph-output-v1.json').read_text());par=json.loads((ROOT/'campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json').read_text())
P=PolynomialRing(K,'ell');ell=P.gen();F=P.fraction_field();params={k:F(sage_eval(v,locals={'ell':ell}))for k,v in par['parameters'].items()}
A=PolynomialRing(F,names=('Ts','Xs','Ys','Tt','Xt','Yt','lam'));Ts,Xs,Ys,Tt,Xt,Yt,lam=A.gens()
def homog(info,key):return sum(F(sage_eval(v,locals={'ell':ell}))*Xs**j*Ts**(2*(info['degree']-j))for j,v in enumerate(info[key]))
Nx=homog(data['x_map_homogenization'],'numerator_coefficients');Dx=homog(data['x_map_homogenization'],'denominator_coefficients');Ny=homog(data['y_multiplier_homogenization'],'numerator_coefficients');Dy=homog(data['y_multiplier_homogenization'],'denominator_coefficients')
Fx=(lam**2*Xt+params['r']*Tt**2)*Dx-Tt**2*Nx;Fy=lam**3*Yt*Ts**3*Dy-Tt**3*Ys*Ny;den=Ts*Tt*Dx*Dy
for B,D,Q,H in sub:
 u=(-1)**(Q//2);a=zeta**(3*B);g=A.hom([u*Ts,Xs,Ys,a*u*Tt,a*a*Xt,a**3*Yt,lam],A)
 assert g(Fx)==a*a*Fx and g(Fy)==a**3*u*Fy and g(den)==a*den
# Deliberately mismatched elliptic signs do not preserve the actual graph.
g=A.hom([-Ts,Xs,Ys,Tt,Xt,Yt,lam],A)
assert g(Fy)!=Fy and g(Fy)!=-Fy
# Canonical coset representatives require only the proved subgroup, not maximality.
def shift(w,h):return tuple((a+b)%8 for a,b in zip(w,h))
def representative(w):return min(shift(w,h)for h in sub)
def recipe(p,q):
 terms={}
 for B,D,Q,H in G:
  for shift0,num in [(0,q-p),(2,p-q),(1,-p-q),(3,p+q)]:
   if num:terms[(B,D,(Q+shift0)%8,H)]=num/16384
 reduced={}
 for w,co in terms.items():
  v=representative(w);reduced[v]=reduced.get(v,0)+co
 return [(w,q)for w,q in sorted(reduced.items())if q]
examples=[]
for p,q in [(QQ(1),QQ(0)),(QQ(0),QQ(1)),(QQ(8),QQ(0)),(QQ(1),QQ(1)),(QQ(2)/3,QQ(5)/7)]:
 a=recipe(p,q);denominator=lcm(co.denominator()for w,co in a)
 assert denominator==lcm(((q-p)/128).denominator(),((p+q)/128).denominator())
 examples.append(dict(p=str(p),q=str(q),terms=len(a),common_denominator=int(denominator),recipe=[dict(coefficient=str(co),coordinate_pullback=[0,0,Q,B,D,H])for (B,D,Q,H),co in a]))
assert examples[0]['common_denominator']==examples[1]['common_denominator']==128 and examples[2]['common_denominator']==16
# All eight component coordinate identities.
components=[]
for delta in range(8):
 g=N.hom([x,zeta**delta*y,z,d,s],N);new=N.hom([x,y,z,zeta**delta*d,(-1)**delta*s],N)
 assert all(g(a)==new(a)for a in [T,X,Y])
 assert g(C)==new(C)
 if delta%2:assert g(C)!=C
 components.append(dict(xi_exponent=(1+delta)%8,target_y_exponent=delta,target_parameter_sign=(-1)**delta,actual_native_map_identity=True))
out=dict(schema='Theory439MovingActualStabilizer-v1',status='PASS',G_order=len(G),proved_stabilizer_order=len(sub),subgroup=sub,actual_native_polynomial_identities=True,actual_graph_and_saturation_identities=True,maximal_stabilizer_claimed=False,recipes=examples,moving_basis_common_denominator_upper=128,integral_basis8v_common_denominator_upper=16,optimality_claimed=False,all8_component_maps=components,wrong_involution_hostile_rejected=True,automatic_promotions=0)
(HERE/'stabilizer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k]for k in ['status','G_order','proved_stabilizer_order','moving_basis_common_denominator_upper','integral_basis8v_common_denominator_upper']}))
