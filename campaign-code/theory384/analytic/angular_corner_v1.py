"""Original angular finite-amplitude threshold and explicit M3 x M2 corner."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3]
old=runpy.run_path(str(ROOT/'campaign-code/theory383/analytic/angular_finite_v1.py'))['run']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','amplitude','ancilla_weight'} or d['schema']!='Theory384AngularCorner-v1':raise ValueError('schema')
 q=rational(d['q']);e=rational(d['amplitude']);s=rational(d['ancilla_weight'])
 if not 1<=q<=200 or not 0<e<=Q(1,100) or not Q(1,4)<=s<=Q(7,4) or s==1:raise ValueError('faithful noncommuting corner guards')
 angular=old(dict(schema='Theory383FiniteAngular-v1',q=str(q),amplitude=str(e)))
 a=ri(Q(14979762847,10**10));b=(3-a)/2;sig=[ri(s),2-ri(s)];diag=[v*t for v in [a,b,b] for t in sig];logs=[z.log() for z in diag];D0=sum(diag[i]*(logs[i]-sig[i%2].log()) for i in range(6))/6
 J0=-sum(sig[i%2]*(logs[i]-sig[i%2].log()) for i in range(6))/6;D=D0;J=J0;bkm=R(0)
 for i,j in [(0,3),(1,2)]:
  x,y=diag[i],diag[j];rad=((x-y)**2+4*ri(e)**2).sqrt();lp=(x+y+rad)/2;lm=(x+y-rad)/2
  if lm.lower()<=0:raise ValueError('positive density')
  # diag log of the exact 2x2 block; no scalar replacement of modular weights.
  center=(lp.log()+lm.log())/2;diff=(lp.log()-lm.log())/(2*rad)
  li=center+(x-y)*diff;lj=center-(x-y)*diff
  D+=(lp*lp.log()+lm*lm.log()-x*x.log()-y*y.log())/6
  J-=(sig[i%2]*(li-x.log())+sig[j%2]*(lj-y.log()))/6
  bkm+=(2/R(min(x.lower(),y.lower()),max(x.upper(),y.upper())) if 0 in (x-y) else 2*(x.log()-y.log())/(x-y))/6
 return dict(status='checked-angular-and-noncommuting-corner',angular=angular,corner_relative_entropy=enc(D),corner_normalized_production=enc(D+J),corner_ratio=enc(1+J/D),scalar_base_ratio=enc(1+J0/D0),noncommuting_BKM_hessian=enc(bkm),commutator_entry_abs=str(e*abs(2*s-2)),reference='E81 first M3 twirl, retained M2 state diag(s,2-s), normalized matrix trace',corner_is_genuinely_noncommuting=True,global_or_complete_optimum=False)
if __name__=='__main__':cli(run)
