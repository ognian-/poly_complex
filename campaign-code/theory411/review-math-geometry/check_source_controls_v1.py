from sage.all import *
from pathlib import Path
import json,hashlib,time
D=Path(__file__).parent;start=time.time();out={'schema':'Theory411IndependentSourceControls-v1','automatic_promotions':0}
# Selected replay of the new literal-ideal association check, with output isolated here.
src=Path('campaign-code/theory411/root/marking/check_norm_function_factors_v1.py')
exec(compile(src.read_text(),str(src),'exec'),{'__file__':str(D/'literal-factor-replay.py'),'__name__':'review_literal_factor_replay'})
out['literal_factor_association']={'source':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'scope':'Audited fresh campaign checker, replayed without modifying producer files; independent norm polynomial reconstruction is separate.','output':str(D/'norm-function-factor-output-v1.json')}
# Completely independent direct character counts at two actual changed residue receivers.
data=json.load(open('campaign-code/theory411/geometry/CM19-multiplace-output-v1.json'))['new_censuses'][0];p=data['prime'];assert p==229
d=next(a for a in range(2,p)if kronecker(a,p)==-1);F=GF(p);R=PolynomialRing(F,'a');a=R.gen();K=GF(p*p,'a',modulus=a*a-d);g=K.multiplicative_generator();chars={};v=K(1)
for i in range(p*p-1):chars[v]=i%19;v*=g
assert len(chars)==p*p-1
rows=[]
for lam in [2,115]:
 counts=[0]*19
 for x in K:
  value=x*(1-x)**18*(1-lam*x)
  if value:counts[chars[value]]+=1
 expected=next(r for r in data['rows']if r['lambda']==lam)['Fp2_counts'];assert counts==expected
 rows.append({'prime':p,'lambda':lam,'all_Fp2_points':p*p,'counts_equal':True})
out['CM19_direct_character_controls']=rows
# Arithmetic interpretation of the twelve SNC centers.
R=PolynomialRing(GF(3),'x');x=R.gen();fac=(x**11-1).factor();assert sorted(f.degree()for f,e in fac)==[1,5,5] and all(e==1 for f,e in fac)
out['CM11_center_guard']={'geometric_centers':12,'finite_closed_point_degrees_over_F3':[1,5,5],'infinity_degree':1,'qualification':'Twelve means geometric points (or separated after extension); over F3 blow up the Frobenius-stable union of four closed centers. All divisor valuations and inertia statements descend.'}
out['octic_parameter_hostile']={'a_equals_0':'identity overlap; offdiagonal is zero, so nonzero claim requires a nonzero coefficient','char2':'8*a*z^7 is zero; current QQ receiver excludes this characteristic'}
out['elapsed_seconds']=time.time()-start
(D/'source-controls-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS direct source controls',time.time()-start,flush=True)
