"""Finite nonzero original RDIC angular witnesses with explicit faithful remainder."""
from common_v1 import *
import json,runpy
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','amplitude'} or d['schema']!='Theory383FiniteAngular-v1':raise ValueError('schema')
 q=rational(d['q']);e=rational(d['amplitude'])
 if not 1<=q<=200 or not 0<e<=Q(1,100):raise ValueError('positive finite amplitude/deck weight')
 a=ri(Q(14979762847,10**10));b=(3-a)/2;ds=[a,b,b];m0=R(1)/(2*ri(Q(3724,3721))**2);M=2
 if min(z.lower() for z in ds)<=2*ri(e).upper():raise ValueError('faithfulness')
 D=sum(z*z.log() for z in ds)/3;J=-sum(z.log() for z in ds)/3;ratio=1+J/D
 S1=sum(1/z for z in ds)/3;S2=sum((z-1)/z**2 for z in ds)/3
 kappa=jet(Q(18)*Q(3724,3721)**2,Q(1),64,24)[0]/jet(3*q,Q(1),64,24)[0]
 de=[z-2*ri(e) for z in ds]
 remainder=ri(e)*M*(sum(abs(z-1)/w**3 for z,w in zip(ds,de))/9+ratio*sum(1/w**2 for w in de)/18)
 coefficient=kappa*sum(1/w for w in de)/3-S2/2-ratio*S1/2+remainder
 Dupper=D+ri(e)**2*4*S1/2+ri(e)**3*8*sum(1/w**2 for w in de)/18
 gap=-ri(e)**2*m0*coefficient/Dupper
 original=json.loads((ROOT/'campaign-code/theory382/analytic/exact-primary-checks-v1.json').read_text())
 scalar=R(ri(Q(original['ratio'][0])).lower(),ri(Q(original['ratio'][1])).upper())
 witness=ratio-gap
 return dict(status='certified-strict-witness' if coefficient.upper()<0 and witness.upper()<scalar.lower() else 'partial-no-certified-descent',a='14979762847/10000000000',amplitude=str(e),q=str(q),density_lower=enc(min(de)),kappa_upper=enc(kappa),entropy_defect_coefficient_upper=enc(coefficient),certified_ratio_upper=enc(witness) if coefficient.upper()<0 else None,scalar_local_minimum_ratio=enc(scalar),descent_gap_lower=enc(scalar-witness),all_nonzero_amplitude_remainders_retained=True,metric='original epsilon=1/4 full metric; f=cos(6pi theta1)-actual mean; E81 retained',optimum_claim=False)
if __name__=='__main__':cli(run)
