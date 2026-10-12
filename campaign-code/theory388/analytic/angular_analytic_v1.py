"""Independent analytic-strip periodic quadrature remainder for actual angular energy."""
from common_v1 import *
import runpy,itertools
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 strict(d,'schema q subdivisions amplitude','Theory388AngularAnalytic-v1');q=rational(d['q']);N=integer(d['subdivisions'],8,32);e=rational(d['amplitude'])
 if not 4<=q<=6 or not 0<e<=Q(1,10000):raise ValueError('original crossing and small perturbation')
 num=R(0);den=R(0)
 for cells in itertools.product(range(N),repeat=3):
  angles=[2*R.pi()*ri(Q(j,N))for j in cells];z=[C(0,B(v)).exp()/64 for v in angles];h=1+sum(z);aa=[v/h for v in z];S0=[[R((aa[i]*aa[j].conjugate()).real())for j in range(3)]for i in range(3)];dd=sum(S0[i][i]for i in range(3))+sum(S0[i][i]*S0[j][j]-S0[i][j]**2 for i in range(3)for j in range(i+1,3));mu=(1+dd).sqrt();dm=dd/(mu+1);adj=S0[1][1]+S0[2][2]+S0[1][1]*S0[2][2]-S0[1][2]**2;num+=angles[0].cos()**2*(adj-dm)/mu;den+=angles[0].sin()**2*dm
 s=ri(Q(1,841));D=3*s+6*s*s;dm_bound=D/(1+(1-D).sqrt());Mn=ri(Q(25,16))*(2*s+2*s*s+dm_bound)/(1-D).sqrt();Md=ri(Q(25,16))*dm_bound;alias=((1+ri(Q(1,2**N)))/(1-ri(Q(1,2**N))))**3-1;en=Mn*alias;ed=Md*alias;num=num/N**3+R(-en.upper(),en.upper());den=den/N**3+R(-ed.upper(),ed.upper());energy=9*(R(QQ(1)/2)+num)/(R(QQ(1)/2)+den)
 C0=ri(Q(3724,3721));D0=ri(Q(7445,7442));gap=9/(C0*D0**2);dh=12*R.pi()*R(3).sqrt()/3721*(1+R(3).sqrt()/61);res=9*ri(Q(3,3721))+ri(Q(3,2))/R.pi()*ri(Q(15,2))*dh;var=2*D0*res**2;err=var/(4*gap**2);low=jet(Q(enc(energy)[0]),Q(1),128,28)[0]-err;high=jet(Q(enc(energy)[1]),Q(1),128,28)[0];lam=jet(3*q,Q(1),128,28)[0];kap=R(low.lower(),high.upper())/lam;a=ri(Q(14979762847,10**10));b=(3-a)/2;ds=[a,b,b];Drel=sum(z*z.log()for z in ds)/3;J=-sum(z.log()for z in ds)/3;ratio=1+J/Drel;S1=sum(1/z for z in ds)/3;S2=sum((z-1)/z**2 for z in ds)/3;th=(ratio+S2/S1)/2
 return dict(status='checked-analytic-strip-angular-quadrature',q=str(q),actual_Rayleigh=enc(energy),numerator_quadrature_error=enc(en),denominator_quadrature_error=enc(ed),strip_width='log2 in each complex angular variable; poles excluded by |h±|>=29/32',Fourier_alias_bound='M[((1+2^-N)/(1-2^-N))^3-1]',clock_Jensen_remainder=enc(err),kappa=enc(kap),threshold=enc(th),sign='positive'if kap.lower()>th.upper()else'negative'if kap.upper()<th.lower()else'unresolved',same_original_metric_and_clock=True,independent_quadrature_remainder=True)
if __name__=='__main__':cli(run)
