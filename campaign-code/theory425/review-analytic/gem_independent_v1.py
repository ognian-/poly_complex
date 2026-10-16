"""Independent alpha=1 retained cylinder evaluation via telescoped stick weights."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;R=RealBallField(240)
raw=json.loads((D.parent/'analytic/gem-stopping-output-v1.json').read_text())
rows=[]
def ends(pair):k,b=pair;return QQ(k)/2**b,QQ(k+1)/2**b
for req,rec in zip(raw['requests'],raw['outputs']):
 assert req['alpha']=='1'and req['selection_shape']=='3/2'
 j=req['attempt'];n=rec['GEM_terms'];ps=list(map(ends,req['prefixes']));h=QQ(1)/2**j;delta=QQ(req['global_error']);dj=delta/(j*(j+1))
 C=R(QQ(5)/4).gamma()*4*R(QQ(3)/4)**(QQ(1)/4)*R(QQ(1)/2).gamma()
 bound=C*R(QQ(4)/5)**n/R(h)**(QQ(1)/4)
 assert bound.upper()<=dj and (C*R(QQ(4)/5)**(n-1)/R(h)**(QQ(1)/4)).lower()>dj
 assert all(ps[2+2*i]==ps[2]and ps[3+2*i]==ps[3]for i in range(n))
 gl=-R(1-ps[0][0]).log();gh=-R(1-ps[0][1]).log()
 vl,vh=ps[2];yl,yh=ps[3]
 xmin=R(QQ(3)/4)/R(yl).log()**2;xmax=R(QQ(3)/4)/R(yh).log()**2
 zl=gl*xmin*(1-R(1-vl)**n);zh=gh*xmax*(1-R(1-vh)**n)
 ql,qh=map(QQ,rec['Gamma_threshold_interval'])
 def cdf(x):
  z=R(x);return z.sqrt().erf()-2*z.sqrt()*(-z).exp()/R.pi().sqrt()
 assert cdf(ql).upper()<=ps[1][0] and cdf(qh).lower()>=ps[1][1]
 decision='ACCEPT'if zl.lower()>qh else 'REJECT'if zh.upper()+h<ql else 'REFINE'
 assert decision==rec['decision']
 rows.append({'attempt':j,'terms':n,'scheduled_bound':str(bound),'budget':str(dj),'independent_Z_lower':str(zl),'independent_Z_upper':str(zh),'threshold_brackets_verified':True,'decision':decision})
for old,new in zip(raw['requests'],raw['requests'][1:]):
 for (ko,bo),(kn,bn)in zip(old['prefixes'],new['prefixes']):assert bn>=bo and kn//2**(bn-bo)==ko
out={'schema':'Theory425IndependentGEMRetainedHistory-v1','automatic_promotions':0,'rows':rows,'nested_prefixes_exact':True,'written_as_stopping_argument':'For finitely many uniforms at each j, interior values and continuous transforms admit finite refinements; countable union of exceptional sets null. Tail errors summable; Borel-Cantelli gives eventual tail correctness. Z_n increases to Z; independent Gamma threshold has no atom at Z. Nonzero final gap gives finite strict decision. False rejection contained in unconditional scheduled union.','runtime_caps_unchanged':{'attempts':32,'bits':256,'terms':10000},'implemented_unbounded_runtime':False,'expected_cost_claim':False,'physical_clock_claim':False}
(D/'gem-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('GEM INDEPENDENT PASS',[x['decision']for x in rows])
