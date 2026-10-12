"""Checked local typed producer-observer composition; no registry-native admission."""
from common_v1 import *
import runpy,sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory383/analytic'))
producer=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/independent_thorin_v1.py'))['run']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','producer','kernel_weights','ports'} or d['schema']!='Theory384SteinCompose-v1':raise ValueError('schema')
 if d['ports']!={'source':'DeclaredIndependentProductBitLaw','producer':'OriginalU2ThorinPair','observer':'BoundedDampedPSD'}:raise ValueError('typed stochastic port mismatch')
 p=d['producer'];weights=list(map(rational,d['kernel_weights']))
 if not isinstance(p,dict) or len(weights)!=len(p.get('observers',[])) or not all(0<w<=8 for w in weights):raise ValueError('positive kernel weights')
 o=producer(p);stat=R(0);err=R(0);rows=[]
 for w,r in zip(weights,o['features']):
  hx=R(ri(Q(r['left'][0])).lower(),ri(Q(r['left'][1])).upper());hy=R(ri(Q(r['right'][0])).lower(),ri(Q(r['right'][1])).upper());bound=R(ri(Q(r['feature_bound'][0])).lower(),ri(Q(r['feature_bound'][1])).upper());le=R(ri(Q(r['per_leg_bias_bound'][0])).lower(),ri(Q(r['per_leg_bias_bound'][1])).upper());stat+=ri(w)*hx*hy;err+=2*ri(w)*bound*le
  rows.append(dict(weight=str(w),damping=r['damping'],envelope=r['feature_bound']))
 return dict(status='checked-local-typed-composition',producer_output=o,weighted_PSD_statistic=enc(stat),expected_cross_error=enc(err),kernel=rows,registered_native_ports=0,local_callable_composition=True,independence='two disjoint indexed source families remains a mathematical external premise',finite_feature_identification=False)
if __name__=='__main__':cli(run)
