"""Independent reviewer correction: assign nonmutating Sage add_error returns. Original sealed source preserved."""
from pathlib import Path
from sage.all import QQ,RealBallField,RealIntervalField
import json
D=Path(__file__).parent;B=RealBallField(180);R=RealIntervalField(170)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
rows=[];lam=QQ(17)/10
for t in [QQ(1)/10**6,QQ(1)/1000,QQ(1)/10,QQ(1)]:
 q=(-B(lam*t)).exp();a=(1+2*q)/9;b=(1-q)/9
 entropy=3*a*(9*a).log()+6*b*(9*b).log();production=2*lam*q/3*((1+2*q)/(1-q)).log()
 assert b>0 and production>0
 rows.append({'t':str(t),'relative_floor':enc(b),'pinching_only_conditional_entropy':enc(entropy),'production':enc(production),'initial_entropy_loss':enc(B(3).log()-entropy)})
out={'schema':'Theory397NoInitialRelativeFloor-v1','tests':[35,34],'receiver':'Same original scalar critical-log cusp g and scalar Psi semigroup; M9 with three M3 diagonal-block pinching. R0=|plus3><plus3| tensor I3/3, rank3, U(x)=diag(exp(i k f(x))) on sector factor. rho0=g U R0 U*/Z.','initial_floor':'0 exactly','initial_conditional_entropy':'log3 exactly','evolution':'rho_t=q P_t(gR)/Z+(1-q) g_t I9/(9Z), q=exp(-lambda t). Because E R=I9/9, R_t>=((1-q)/9)I for every t>0, but no lower bound uniform down to0.','continuity_without_floor':'For positive finite-matrix densities of total trace1, homogeneous conditional entropy Q(X)=TrXlog(dX/trX) is L1 continuous: split trace masses and use eigenvalue l1 contraction plus modulus eta log(d/eta)+eta. Uniform semigroup L1 contraction gives uniform cap convergence without any initial spectral floor.','production':'On[delta,T], floor(1-exp(-lambda delta))/9 and positive-time L1 Psi-domain justify actual jump plus pinching identity. Conditional entropy continuity sendsdelta to0. No initial dissipation atom, and inherited scalar production completes the original nonfactorizing cusp identity.','new_initial_layer':'The pinching-only subcase has production (2 lambda q/3) log((1+2q)/(1-q))~(2lambda/3)log(3/(lambda t)); infinite derivative at0, integrable loss O(t log(1/t)).','rows':rows,'hostiles':['Initial log rho0 is not bounded: differentiating at0 is not licensed.','Pinching into fewer than enough full-rank blocks may fail positive-time relative floor.','This finite M9 family does not identify an original infinite deck/core or arbitrary infinite-dimensional LlogL state.'],'automatic_promotions':0,'native_composition':False}
(D/'corrected-floorless-entropy-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
# Direct bilateral heat sum, independent of continuation service.
a=QQ(26)/5;c=QQ(46)/5;delta=QQ(6)/5
M=80;K=8
def phi(tau,u):
 val=sum((B(tau)*B(6)**k)**2*(-B(u*tau)*B(6)**k).exp() for k in range(-M,K+1))
 left=B(tau)**2*B(36)**(-M)/35
 first=(B(tau)*B(6)**(K+1))**2*(-B(u*tau)*B(6)**(K+1)).exp()
 ratio=36*(-5*B(u*tau)*B(6)**(K+1)).exp()
 val=val.add_error(left+first/(1-ratio));return val
heat=[]
for tau in [QQ(1),QQ(3)/2,QQ(2),QQ(3),QQ(6)]:
 pp=419004*(3*phi(tau,a)+32*phi(tau,c));heat.append({'phase_tau':str(tau),'leading_t2_heat':enc(pp)})
assert R(*map(QQ,heat[0]['leading_t2_heat'])).overlaps(R(*map(QQ,heat[-1]['leading_t2_heat'])))
assert not R(*map(QQ,heat[0]['leading_t2_heat'])).overlaps(R(*map(QQ,heat[2]['leading_t2_heat'])))
out={'schema':'Theory397ActualShiftedHeatLogPeriod-v1','tests':[64,59,62],'actual_spectrum':'b_n=(26*6^n-6)/5 with419004*3*36^n; t_n=(46*6^n-6)/5 with419004*32*36^n; finite314568at4; subtract kernel104436.','leading':'TrH exp(-tS)-104436 = e^(6t/5)t^-2 Phi(t)+314568e^-4t-e^(6t/5)419004 sum_(u=a,c)m_u sum_l>=0 (-u t)^l/(l!(6^(l+2)-1)).','Phi':'419004 sum_(u=a,c)m_u sum_(k in Z)(t6^k)^2 exp(-u t6^k), Phi(6t)=Phi(t).','convergence':'Bilateral series normally converges on compact positive t intervals. The analytic correction entire; direct geometric-Taylor interchange follows absolute convergence.','nonconstant':'Fourier coefficients proportional Gamma(2+i omega k)*(3 a^(-2-i omega k)+32 c^(-2-i omega k))/log6, omega=2pi/log6. Unequal amplitudes3/a² and32/c² exclude cancellation for every nonzero k. Therefore t² heat has no limit as t tends0.','changed_phase_checks':heat,'left_tail_bound':'tau²36^-80/35','right_tail_bound':'first omitted term/(1-36 exp(-5u tau6^9))','guard':'Hilbert multiplicity trace only; neither PF state nor original geometric heat identification. Root owns strict zeta continuation and second-producer services.','automatic_promotions':0,'native_composition':False}
(D/'corrected-logperiodic-heat-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('rank3 floorless entropy4times; logperiodic heat5phases')
