"""Actual full-metric angular expectation: interval energy plus spectral variance."""
from common_v1 import *
import runpy,itertools
ROOT=Path(__file__).resolve().parents[3];jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','subdivisions','amplitude'} or d['schema']!='Theory386AngularExpectation-v1':raise ValueError('schema')
 q=rational(d['q']);n=integer(d['subdivisions'],4,20);e=rational(d['amplitude'])
 if not 4<=q<=6 or not 0<e<=Q(1,10000):raise ValueError('original local crossing window')
 num=R(0);den=R(0)
 for cells in itertools.product(range(n),repeat=3):
  angles=[2*R.pi()*R(ri(Q(j,n)).lower(),ri(Q(j+1,n)).upper()) for j in cells];zs=[C(0,B(v)).exp()/64 for v in angles];h=1+sum(zs);aa=[z/h for z in zs];S=[[R((aa[i]*aa[j].conjugate()).real()) for j in range(3)]for i in range(3)]
  determinant_minus_one=sum(S[i][i] for i in range(3))+sum(S[i][i]*S[j][j]-S[i][j]**2 for i in range(3) for j in range(i+1,3));mu=(1+determinant_minus_one).sqrt();dm=determinant_minus_one/(mu+1)
  adjminus=S[1][1]+S[2][2]+S[1][1]*S[2][2]-S[1][2]**2
  num+=angles[0].cos()**2*(adjminus-dm)/mu;den+=angles[0].sin()**2*dm
 energy=9*(R(QQ(1)/2)+num/n**3)/(R(QQ(1)/2)+den/n**3)
 C0=ri(Q(3724,3721));D=ri(Q(7445,7442));gap=9/(C0*D**2)
 derivativeH=12*R.pi()*R(3).sqrt()/3721*(1+R(3).sqrt()/61)
 residual=9*ri(Q(3,3721))+ri(Q(3,2))/R.pi()*ri(Q(15,2))*derivativeH
 variance=2*D*residual**2;error=variance/(4*gap**2)
 low=jet(Q(str(energy.lower().exact_rational())),Q(1),64,24)[0]-error;high=jet(Q(str(energy.upper().exact_rational())),Q(1),64,24)[0];lam=jet(3*q,Q(1),64,24)[0]
 kl=low/lam;ku=high/lam;a=ri(Q(14979762847,10**10));b=(3-a)/2;ds=[a,b,b];D0=sum(z*z.log() for z in ds)/3;J0=-sum(z.log() for z in ds)/3;ratio=1+J0/D0;S1=sum(1/z for z in ds)/3;S2=sum((z-1)/z**2 for z in ds)/3;threshold=(ratio+S2/S1)/2
 rs=[z-ri(e) for z in ds];coef=ku*sum(1/z for z in rs)/3-S2/2-ratio*S1/2+ri(e)*(sum(abs(z-1)/r**3 for z,r in zip(ds,rs))/9+ratio*sum(1/r**2 for r in rs)/18)
 return dict(status='checked-original-fullmetric-spectral-expectation',actual_Rayleigh=enc(energy),actual_original_clock_expectation=[enc(low)[0],enc(high)[1]],spectral_variance_bound=enc(variance),clock_Jensen_remainder=enc(error),fullmetric_gap_lower=enc(gap),kappa=[enc(kl)[0],enc(ku)[1]],Hessian_threshold=enc(threshold),Hessian_sign='positive' if kl.lower()>threshold.upper() else 'negative' if ku.upper()<threshold.lower() else 'unresolved',finite_amplitude_upper_defect=enc(coef),finite_descent_certified=bool(coef.upper()<0),quadrature='interval range integration of ONLY full metric corrections; flat sine/cosine averages1/2 exact',original_cyclic_pinching_reference=True,global_optimum=False)
if __name__=='__main__':cli(run)
