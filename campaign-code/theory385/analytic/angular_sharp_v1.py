"""Actual original angular spectral bracket and a different noncommuting corner."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3]
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','amplitude','ancilla_weight'} or d['schema']!='Theory385SharpAngular-v1':raise ValueError('schema')
 q=rational(d['q']);e=rational(d['amplitude']);s=rational(d['ancilla_weight'])
 if not 1<=q<=200 or not 0<e<=Q(1,100) or not Q(1,4)<=s<=Q(7,4) or s==1:raise ValueError('faithful noncommuting bounds')
 C0=Q(3724,3721);a=ri(Q(14979762847,10**10));b=(3-a)/2;ds=[a,b,b];D0=sum(x*x.log() for x in ds)/3;J0=-sum(x.log() for x in ds)/3;R0=1+J0/D0;S1=sum(1/x for x in ds)/3;S2=sum((x-1)/x**2 for x in ds)/3;threshold=(R0+S2/S1)/2
 lam=jet(3*q,Q(1),64,24)[0];kl=jet(Q(9)/C0**4,Q(1),64,24)[0]/lam;ku=jet(Q(9)*C0**3,Q(1),64,24)[0]/lam
 # f=sin(6pi theta1) has exact zero mean by conjugation, norm<=1.
 rs=[x-ri(e) for x in ds];coef=ku*sum(1/x for x in rs)/3-S2/2-R0*S1/2+ri(e)*(sum(abs(x-1)/y**3 for x,y in zip(ds,rs))/9+R0*sum(1/y**2 for y in rs)/18)
 # New single pair lies inside repeated-b eigenspace; sigma is nontrivial.
 sig=[ri(s),2-ri(s)];x=b*sig[0];y=b*sig[1];rad=((x-y)**2+4*ri(e)**2).sqrt();lp=(x+y+rad)/2;lm=(x+y-rad)/2
 if lm.lower()<=0:raise ValueError('positive corner')
 li=(lp.log()+lm.log())/2+(x-y)*(lp.log()-lm.log())/(2*rad);lj=(lp.log()+lm.log())/2-(x-y)*(lp.log()-lm.log())/(2*rad)
 D=D0+(lp*lp.log()+lm*lm.log()-x*x.log()-y*y.log())/6;J=J0-(sig[0]*(li-x.log())+sig[1]*(lj-y.log()))/6
 return dict(status='checked-actual-spectral-bracket',actual_angular_kappa_interval=[enc(kl)[0],enc(ku)[1]],actual_Hessian_threshold=enc(threshold),actual_Hessian_sign='positive' if kl.lower()>threshold.upper() else 'negative' if ku.upper()<threshold.lower() else 'unresolved',finite_amplitude_upper_defect=enc(coef),finite_descent_certified=bool(coef.upper()<0),noncommuting_pair=[2,5],commutator_entry_abs=str(e*abs(2*s-2)),corner_ratio=enc(1+J/D),base_ratio=enc(R0),corner_difference=enc(1+J/D-R0),full_metric_retained=True,reference='actual E81 first M3 twirl; partial trace of cross-first-index perturbation zero',global_optimum=False)
if __name__=='__main__':cli(run)
