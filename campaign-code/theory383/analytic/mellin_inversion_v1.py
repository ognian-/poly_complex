"""Actual bounded central contour inversion with range and midpoint error."""
from common_v1 import *
from thorin_cut_v1 import H,cells
P=Path(__file__).resolve().parent
N=256;T=4;cut=16;subdivisions=128
cache=[];logmoment=B(0)
for lo,hi in cells(subdivisions,cut):
 a=B(R(ri(lo).lower(),ri(hi).upper()));da=B(ri(hi-lo));rr=B(4)/3*a*a
 w=(-H(a)).exp()*(B.pi()*(-a).exp()).sin()/B.pi();mass=da*2*w/a;lr=rr.log();cache.append((C(mass),C(lr)))
 logmoment+=mass*abs(lr)
eps=B(ri(Q(1,2**cut)));masserr=4*eps+2*(-B(16)).exp()/16**3
logtail=2*eps*(abs((B(4)/3).log())+2*abs(eps.log())+2)+6*(-B(16)).exp()/16**2
V=R(2)+R(logmoment+logtail)
central=R(0);dt=Q(T,N);samples=[]
for i in range(N):
 t=ri((Q(i)+Q(1,2))*dt);I=C(0)
 for mass,lr in cache:I+=mass*(-C(0,B(t))*lr).exp()
 er=R(masserr);I+=C(R(-er.upper(),er.upper()),R(-er.upper(),er.upper()))
 M=C(1,B(t)).gamma()*I;central+=R(M.real())*ri(dt)/R.pi()
 if i in [0,N//2,N-1]:samples.append(dict(t=enc(t),real=enc(M.real()),imag=enc(M.imag())))
miderror=R(T)*ri(dt)*V/(4*R.pi())
k=R.pi()/2
contourtail=(2*R.pi()).sqrt()*(-k*T).exp()/(R.pi()*(1-(-2*R.pi()*T).exp()).sqrt())*(R(T).sqrt()/k+1/(2*R(T).sqrt()*k*k))
error=miderror+contourtail;result=central+R(-error.upper(),error.upper())
out=dict(status='checked-original-Mellin-inversion',clock=2,density_x=1,central_contour_T=T,midpoint_count=N,a_subdivisions=subdivisions,central_integral_with_ordinate_error=enc(central),absolute_log_moment_bound=enc(V),midpoint_error_bound=enc(miderror),explicit_Gamma_contour_tail=enc(contourtail),density_enclosure=enc(result),selected_central_samples=samples,independent_positive_cut_density=json.loads((P/'thorin-positive-output-v1.json').read_text())['density'],automatic_promotions=0)
(P/'mellin-inversion-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['selected_central_samples']},indent=2))
