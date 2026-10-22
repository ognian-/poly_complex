"""Verify compact map formulas, graph data, support stabilizer and central lifts.
Run with Sage Python from any extracted package directory.
"""
from pathlib import Path
import json,time
from itertools import product as iproduct
from sage.all import *
P=Path(__file__).resolve().parent;S=P/'supplement';start=time.time();checks=[]
def load(n):return json.loads((S/n).read_text())
def done(s):checks.append(s);print('PASS '+s,flush=True)
q=load('exact-moving-isogeny-output-v1.json');graph=load('native-source-graph-output-v1.json')
K=CyclotomicField(8,'zeta');zeta=K.gen();om=zeta+zeta**3
A=PolynomialRing(K,'ell');ell=A.gen();F=A.fraction_field();R=PolynomialRing(F,'x');x=R.gen();Q=R.fraction_field()
pars={k:F(v)for k,v in q['parameters'].items()};D=ell**2-3;A0=ell**2+12*ell+9
u=(-ell**4+6*ell**2+16*ell+15)/D**2;ut=(ell**4-40*ell**3-126*ell**2-216*ell-135)/A0**2
L0=-2*A0/D;r=-64*(ell+1)/D;w=8*(ell+1)**2/D;b=8*(1+u)
T3=512*(ell+1)**2*(ell+3)/D**2;U3=8192*(ell+1)**4/D**3
R2=x+8+b/x;R3=x+T3/(x-w)+U3/(x-w)**2;R6=R3(R2);dR=R6.derivative()
assert u==pars['u']and ut==pars['target_u']and L0==pars['lambda2']and r==pars['r']and w==pars['w']
assert R2==Q(q['maps']['X2'])and R3==Q(q['maps']['X3'])and R6==Q(q['maps']['X6'])and dR==Q(q['maps']['Y6_over_y'])
Xt=(R6-r)/L0;f=x**3+8*x*x+b*x
assert dR**2*f/L0**3==Xt**3+8*Xt*Xt+8*(1+ut)*Xt
assert (R6-r-1)/L0!=Xt
ell0=-1-om;ev=lambda a:F(a).numerator()(ell0)/F(a).denominator()(ell0)
assert ev(u)==ev(ut)==0 and ev(L0)==(om-2)**2
# Root rigidification implies target root equation and chosen origin relation.
Q8=4/(u*u-1);factor=zeta*(ell+1)/D
assert factor**8*L0**4*Q8**3*(ut*ut-1)==4
assert ev(factor)*(om-2)*(1+zeta*zeta)==1
# Coefficient arrays really are the homogeneous forms of this compact map.
for rat,info in [(R6,graph['x_map_homogenization']),(dR,graph['y_multiplier_homogenization'])]:
 N=R([F(a)for a in info['numerator_coefficients']]);Den=R([F(a)for a in info['denominator_coefficients']]);assert N/Den==rat
 assert info['degree']==max(N.degree(),Den.degree())
