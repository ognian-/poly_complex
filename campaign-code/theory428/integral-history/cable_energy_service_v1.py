from sage.all import *
from pathlib import Path
import json,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(D/'cable_energy_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('cases=[]')],ns);P,integ,form,ball,RB=[ns[k]for k in ['P','integ','form','ball','RB']]
def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','cochain','claim'}or q['schema']!='Theory428EnergyCableRequest-v1'or q['receiver']!='original324-cochain-energy-adapted-Hplus'or q['claim']!='readout-preserving-trial':raise ValueError('exact receiver and scoped claim')
 terms=q['cochain']
 if type(terms)is not list or not 1<=len(terms)<=324 or any(type(t)is not list or len(t)!=2 or type(t[0])is not int or not 0<=t[0]<324 or type(t[1])is not int or not 0<abs(t[1])<=100 for t in terms)or [t[0]for t in terms]!=sorted(set(t[0]for t in terms)):raise ValueError('nonzero sorted sparseintegralcochain')
 p=D/'cable-energy-output-v1.json';pins=json.load(open(D/'service-pins-v1.json'));assert hashlib.sha256(p.read_bytes()).hexdigest()==pins[p.name]['sha256'],'changedenergy witness'
 data=json.loads(p.read_bytes());lookup={QQ(z['ell']):z for z in data['cases']};energy=RB(0);norm=QQ(0);old=RB(0)
 for e,c in terms:
  w=1+QQ(e%3)/5;u=QQ(c)/w;L=w**-2;r=lookup[L];N=QQ(r['normalizer_squared']);f=P(r['shape']);f0=P(r['old_shape']);energy+=RB(u*u)*ball(form(f,f,L),L)/RB(N);old+=RB(u*u)*ball(form(f0,f0,L),L)/RB(N);norm+=u*u*QQ(r['norm_ratio'])
 assert old-energy>0
 return dict(status='PASS',full_energy_ball=str(energy),norm_squared=str(norm),Rayleigh_ball=str(energy/RB(norm)),old_energy_ball=str(old),strict_improvement_ball=str(old-energy),all85_old_readouts_preserved=True,full_flux_derivative_domain=True,norm_isometry=False,generator_intertwiner=False,automatic_promotions=0)
if __name__=='__main__':
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate')
    d[k]=v
   return d
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>10000:raise ValueError('size cap')
  q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));o=execute(q)
 except(ValueError,KeyError,TypeError,OSError,AssertionError)as e:o=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(o))
