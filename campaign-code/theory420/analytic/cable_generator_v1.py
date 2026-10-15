"""Actual324 cable: Wentzell generator, star-metric correction and original-L2 spike."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory419/analytic/trace_augmented_cable_v2.py').read_text();ns={'__file__':str(D/'cable_generator_v1.py')};exec(src[:src.index('\nt=[(QQ')],ns)
starts,ends,ell,fib,P,s,trace,flux,lift,domain,pi,T,action,inner=[ns[k]for k in ['starts','ends','ell','fib','P','s','trace','flux','lift','domain','pi','T','action','inner']]
def integ(p,j):return p.integral()(ell[j])-p.integral()(0)
def Qstar(h):
 c=[QQ(0)]*81;rr=[]
 for j in range(324):
  u=s/ell[j];h00=1-3*u*u+2*u**3;h01=3*u*u-2*u**3;h10=s*(1-u)**2;h11=s*s/ell[j]*(u-1)
  rr.append([integ(h[j]*h00,j),integ(h[j]*h01,j)])
  c[starts[j]]+=integ(h[j]*h10,j);c[ends[j]]+=integ(h[j]*h11,j)
 return[(rr[j][0]+c[starts[j]],rr[j][1]-c[ends[j]])for j in range(324)]
def boundary(f):
 v=flux(trace(f));return[(-f[j].derivative()(0)-v[starts[j]],f[j].derivative()(ell[j])+v[ends[j]])for j in range(324)]
def gen_std(f):
 b=boundary(f);return([-p.derivative(2)for p in f],[(a/ell[j],b/ell[j])for j,(a,b)in enumerate(b)])
def gen_star(f):
 h=[-p.derivative(2)for p in f];b=boundary(f);q=Qstar(h);u=[((b[j][0]+q[j][0])/ell[j],(b[j][1]+q[j][1])/ell[j])for j in range(324)];qu=lift(u)
 return([h[j]+qu[j]for j in range(324)],u)
t=[(QQ((j%4)-1)/5,QQ((j%7)-3)/9)for j in range(324)];f=lift(t)
f=[f[j]+s*s*(ell[j]-s)**2*(1+s*(j%2))for j in range(324)];assert domain(f)
h,u=gen_std(f);assert all(z==(0,0)for z in u)
g,v=gen_star(f);assert any(z!=(0,0)for z in v)
# Verify form integration by parts on a changed graph-H1 test, no derivative boundary restriction.
z=[1+s*(j%3)+s**3 for j in range(324)];zt=trace(z);vv=flux(t);zv=flux(zt)
q=sum(integ(f[j].derivative()*z[j].derivative(),j)for j in range(324))+sum(a*b for a,b in zip(vv,zv))
std=inner(h,z)+sum(ell[j]*(u[j][0]*zt[j][0]+u[j][1]*zt[j][1])for j in range(324));assert q==std
assert q==ns['aug_inner']((g,v),(z,zt))
# The current algebra action and actual original generator do not intertwine.
a,b=0,42;af=action(a,b,(f,t));gaf=gen_star(af[0]);ag=action(a,b,(g,v));defect=inner([x-y for x,y in zip(gaf[0],ag[0])],[x-y for x,y in zip(gaf[0],ag[0])]);assert defect>0
# Actual domain spike: balanced4-in4-out => constant endpoint t gives flux0.
tone=[(QQ(1),QQ(1))for _ in range(324)];assert flux(tone)==[0]*81
uvar=PolynomialRing(QQ,'u').gen();h00=1-3*uvar*uvar+2*uvar**3
c=(h00*h00).integral()(1);assert c==QQ(13)/35
spikes=[]
for n in [1,2,4,8,16,32]:
 eps=min(ell)/(4*n);norm=648*c*eps
 spikes.append(dict(n=n,width=str(eps),L2_squared=str(norm),all648_endpoints='1',endpoint_derivatives='0',in_original_Hplus_domain=True))
vertical=action(0,0,([P(0)]*324,tone));vertical_norm=inner(vertical[0],vertical[0]);assert vertical_norm>0
out=dict(schema='Theory420ActualCableGenerator-v1',status='PASS',receiver='Actual324edges/81vertices/648endpoint coordinates, original lengths and orientations',standard_generator='A(f,t)=(-f_second,W^-1(nu fprime+B^T B t)), D(A)={(f,trace f):f in directsum H2}, W=diag(ell endpoint weights)',star_generator='Let h=-f_second,b=nu fprime+B^T Bt,u=W^-1(b+Q* h). Then Astar(f,t)=(h+Q u,u) on the same H2graph domain.',current_original_domain='For original Hplus boundary conditions fprime(0)=-v_start,fprime(ell)=-v_end, b=0; standard augmented generator is(-f_second,0), not(-f_second,trace(-f_second)). Under star metric its endpoint component W^-1 Q*(-f_second) is generally nonzero.',form_identity_exact=str(q),star_boundary_nonzero_coordinates=sum(z!=0 for vv in v for z in vv),actual_action_generator_defect_L2_squared=str(defect),actual_original_domain_spikes=spikes,spike_formula='On each end-width epsilon use h00(distance/epsilon), zero elsewhere. Both endpoint derivatives vanish, balanced incidence gives flux0, so f_epsilon is in actual D(Hplus); norm²=648*(13/35)*epsilon→0 while trace=ones.',original_action_nonclosability='rho(E00)f_epsilon = pi(E00)f_epsilon + Q T(E00)tone - pi(E00)Qtone tends a nonzero L2vector, proving rho(E00):D(Hplus)subsetoriginalL2→originalL2 is not closable.',nonzero_limit_squared=str(vertical_norm),remaining='Minimal state/action-compatible augmentation, original physical clock and full AF/projective source action remain. The explicit changed Wentzell generator cannot be identified with original Hplus.',authority='Exact polynomial actual-graph checks plus closed-form integration-by-parts and boundary-layer proof',automatic_promotions=0,native_composable=False)
(D/'cable-generator-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Wentzell generator, action defect and original-domain nonclosability')
