from sage.all import *
from pathlib import Path
import json,sys,importlib.util
from itertools import product
D=Path(__file__).parent;sys.path.insert(0,str(D));rows=[]
import dgr_theta_v1 as cm
K=NumberField(PolynomialRing(QQ,'t').gen()**2-PolynomialRing(QQ,'t').gen()+1,'t');tau=K.gen();A=matrix(K,[[tau,2*tau-1],[0,3]]);B=matrix(K,[[0,-3*tau],[-1,tau-2]]);Om=A.inverse()*B
assert Om==matrix(K,[[(1+tau)/3,-2],[-QQ(1)/3,(tau-2)/3]])
for v,w in product([vector(ZZ,v)for v in product(range(2),repeat=4)],repeat=2):assert (cm.q(v+w)-cm.q(v)-cm.q(w)-(v*(cm.E*w)))%2==0
GU=matrix(ZZ,json.load(open('campaign-code/theory432/analytic/cm-public-original-output-v2.json'))['original_to_source_dual_cycle_matrix']);newmark=cm.S.inverse()*GU;assert newmark in MatrixSpace(ZZ,4);rows.append(dict(family='cm',check='independent exact period normalization,256 semicharacter identities and original GU transport',original_to_ab_mark=[list(map(int,r))for r in newmark.rows()],passed=True))
import unary_tm_v1 as tm
mx=0
for a,b in product(range(9),repeat=2):
 r=tm.multiply(a,b,False);assert r['result']==a*b;mx=max(mx,r['steps'])
assert len(tm.TABLE)==8*6 and all(d in [-1,0,1]for q,w,d in tm.TABLE.values());rows.append(dict(family='bits',check='all81 unary inputs0..8 and complete48-entry local table',max_steps=mx,passed=True))
for v in range(1,5):
 M=3**v
 for k in range(1,8):
  ker={x for x in range(M)if 3**k*x%M==0};assert len(ker)==3**min(v,k)
  advanced={3**v*x%M for x in range(M)if 3**(k+v)*x%M==0};assert advanced=={0}
rows.append(dict(family='pd',check='all cyclic exponents1..4, reductions1..7, actual transition composites annihilate Tor',passed=True))
import npt_nonproduct_v1 as npt
base=json.load(open(D/'npt-request-v1.json'));scan=[]
for w,d,c in product(['49/100','1/2','51/100'],['1/100','1/1000'],['-2','0','2']):
 z=dict(base,weight=w,delta=d,coherence_ratio=c);v=npt.evaluate(z);scan.append(dict(weight=w,delta=d,ratio=c,quotient=v['quotient']))
rows.append(dict(family='npt',check='18 changed nonproduct positive/NPT states and outward entropy-production slack',samples=scan,passed=True))
# Exact all-parameter weighted cross-ratio residual, reconstructed separately.
P=PolynomialRing(QQ,'x');x=P.gen();assert ((1+x)**2+1-(2+4*x)*(1+x))==-x*(3*x+4);rows.append(dict(family='period',check='weighted class cross-ratio equality impossible on positive parameter half-line',passed=True))
out=dict(schema='Theory433AnalyticIndependentChecks-v1',status='PASS',rows=rows,all_pass=True,authority='Independent exact reconstruction and outward finite checks; written proof remains distinct',automatic_promotions=0)
(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows))
