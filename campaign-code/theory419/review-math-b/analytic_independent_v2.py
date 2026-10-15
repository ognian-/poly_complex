"""Changed independent analytic controls; no producer output is rewritten."""
from sage.all import *
from pathlib import Path
import json, importlib.util, itertools
import mpmath as mp
from fractions import Fraction
D=Path(__file__).parent
out={'schema':'Theory419IndependentMathBAnalytic-v1','automatic_promotions':0,'checks':{}}

# The observer certificate must compare raw noise with the raw, not preconditioned, image radius.
N=QQ(16623);H=QQ(640);rad=1/(32*N*H);eta=QQ(24)/10**14
assert eta<rad/2 and N*eta>rad/2
out['checks']['observer_failure']={'N':str(N),'H':str(H),'parameter_radius':str(rad),'preconditioned_observation_radius':str(rad/2),'sufficient_raw_observation_radius':str(rad/(2*N)),'published_six_sigma_eta':str(eta),'published_raw_test_passes':True,'required_preconditioned_test_fails':True,'overrun_ratio':str(2*N*eta/rad),'valid_smaller_noise_scale':'sigma_i=k_i*10^-15, k_i in {1,2,3,4}; then 6 max sigma <= r/(2N)','Gaussian_tail_bound_unchanged':'8 exp(-18)','Fisher_matrices_unchanged_as_declared_experiments':True}
assert QQ(24)/10**15<rad/(2*N)

# Independently solve each Hermite lift by its four linear endpoint equations.
base=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'))
ell=list(map(QQ,base['lengths']));starts=base['edge_starts'];ends=base['edge_ends'];fib=base['outgoing_fibers']
P=PolynomialRing(QQ,'x');x=P.gen()
def lift(t):
    flux=[QQ(0)]*81
    for j,(a,b) in enumerate(t):flux[starts[j]]-=a;flux[ends[j]]+=b
    result=[]
    for j,(a,b) in enumerate(t):
        L=ell[j];M=matrix(QQ,[[1,0,0,0],[1,L,L*L,L**3],[0,1,0,0],[0,1,2*L,3*L*L]])
        c=M.solve_right(vector(QQ,[a,b,-flux[starts[j]],-flux[ends[j]]]))
        result.append(P(list(c)))
    return result
def transport(a,b,fs,ts):
    of=[P(0)]*324;ot=[(QQ(0),QQ(0))]*324
    for target,source in zip(fib[a],fib[b]):
        c=QQ(ell[source]/ell[target]).sqrt();assert c in QQ
        of[target]=c*fs[source](x*ell[source]/ell[target]);ot[target]=tuple(c*z for z in ts[source])
    return of,ot
def act(a,b,pair):
    f,t=pair;q=lift(t);rf,rt=transport(a,b,[u-v for u,v in zip(f,q)],t);qt=lift(rt)
    return [u+v for u,v in zip(rf,qt)],rt
def scalar(a,b):
    f,t=a;g,u=b;q=lift(t);v=lift(u)
    val=sum(((fi-qi)*(gi-vi)).integral()(L)-((fi-qi)*(gi-vi)).integral()(0) for fi,qi,gi,vi,L in zip(f,q,g,v,ell))
    return val+sum(L*(aa*cc+bb*dd) for L,(aa,bb),(cc,dd) in zip(ell,t,u))
t=[(QQ(i%11-5)/17,QQ(i%13-6)/19) for i in range(324)]
u=[(QQ(i%5-2)/7,QQ(i%17-8)/23) for i in range(324)]
f=[x**(i%3)+i%7 for i in range(324)];g=[2*x**(i%4)-i%9 for i in range(324)]
for a,b,c in [(3,17,69),(27,61,10),(80,1,52)]:
    assert act(a,b,act(b,c,(f,t)))==act(a,c,(f,t))
    assert scalar(act(a,b,(f,t)),(g,u))==scalar((f,t),act(b,a,(g,u)))
out['checks']['cable']={'changed_actual_matrix_units':[[3,17,69],[27,61,10],[80,1,52]],'lift_reconstruction':'Independent four-equation exact Hermite solve on all324 actual edges','composition_and_star':True,'authority':'Bounded changed endpoint carrier only; original L2 forgetful nonintertwining retained.'}
print('PASS cable',flush=True)

# Independent Mellin kernel identity against direct quadrature, plus a hostile analytic ball.
mp.mp.dps=60
kernel_checks=[]
for a,b,r in [(mp.mpf('1.7'),mp.mpc('.8','.4'),mp.mpf('1.3')),(mp.mpf('2.3'),mp.mpc('1.2','-.7'),mp.mpf('5'))]:
    direct=mp.quad(lambda s:s**(a-1)*(r-s)**(b-1),[0,1])
    formula=r**(b-1)*mp.hyp2f1(a,1-b,a+1,1/r)/a
    err=abs(direct-formula);assert err<mp.mpf('1e-50')
    kernel_checks.append({'a':str(a),'b':str(b),'r':str(r),'error':str(err)})
spec=importlib.util.spec_from_file_location('reviewed_mellin','campaign-code/theory419/analytic/general_selected_mellin_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
bad=m.C(m.R(0,m.QQ(1)/10));rejected=m.kernel_high(bad,m.C(QQ(3)/2),m.C(QQ(1)/2,QQ(1)/3),True)
assert not (rejected.real().is_finite() and rejected.imag().is_finite())
good=m.kernel_high(m.C(m.R(2).log()),m.C(QQ(3)/2),m.C(QQ(1)/2,QQ(1)/3),True);assert (good.real().is_finite() and good.imag().is_finite())
out['checks']['mellin']={'independent_kernel_quadrature_diagnostics':kernel_checks,'branch_crossing_ball_rejected':True,'interior_ball_accepted':True,'numerical_scope':'Diagnostics verify the new reduction and guard; the finite-clock requested-error enclosure remains the reviewed Arb computation, not a newly independent full quadrature certificate.'}

# Check the Gaussian event probability independent of the corrected inverse-radius condition.
mp.mp.dps=50
assert 8*mp.exp(-18)<mp.mpf('1.22e-7')
out['checks']['Gaussian_union_bound']={'value':str(8*mp.exp(-18)),'scope':'Union event only; the failed inverse radius comparison above is separate.'}
(D/'analytic-independent-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS analytic changed controls; observer publication blocker recorded',flush=True)