done('compact degree6 rational map, derivative, containment, origin rigidification and graph coefficient arrays')
N=PolynomialRing(K,names=('x','y','z','d','s'));x,y,z,d,s=N.gens()
T=d*y*z**2;X=2*x**2*(2*x**4+(s+d**4)*y**4);Y=4*x*(z**4+d**2*x*x*y*y)*(2*x**4+(s+d**4)*y**4)
C=z**8-x**8-y**8-s*x**4*y**4;rel=d**8-s*s+4
assert N.ideal(C,rel).reduce(d**4*(Y*Y-X**3-8*X*X*T*T)-8*(d**4+s)*X*T**4)==0
G=[a for a in iproduct(range(8),repeat=4)if(2*(a[2]+a[3])-a[0]-a[1])%8==0]
H=[a for a in G if a[2]%2==0 and(a[1]-a[0])%4==0 and(a[3]-a[0])%2==0];assert len(G)==512 and len(H)==128
old=load('stabilizer-output-v1.json');assert H==[tuple(a)for a in old['subgroup']]
for B,Dd,Qq,Hh in H:
 src=N.hom([x,y,zeta**Qq*z,d,s],N);tar=N.hom([zeta**B*x,zeta**Dd*y,zeta**Hh*z,d,s],N)
 eps=(-1)**(Qq//2);a=zeta**(3*B)
 assert src(C)==C and tar(C)==C and(src(T),src(X),src(Y))==(eps*T,X,Y)and(tar(T),tar(X),tar(Y))==(a*eps*T,a*a*X,a**3*Y)
Z=PolynomialRing(F,names=('Ts','Xs','Ys','Tt','Xt','Yt','lam'));Ts,Xs,Ys,Tt,Xt,Yt,lam=Z.gens()
def homog(info,key):return sum(F(c)*Xs**j*Ts**(2*(info['degree']-j))for j,c in enumerate(info[key]))
Nx=homog(graph['x_map_homogenization'],'numerator_coefficients');Dx=homog(graph['x_map_homogenization'],'denominator_coefficients');Ny=homog(graph['y_multiplier_homogenization'],'numerator_coefficients');Dy=homog(graph['y_multiplier_homogenization'],'denominator_coefficients')
Fx=(lam**2*Xt+r*Tt*Tt)*Dx-Tt*Tt*Nx;Fy=lam**3*Yt*Ts**3*Dy-Tt**3*Ys*Ny;den=Ts*Tt*Dx*Dy
for B,Dd,Qq,Hh in H:
 eps=(-1)**(Qq//2);a=zeta**(3*B);g=Z.hom([eps*Ts,Xs,Ys,a*eps*Tt,a*a*Xt,a**3*Yt,lam],Z)
 assert g(Fx)==a*a*Fx and g(Fy)==a**3*eps*Fy and g(den)==a*den
bad=Z.hom([-Ts,Xs,Ys,Tt,Xt,Yt,lam],Z);assert bad(Fy)!=Fy and bad(Fy)!=-Fy
done('native quotient identity, 128 actual graph stabilizers, saturation factors and mismatched-sign rejection')
# Collect the actual phase-supported rational cycle, including changed targets.
def representative(w0):return min(tuple((a+b)%8 for a,b in zip(w0,h))for h in H)
for p0,q0 in [(QQ(1),QQ(0)),(QQ(0),QQ(1)),(QQ(8),QQ(0)),(QQ(1),QQ(1)),(QQ(2)/3,QQ(5)/7)]:
 collected={}
 for B,Dd,Qq,Hh in G:
  for shift,num in [(0,q0-p0),(1,-p0-q0),(2,p0-q0),(3,p0+q0)]:
   if num:
    key=representative((B,Dd,(Qq+shift)%8,Hh));collected[key]=collected.get(key,0)+num/16384
 collected={k:v for k,v in collected.items()if v}
 assert len(collected)<=16
 assert lcm(v.denominator()for v in collected.values())==lcm(((q0-p0)/128).denominator(),((p0+q0)/128).denominator())
done('actual phase collection for basis, integral and changed rational targets with bound128')
a=load('orbit-lattice-output-v1.json')['Aoki'];mark=load('galois-marking-output-v1.json');witness=load('central-integral-witness-output-v1.json');pre=load('marked-preimages-v1.json')
H=matrix(QQ,a['integral_basis_coefficients']);U=matrix(ZZ,a['integral_basis_in_orbit_generators']);M=matrix(QQ,mark['Aoki_to_original_marked']);P0=matrix(QQ,pre['Aoki_coordinate_rows']);assert P0*M==identity_matrix(QQ,4)
proj=P0*H;keep=set(mark['retained_source_character_indices'])
for col in range(proj.ncols()):
 if col//8 not in keep:proj.set_column(col,[0]*4)
W=matrix(ZZ,witness['basis_coordinates_in_Aoki']);O=matrix(ZZ,witness['basis_coordinates_in_actual128_orbits']);assert W*H==8*proj and W*M==8*identity_matrix(ZZ,4)and W*U==O
V=matrix(ZZ,[[1,0,1,-1],[0,1,1,1]])*O
for row,terms in zip(V,witness['moving_plane_sparse_terms']):
 rebuilt=vector(ZZ,128)
 for t in terms:assert t['phase']==a['phases'][t['orbit_index']];rebuilt[t['orbit_index']]+=t['integer_coefficient']
 assert rebuilt==row
assert [len(t)for t in witness['moving_plane_sparse_terms']]==[26,28]
done('full288-coordinate central integral representatives, actual phases and 26/28 sparse terms')
print(json.dumps({'schema':'Theory442PortableMovingVerification-v1','status':'PASS','checks':checks,'seconds':time.time()-start,'automatic_promotions':0,'scope':'finite formula/certificate verification; appendices supply topological and relative arguments'},indent=2))
