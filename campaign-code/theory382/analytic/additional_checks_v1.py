from pathlib import Path
import json,subprocess
from fractions import Fraction as Q
import mpmath as mp
P=Path(__file__).resolve().parent;ROOT=P.parents[2];mp.mp.dps=60
r=json.loads((P/'unequal-changed-output-v1.json').read_text());# a=(1,2), c=(0,2), tilted Beta(1,2)
z=mp.quad(lambda x:2*(1-x)*mp.exp(-2*(1-x)),[0,1]);m=mp.quad(lambda x:2*x*(1-x)*mp.exp(-2*(1-x)),[0,1])/z
checks=[]
for name,val,interval in [('normalizer',z,r['normalizer']),('meanP0',m,r['mean_fraction_intervals'][0])]:
 lo,hi=map(Q,interval);assert mp.mpf(lo.numerator)/lo.denominator<=val<=mp.mpf(hi.numerator)/hi.denominator;checks.append({'case':name,'independent_beta_integral':str(val),'enclosed':True})
for script,prefix in [('unequal_gamma_v1.py','unequal'),('radial_correlation_v1.py','radial'),('two_leg_stein_v1.py','stein')]:
 for mode,raw in [('duplicate','{"schema":"a","schema":"b"}'),('oversize','{"x":"'+'a'*100001+'"}'),('deep','['*1500+'0'+']'*1500)]:
  f=P/(prefix+'-'+mode+'-input-v1.json');f.write_text(raw);r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(P/script),'--input',str(f)],cwd=ROOT,text=True,capture_output=True,timeout=300);d=json.loads(r.stdout);assert d['status']=='guard-rejected';(P/(prefix+'-'+mode+'-output-v1.json')).write_text(json.dumps(d,indent=2)+'\n');checks.append({'case':prefix+'-'+mode,'exit_code':r.returncode,'status':d['status']})
(P/'additional-service-checks-v1.json').write_text(json.dumps({'status':'PASS','checks':checks,'automatic_promotions':0},indent=2)+'\n');print('PASS',len(checks))
