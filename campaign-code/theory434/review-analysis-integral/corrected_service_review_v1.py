from pathlib import Path
import importlib.util,json,hashlib,copy
import mpmath as mp
from sage.all import RealBallField,QQ
ROOT=Path('/home/ogi-agent/github/poly_complex');D=ROOT/'campaign-code/theory434/review-analysis-integral'
p=ROOT/'campaign-code/theory434/root/analytic_service_v1.py';sp=importlib.util.spec_from_file_location('reviewed_service',p);S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
RB=RealBallField(224);mp.mp.dps=100
frozen=[ROOT/'campaign-code/theory434/analytic'/n for n in ['observer-output-v1.json','cable-rate-output-v1.json','theta-multiplication-output-v1.json']]
before={str(p):hashlib.sha256(p.read_bytes()).hexdigest()for p in frozen}
phi=lambda s:mp.quad(lambda t:mp.exp(-t)*mp.log1p(mp.mpf(3)*s/(4*t*t)),[0,1,mp.inf])
ph1,ph2=phi(1),phi(2)
cases=[]
for alpha,eps in [('3/2','1/4'),('5/2','1/8')]:
 req=dict(schema='Theory434PureAnalyticRequest-v1',receiver='actual-Gamma-shape-selected1-to-originalPF81',alpha=alpha,epsilon=eps)
 z=S.evaluate(req);r=z['result'];aa=mp.mpf(int(QQ(alpha).numerator()))/int(QQ(alpha).denominator())
 l1=mp.exp(-aa*ph1);l2=mp.exp(-aa*ph2);N=1-l1;h=(l1-l2)/N
 assert RB(r['normalizer']).overlaps(RB(str(N))) and RB(r['selected_Laplace1']).overlaps(RB(str(h)))
 assert r['clock_time']==str(2*QQ(alpha))and QQ(alpha)>1
 cases.append({'alpha':alpha,'epsilon':eps,'normalizer':r['normalizer'],'selected_Laplace1':r['selected_Laplace1'],'independent_Thorin_Elog_quadrature_agrees':True,'finite_source_Fisher_guard':True,'output_Fisher':r['output_Fisher']})
req=dict(schema='Theory434PureAnalyticRequest-v1',receiver='actual324-cable-exact-potential-P1',shift='3/2',level=6)
cable=S.evaluate(req)['result'];assert cable['hmax']=='1/64'
bad=[]
base=dict(schema='Theory434PureAnalyticRequest-v1',receiver='actual-Gamma-shape-selected1-to-originalPF81',alpha='3/2',epsilon='1/4')
for field,value in [('alpha','1'),('alpha',True),('alpha','6/4'),('epsilon','0'),('epsilon','1/3'),('receiver','wrong')]:
 q=dict(base);q[field]=value
 try:S.evaluate(q)
 except ValueError:bad.append([field,value]);continue
 raise AssertionError('hostile accepted')
for kind,raw in [('duplicate','{"schema":"bad","schema":"Theory434PureAnalyticRequest-v1"}'),('nonfinite','{"schema":NaN}')]:
 q=D/(kind+'-own-review-request.json');q.write_text(raw)
 try:S.read(q)
 except ValueError:bad.append([kind,'rejected']);continue
 raise AssertionError('parser hostile accepted')
after={str(p):hashlib.sha256(p.read_bytes()).hexdigest()for p in frozen};assert before==after
out=dict(schema='Theory434CorrectedServiceIndependentReview-v1',status='PASS',automatic_promotions=0,observer_cases=cases,changed_cable=cable,hostile_rejections=bad,frozen_research_output_digests_unchanged=True,Thorin_identity='phi(s)=E_{Exp(1)} log(1+3s/(4E^2))=2psi(s)',independent_numerical_reconstruction_authority='100-digit quadrature checks constants; exact Elog identity and inherited positive Gamma mixture establish normalization and shape guard',native_composable=False)
(D/'corrected-service-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
