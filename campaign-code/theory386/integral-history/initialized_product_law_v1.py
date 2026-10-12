"""Lazy exact cylinders of an infinite initialized Bernoulli work tape."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import runpy,json,sys,argparse,copy
D=Path(__file__).resolve().parent;V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine']
def execute(z):
 if type(z)is not dict or set(z)!={'schema','probability','steps','event'}or z['schema']!='InfiniteRecorderCylinderInput-v1':raise ValueError('Exact InfiniteRecorderCylinderInput-v1')
 pp,n,event=z['probability'],z['steps'],z['event']
 if type(pp)is not list or len(pp)!=2 or any(type(a)is not int for a in pp)or not 0<pp[0]<pp[1]<=1000:raise ValueError('Strict Bernoulli rational denominator<=1000')
 if type(n)is not int or not 1<=n<=24 or type(event)is not list or len(event)>4 or any(type(x)is not list or len(x)!=2 or type(x[0])is not int or abs(x[0])>24 or type(x[1])is not int or x[1]not in(0,1)for x in event)or len({x[0]for x in event})!=len(event):raise ValueError('steps1..24,atmost4distinctinitialbitconditions')
 p=Q(*pp);mass=Q(1);initial={}
 for k,a in event:initial[k]=a;mass*=p if a else 1-p
 states=[dict(initial=initial,mass=mass,head=0,control='S:p',work={},history={2:'P'},marks={},records=[])];levels=[]
 for step in range(n+1):
  assert sum(s['mass']for s in states)==mass
  coarse=defaultdict(Q)
  for s in states:coarse[s['control']]+=s['mass']
  levels.append(dict(step=step,cylinder_count=len(states),total=str(mass),coarse_control_mass={k:str(v)for k,v in sorted(coarse.items())}))
  if step==n:break
  nexts=[]
  for s in states:
   if s['control']=='S:h':nexts.append(s);continue
   k=s['head'];choices=[s]
   if k not in s['initial']and k not in s['work']:
    choices=[]
    for a in(0,1):
     t=copy.deepcopy(s);t['initial'][k]=a;t['mass']*=p if a else 1-p;choices.append(t)
   for t in choices:
    a=t['work'].get(k,t['initial'].get(k));symbol=[str(a),t['history'].get(k,'E'),t['marks'].get(k,0)];tr=V['transition'](M,t['control'],symbol);t['records'].append(dict(control=t['control'],head=k,read=symbol,rule=tr['rule']));t['work'][k]=int(tr['symbol'][0]);t['history'][k]=tr['symbol'][1];t['marks'][k]=tr['symbol'][2];t['head']+=tr['direction'];t['control']=tr['control'];nexts.append(t)
  states=nexts
  if len(states)>4096:raise ValueError('4096lazycylinderbound')
 out=[]
 for s in states:out.append({k:v for k,v in s.items()if k!='mass'}|dict(mass=str(s['mass']),unrevealed_tail='IndependentBernoulli(p)onallunqueriedinitialcoordinates;historyandmarksinitiallyE,0exceptfrontier2.'))
 collisions=[]
 for i,s in enumerate(states):
  for j,t in enumerate(states[:i]):
   if s['control']==t['control']and s['records']!=t['records']:
    collisions.append(dict(first=j,second=i,common_control=s['control'],different_full_history=True));break
  if collisions:break
 return dict(schema='InfiniteRecorderCylinderResult-v1',status='checked',machine=M,initial_probability_of_work1=str(p),steps=n,initial_event=event,event_mass=str(mass),levels=levels,terminal_cylinders=out,coarse_history_collision=collisions,complete_infinite_law='PushforwardofproductBernoulli(p)^Zthroughliteralinitializedsevenrulemap;terminalstatesabsorbed. Everyfinitehorizonqueriesfinitelymanyinitialbits,so displayedlazycylinderspartitionthecommoninitialevent.',infinite_codes='Odd-digitbaseBseriesconvergesabsolutely;depthLtailuncertainty<=B^-L. Randomworktailsaregenerallynotrationalblank-tailcodes.',stationary=False,physical_randomness_supplied=False,automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input');a=p.parse_args()
 try:
  if a.input:
   p=Path(a.input)
   if p.stat().st_size>5000:raise ValueError('5000bytebound')
   print(json.dumps(execute(json.loads(p.read_text()))));sys.exit(0)
  rows=[execute(dict(schema='InfiniteRecorderCylinderInput-v1',probability=[2,5],steps=n,event=e))for n,e in[(18,[]),(20,[[0,1],[2,0]])]];(D/'initialized-product-law-v1.json').write_text(json.dumps(rows,indent=2));print([(x['steps'],x['levels'][-1]['cylinder_count'],x['event_mass'])for x in rows])
 except(ValueError,KeyError,TypeError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));sys.exit(2)
