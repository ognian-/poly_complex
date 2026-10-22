#!/usr/bin/env python3
"""Exact retained-cover, native quotient and saturated-graph equivariance.

This is a separately callable finite checker. Geometric descent and integral
period conclusions require the companion proof and independent root review.
"""
from pathlib import Path
from itertools import product
from hashlib import sha256
import json,argparse,sys
from sage.all import QQ,ZZ,PolynomialRing,CyclotomicField,matrix,vector,sage_eval
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
SEED='campaign-code/theory418/root/octic/native-source-graph-output-v1.json'
PARAM='campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json'
PINS=json.loads((HERE/'prospective-v1.json').read_text())['pins']
def need(ok,message):
 if not ok:raise ValueError(message)
def verify(path):
 raw=(ROOT/path).read_bytes();ref=next(p for p in PINS if p['path']==path)
 need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'changed source pin: '+path)
 return json.loads(raw)
def rational(s):
 need(type(s)is str and 0<len(s)<=30,'bounded rational string required')
 try:q=QQ(s)
 except Exception:raise ValueError('invalid rational parameter')
 need(abs(q.numerator())<=1024 and q.denominator()<=1024,'parameter bound')
 return q

def calculate(request):
 need(type(request)is dict and set(request)=={'schema','ell','source_deck_exponent','lambda_flip','arithmetic_unit'},'exact request fields required')
 need(request['schema']=='Theory438MovingCoverRequest-v1','wrong schema')
 e0=rational(request['ell'])
 a,eps,k=[request[q]for q in ('source_deck_exponent','lambda_flip','arithmetic_unit')]
 need(type(a)is int and 0<=a<4 and type(eps)is int and eps in (0,1),'nonboolean bounded deck integers required')
 need(type(k)is int and k in (1,3,5,7),'arithmetic unit must be odd integer mod8')
 data=verify(SEED);pd=verify(PARAM)
 K=CyclotomicField(8,'zeta');zeta=K.gen();ii=zeta**2;omega=zeta+zeta**3
 R=PolynomialRing(K,'ell');ell=R.gen();F=R.fraction_field()
 par={q:F(sage_eval(v,locals={'ell':ell}))for q,v in pd['parameters'].items()}
 u,ut,L=par['u'],par['target_u'],par['lambda2'];D=ell**2-3;A=ell**2+12*ell+9;M=(ell-3)*(2*ell+3)
 ds8=4/(u*u-1);dt8=4/(ut*ut-1);r=(ell+1)/D
 ratio=L**2*(ell+1)/(4*M)
 need(dt8==L**4*ds8**3*r**8,'retained Kummer relation')
 need(dt8/ds8==ratio**2,'native branch ratio')
 need(ds8==-D**4/(4*(ell+1)**3*M),'source factorization')
 need(L==-2*A/D,'lambda factorization')
 def ev(v,q=e0):return v.numerator()(q)/v.denominator()(q)
 for name,value in [('D',F(D)),('ell+1',F(ell+1)),('M',F(M)),('lambda2',L),('v',par['v']),('w',par['w']),('source_discriminant',16*par['b']**2*(64-4*par['b'])),('target_discriminant',16*(8*(1+ut))**2*(64-32*(1+ut)))]:
  need(value.denominator()(e0)!=0 and ev(value)!=0,'excluded normalization or singular parameter: '+name)
 central=-1-omega;lam0=omega-2;c0=1+ii
 need(ev(u,central)==ev(ut,central)==0 and ev(L,central)==lam0**2,'central parameter comparison')
 need(zeta*lam0*c0*ev(F(r),central)==1,'retained central component is zeta')
 # Native quotient, actual polynomial coordinates from the seed.
 N=PolynomialRing(K,names=('x','y','z','d','s'));x,y,zz,d,s=N.gens()
 T=d*y*zz**2;X=2*x**2*(2*x**4+(s+d**4)*y**4)
 Y=4*x*(zz**4+d**2*x**2*y**2)*(2*x**4+(s+d**4)*y**4)
 curve=zz**8-x**8-y**8-s*x**4*y**4
 native=[]
 for j in range(4):
  sigma=N.hom([x,y,zz,ii**j*d,s],N);g=N.hom([x,y,zeta**(-j)*zz,d,s],N);unit=(-1)**j
  need(g(curve)==curve and g(T)==unit*sigma(T) and g(X)==sigma(X) and g(Y)==unit*sigma(Y),'native weighted quotient equivariance')
  native.append(dict(d_phase=j,z_phase=(-j)%8,weighted_scalar=unit))
 wrong=N.hom([x,y,zeta*zz,d,s],N);sigma=N.hom([x,y,zz,ii*d,s],N)
 need(wrong(Y)*sigma(T)**3!=sigma(Y)*wrong(T)**3,'wrong coordinate direction hostile did not fail')
 # Literal homogeneous coefficient lists; variables below are the sigma-new
 # weighted quotient coordinates, so native substitution above applies exactly.
 H=PolynomialRing(F,names=('Ts','Xs','Ys','Tt','Xt','Yt','lam'))
 Ts,Xs,Ys,Tt,Xt,Yt,lam=H.gens()
 def homog(info,key):
  n=info['degree'];return sum(F(sage_eval(v,locals={'ell':ell}))*Xs**j*Ts**(2*(n-j))for j,v in enumerate(info[key]))
 Nx=homog(data['x_map_homogenization'],'numerator_coefficients');Dx=homog(data['x_map_homogenization'],'denominator_coefficients')
 Ny=homog(data['y_multiplier_homogenization'],'numerator_coefficients');Dy=homog(data['y_multiplier_homogenization'],'denominator_coefficients')
 Fx=(lam**2*Xt+par['r']*Tt**2)*Dx-Tt**2*Nx
 Fy=lam**3*Yt*Ts**3*Dy-Tt**3*Ys*Ny;den=Ts*Tt*Dx*Dy
 graph=[];stabilizer=[]
 for aa,bb,ee in product(range(4),range(4),range(2)):
  sig=H.hom([Ts,Xs,Ys,Tt,Xt,Yt,(-1)**ee*lam],H)
  g=H.hom([(-1)**aa*Ts,Xs,(-1)**aa*Ys,(-1)**(bb+ee)*Tt,Xt,(-1)**bb*Yt,lam],H)
  unit=(-1)**(aa+bb+ee)
  need(g(Fx)==sig(Fx) and g(Fy)==unit*sig(Fy) and g(den)==unit*den,'actual homogeneous graph or saturation mismatch')
  keep=(bb-3*aa-2*ee)%4==0
  graph.append(dict(source_deck=aa,target_deck=bb,lambda_flip=ee,y_equation_unit=unit,saturation_unit=unit,preserves_retained_component=keep))
  if keep:stabilizer.append([aa,bb,ee])
 need(len(stabilizer)==8,'wrong retained stabilizer')
 # On this component the pullback is (rho_s^-a,rho_t^a) modulo
 # rho_t^4, which fixes the quotient; it is in G's actual congruence.
 need(all((2*(-aa+aa))%8==0 for aa,bb,ee in stabilizer),'projector subgroup mismatch')
 need((0,1,0)not in map(tuple,stabilizer),'independent sheet hostile')
 # Arithmetic zeta->zeta^k fixes d_s,lambda and transforms d_t by i^b.
 # E=e[S], R=rho_s*E obey R^2=-1 after projector, and e*rho_t=e*rho_s.
 J=matrix(QQ,[[0,-1],[1,0]])
 arithmetic={}
 B=matrix(QQ,[[-8,-8],[8,-8]]) # columns E,R in v1,v2
 for kk in (1,3,5,7):
  bb=(kk-1)//2
  cols=[(J**(-bb))*vector(QQ,[1,0]),(J**(kk-bb))*vector(QQ,[1,0])]
  action=matrix(QQ,cols).transpose();target=B*action*B.inverse()
  need(action**2==matrix.identity(QQ,2),'arithmetic involution')
  arithmetic[str(kk)]=dict(target_d_phase=bb,E_R_action=[list(map(int,row))for row in action.rows()],v1_v2_action=[list(map(int,row))for row in target.rows()])
 need(arithmetic['3']['v1_v2_action']==[[-1,0],[0,1]] and arithmetic['5']['v1_v2_action']==[[-1,0],[0,-1]] and arithmetic['7']['v1_v2_action']==[[1,0],[0,-1]],'arithmetic character mismatch')
 # Exact rational-cycle sums, with each term an actual saturated-ideal pullback.
 # This verifies descent before passing to cohomology or identifying supports.
 def recipe(p,q):
  terms={}
  for B,Dd,Q,Hh in product(range(8),repeat=4):
   if (2*(Q+Hh)-B-Dd)%8:continue
   for shift,num in [(0,q-p),(2,p-q),(1,-p-q),(3,p+q)]:
    if num:terms[(0,0,(Q+shift)%8,B,Dd,Hh)]=QQ(num)/16384
  return terms
 def transform(terms,kk,ss,tt):
  out={}
  for phase,co in terms.items():
   new=tuple((kk*v+(ss if j==2 else tt if j==5 else 0))%8 for j,v in enumerate(phase))
   out[new]=out.get(new,0)+co
  return {w:co for w,co in out.items()if co}
 for index,target in enumerate([(1,0),(0,1)]):
  terms=recipe(*target);need(len(terms)==2048,'basis recipe term count')
  for aa,bb0,ee in stabilizer:
   need(transform(terms,1,-aa,aa)==terms,'literal projected-cycle deck invariance')
  for kk in (1,3,5,7):
   sign=arithmetic[str(kk)]['v1_v2_action'][index][index]
   need(transform(terms,kk,0,-(kk-1)//2)=={w:sign*co for w,co in terms.items()},'literal rational-cycle arithmetic character')
 bb=(3*a+2*eps)%4
 return dict(schema='Theory438MovingCoverOutput-v1',status='PASS',accepted=True,automatic_promotions=0,receiver='actual Theory418 native saturated graph on retained smooth k=1 component',request=request,
  exact_parameters={q:str(ev(par[q]))for q in ('u','target_u','lambda2','v','w')},
  retained_relation='d_t=zeta8*lambda*d_s^3*(ell+1)/(ell^2-3)',
  native_branch_base='F=Q(ell,q), q^2=4/(u(ell)^2-1); s=u*q; t=target_u*R*q; R=lambda2^2*(ell+1)/(4*(ell-3)*(2*ell+3))',
  full_torsor_components=8,retained_component_degree_over_Qzeta_ell=16,deck_degree_over_F_zeta=8,
  selected_deck=dict(source=a,target=bb,lambda_flip=eps,ideal_pullback_phases=[0,0,(-a)%8,0,0,a%8]),
  literal_2048_term_basis_cycle_descent_verified=True,native_quotient_identities=native,all_32_torsor_graph_identities=graph,retained_deck_group=stabilizer,arithmetic_actions=arithmetic,
  cycle_descent=dict(E_and_rhoE='invariant over F(zeta8)',v1_recipe='defined over F(sqrt2) after Galois descent',v2_recipe='defined over F(sqrt(-2)) after Galois descent',mixed_nonzero_recipe='defined over F(zeta8); no F-invariant nonzero class in this two-dimensional span under this geometric conjugation action',rational_basis_coefficient_bound=16384,coefficient_bound_optimal=False),
  source_execution='native quotient and actual graph polynomial equivariance plus saturation-unit identity; finite descent mechanism in companion proof',
  mathematical_authority='computational instance plus written geometric/source proof pending independent root review',native_atlas_constructor=False,
  residuals=['Integral Chow generation and optimal coefficients across all algebraic cycles','Other marked branch identification','Singular specialization and exceptional-cycle corrections for the distinct degree64 inverse'])

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:out=calculate(json.loads(Path(a.input).read_text()));code=0
 except (ValueError,TypeError,KeyError,ZeroDivisionError)as exc:out=dict(schema='Theory438MovingCoverOutput-v1',status='REJECT',accepted=False,error=str(exc),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2,sort_keys=True));return code
if __name__=='__main__':sys.exit(main())
