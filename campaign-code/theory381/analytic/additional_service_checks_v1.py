from pathlib import Path
import json,runpy
P=Path(__file__).resolve().parent
bridge=runpy.run_path(str(P/'rational_gamma_bridge_v1.py'))['run'];res=[]
b=json.loads((P/'bridge-positive-input-v1.json').read_text())
for name,d in [('bridge-small-total',dict(b,shapes=['1/8','1/8','1/8'],minimum_total='1',seed=381)),('bridge-rate-invariant',dict(b,common_rate='7/5'))]:
 (P/(name+'-input-v1.json')).write_text(json.dumps(d,indent=2)+'\n');o=bridge(d);(P/(name+'-output-v1.json')).write_text(json.dumps(o,indent=2)+'\n');res.append({'name':name,'output':o})
assert res[0]['output']['status']=='budget-stop' and res[0]['output']['reason']=='certified lower total below minimum'
base=json.loads((P/'bridge-positive-output-v1.json').read_text());assert res[1]['output']['masses']==base['masses']
# Independent non-interval numerical quadrature is a crosscheck only, never authority.
import mpmath as mp
mp.mp.dps=55
checks=[]
for name in ['stein-positive','stein-changed']:
 d=json.loads((P/(name+'-output-v1.json')).read_text());u=mp.mpf(d['clock'].split('/')[0])/mp.mpf(d['clock'].split('/')[1]) if '/' in d['clock'] else mp.mpf(d['clock'])
 def m(v):
  from fractions import Fraction
  a=Fraction(v);return mp.mpf(a.numerator)/mp.mpf(a.denominator)
 for j in d['laplace_jets']:
  s=m(j['s']);v0=u/2*mp.quad(lambda x:mp.exp(-x)*mp.log(1+3*s/(4*x*x)),[0,1,mp.inf]);v1=u/2*mp.quad(lambda x:mp.exp(-x)/(s+4*x*x/3),[0,1,mp.inf]);v2=u/2*mp.quad(lambda x:mp.exp(-x)/(s+4*x*x/3)**2,[0,1,mp.inf])
  for key,val in [('u_Psi',v0),('k',v1),('minus_k_prime',v2)]:
   assert m(j[key][0])<=val<=m(j[key][1]);checks.append({'receiver':name,'s':j['s'],'quantity':key,'numerical_inside_proved_interval':True})
(P/'additional-service-checks-v1.json').write_text(json.dumps({'bridge':res,'independent_numerical_crosscheck':checks,'numerical_crosschecks_are_not_proofs':True,'automatic_promotions':0},indent=2)+'\n');print('PASS small-total stop, common-rate invariance, independent original quadrature crosscheck')
