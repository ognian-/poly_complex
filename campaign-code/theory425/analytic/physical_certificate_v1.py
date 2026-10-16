from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;raw=json.loads((D/'physical-compatibility-initial-v1.json').read_text());R=PolynomialRing(QQ,names=('b0','b1','b2','e'),order='lex');b0,b1,b2,e=R.gens();K=R.fraction_field()
ps=[R(K(s.replace('**','^')).numerator())for s in raw['compatibility_derivatives_at_r1'][:4]]
print('start polynomial elimination',flush=True);I=R.ideal(ps);G=I.groebner_basis();print('basis size',len(G),flush=True)
univ=[g for g in G if not any(v in g.variables()for v in (b0,b1,b2))];print('univariate degrees',[g.degree(e)for g in univ],flush=True)
out=dict(schema='Theory425GaussianPolynomialCertificate-v1',input_polynomials=list(map(str,ps)),groebner_basis=list(map(str,G)),eliminants=list(map(str,univ)),automatic_promotions=0,root_adjudicated=False)
if univ:
 h=univ[-1];B=RealBallField(256);ev=h(b0=0,b1=0,b2=0,e=B(1/2).exp());assert not ev.contains_zero();out['at_exp_half']=str(ev);out['eliminant_nonzero_at_actual_e']=True
out['status']='PASS-ELIMINANT-NONZERO'if univ else'NO-ELIMINANT';(D/'physical-polynomial-certificate-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
