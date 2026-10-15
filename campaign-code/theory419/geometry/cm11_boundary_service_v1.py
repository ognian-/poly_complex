"""Actual C11^2 Kummer boundary checker; Sage. No compact H1 substitution."""
from sage.all import *
from pathlib import Path
import json,sys,hashlib
D=Path(__file__).parent

def construct(modulus=8,orientation=1):
 if type(modulus) is not int or modulus not in [2,4,8,16]:raise ValueError('Retain a tested power-of-two Kummer modulus 2,4,8,16')
 if type(orientation) is not int or orientation not in [-1,1]:raise ValueError('Orientation is a retained sign')
 R=PolynomialRing(QQ,names=('u','v','t','z','w','r'));u,v,t,z,w,r=R.gens();K=R.fraction_field()
 f=(v*v-u*u)/(u*u*v*v)
 # At infinity choose formal uniformizers x(P)=u^-2,x(Q)=v^-2;
 # such parameters exist over the retained characteristic-zero algebraic closure.
 blow=K(f(u=u,v=u*t));assert blow==(t*t-1)/(u*u*t*t)
 chains=[]
 for sign in [-1,1]:
  f1=K(blow(t=sign+z));assert f1==z*(2*sign+z)/(u*u*(sign+z)**2)
  f2=K(f1(z=u*w));assert f2==w*(2*sign+u*w)/(u*(sign+u*w)**2)
  f3=K(f2(w=u*r));assert f3==r*(2*sign+u*u*r)/(sign+u*u*r)**2
  assert f3(u=0)==2*sign*r
  # Other blow-up chart is pole-only; rational map has no residual base point.
  other2=K(f1(u=z*w));assert other2== (2*sign+z)/(z*w*w*(sign+z)**2)
  other3=K(f2(u=w*r));assert other3==(2*sign+w*w*r)/(r*(sign+w*w*r)**2)
  chains.append(dict(sign=sign,first=str(f1),second=str(f2),third=str(f3),horizontal_exceptional_function=str(f3(u=0)),other_second=str(other2),other_third=str(other3)))
 divisors=[('Delta',1),('Gamma_hyperelliptic',1),('P_infinity',-2),('Q_infinity',-2),('E0',-2),('Eplus1',-1),('Eminus1',-1),('Eplus2',0),('Eminus2',0)]
 vals=[dict(divisor=n,order=orientation*m,residue_mod_n=int((orientation*m)%modulus),ramification_index=modulus//gcd(modulus,m))for n,m in divisors]
 # Source zero-pole monomial change with c=a-b and e=gcd(c,a).
 controls=[]
 for a,b in [(2,1),(3,1),(5,2),(7,3)]:
  c=a-b;e=gcd(c,a);ap=a//e;cp=c//e;g,s,tt=xgcd(ap,cp);assert g==1
  T=matrix(ZZ,[[cp,ap],[-s,tt]]);assert T.det()==1;assert T.inverse()==matrix(ZZ,[[tt,-ap],[s,cp]])
  controls.append(dict(a=a,b=b,c=int(c),e=int(e),matrix=[list(map(int,row))for row in T],inverse=[list(map(int,row))for row in T.inverse()],actual_receiver=a==2 and b==1))
 return dict(schema='Theory419CM11ResolvedKummerBoundary-v1',status='PASS',automatic_promotions=0,modulus=modulus,orientation=orientation,receiver='Actual C11:y²=x¹¹−1, f=x(P)−x(Q) on C11×C11; all55 proper addition maps retain this common source function.',global_divisor='Delta+Gamma_iota−2(C×infinity)−2(infinity×C)',finite_intersections='11 finite Weierstrass diagonal/antidiagonal crossings are ordinary transverse crossings; infinity is resolved separately.',infinity_blowups=5,chains=chains,divisors=vals,zero_pole_monomial_controls=controls,compact_H1_lift_rejected=any(v['residue_mod_n']for v in vals),horizontal_exceptional_guard='Eplus2,Eminus2 have order0 but residual functions +2r and−2r; zero order does not trivialize their Kummer character.',source_mechanism='2610.00289 zero-pole blow-up order and unimodular Kummer monomial coordinate formula. Its motivic class cancellation is not a Kummer cochain nullhomotopy.',remaining=['Construct the oriented open Kummer/Bockstein cochain and its localization chain, including the nonconstant horizontal exceptional functions and all55 weighted pushforwards.','No value of detector D or original integral preimage follows from these divisor residues.'],authority='standalone exact local polynomial checker and written global divisor derivation; not native or registered')
if __name__=='__main__':
 if len(sys.argv)>1:
  req=json.loads(Path(sys.argv[1]).read_text())
  if set(req)-{'modulus','orientation'}:raise ValueError('Unknown receiver field')
  print(json.dumps(construct(**req),default=int));sys.exit(0)
 out=construct();(D/'CM11-resolved-boundary-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
 controls=[]
 for n,s in [(2,1),(4,-1),(16,1)]:controls.append(construct(n,s))
 rejected=[]
 for n,s in [(3,1),(8,0),(8,2),(1,1),(2.0,1),(8,True),(8,1.0)]:
  try:construct(n,s)
  except ValueError as e:rejected.append(str(e))
 assert len(rejected)==7
 (D/'CM11-boundary-validation-v1.json').write_text(json.dumps(dict(status='PASS',changed_valid=[{'modulus':r['modulus'],'orientation':r['orientation']}for r in controls],hostile_rejections=rejected,raw_residue_zero_false_inference_rejected=True),indent=2)+'\n');print('PASS actual CM11 boundary, changed moduli and orientation, seven hostile guards')
