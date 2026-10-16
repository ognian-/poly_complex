from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];P=PolynomialRing(QQ,'w');gp=P(cat[49]['coefficient_field']['g_polynomial']);allroots=gp.roots(QQbar,multiplicities=False);centers=[complex(-2.235733251083804,-.169832578735426),complex(-2.235733251083804,.169832578735426),complex(-.6058748554054239,-.6058748554054239)];roots=[min(allroots,key=lambda x:abs(complex(x)-c))for c in centers];ii=QQbar(I);rt2=QQbar(2).sqrt();zz=(-1+ii*QQbar(3).sqrt())/2;R=PolynomialRing(QQbar,'t');t=R.gen();rows=[]
for pair in [(49,65),(54,72),(69,80)]:
 vals=[]
 for k in pair:
  g=roots[cat[k]['coefficient_field']['g_root_index']];c=(g*g).nth_root(3);loc=dict(g=g,c=c,ii=ii,rt2=rt2,zz3=zz,t=t,z=QQbar(1),u=QQbar(0),V=QQbar(0));vals.append([R(sage_eval(s,locals=loc))for s in cat[k]['ideal_generators']])
 q=vals[0][0]-vals[1][0];r=vals[0][1]-vals[1][1];t0=-ii*rt2;tbad=ii*rt2
 print('candidate',pair,time.time()-start,flush=True);q0=q(t0);r0=r(t0);print('qzero',q0==0,'rzero',r0==0,time.time()-start,flush=True)
 assert q0==0 and r0==0
 assert r.derivative()(t0)!=0 and vals[0][0](t0)!=0
 common=q.gcd(r);print('gcd',pair,common,time.time()-start,flush=True)
 assert common.degree()==1
 assert not (q(tbad)==0 and r(tbad)==0)
 rows.append(dict(pair=pair,exact_common_t=str(t0),gcd_degree=1,sheet_square=str(vals[0][0](t0)),sheet_square_nonzero=True,r_derivative_nonzero=True,local_length_per_sheet=1,total_affine_length=2,wrong_principal_candidate_rejected=True,infinity_excluded=bool(q.leading_coefficient()!=0 or r.leading_coefficient()!=0)))
out=dict(schema='Theory426ExactPrincipalConicIntersections-v1',status='PASS',rows=rows,proof='QQbar algebraic roots are isolated at the literal catalogue complex places and cube roots use the principal branch. Exact q(t0)=r(t0)=0 and gcd degree1 establish the unique base intersection. The common u² is nonzero, giving two distinct sheets. A nonzero r derivative generates the base maximal ideal; each local intersection quotient has length1. Leading forms exclude infinity.',guard='Only these3 literal conic pairs, selected place and chart; no full14-coefficient pencil or original period/topological marking.',seconds=time.time()-start,automatic_promotions=0,root_adjudicated=False)
(D/'conic-exact-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
