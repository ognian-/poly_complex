"""Energy-adapted original full-domain polynomial cable map, fixed old readout."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];P=PolynomialRing(QQ,'x');x=P.gen();RB=RealBallField(224)
def integ(p,L):return sum(c*L**(i+1)/(i+1)for i,c in enumerate(p))
def potential(p,L):
 q,r=p.quo_rem((1+x)**2);a=r[1];b=r[0]-a
 return (integ(p,L)-integ(q,L)-b*(1-1/(1+L)))/4,-a/4

def form(p,q,L):
 a,b=potential(p*q,L);return a+integ(p.derivative()*q.derivative(),L),b

def ball(v,L):return RB(v[0])+RB(v[1])*RB(1+L).log()
cases=[]
for L in [QQ(1),QQ(25)/36,QQ(25)/49]:
 f=x*x*(L-x)**2;N=integ(f*f,L);v=[f*(x/L)**k for k in [1,2]];v=[z-f*integ(f*z,L)/N for z in v];assert all(integ(f*z,L)==0 for z in v)
 K=matrix(RB,[[ball(form(a,b,L),L)for b in v]for a in v]);rhs=vector(RB,[ball(form(f,a,L),L)for a in v]);sol=-K.inverse()*rhs;aq=[QQ(round(float(z)*10**8))/10**8 for z in sol];F=f+sum((a*z for a,z in zip(aq,v)),P(0))
 old=ball(form(f,f,L),L)/RB(N);new=ball(form(F,F,L),L)/RB(N);norm=integ(F*F,L)/N;assert old-new>0 and norm>1
 assert F(0)==F(L)==F.derivative()(0)==F.derivative()(L)==0 and integ(f*F,L)==N
 # A source Green equality profile in H0^1 need not obey all original operator conditions.
 # Actual simple quadratic tent has nonzero endpoint derivatives, unlike this map.
 trial=x*(L-x);bad=[trial.derivative()(0),trial.derivative()(L)];assert all(bad)
 cases.append(dict(ell=str(L),old_shape=str(f),shape=str(F),coefficients=list(map(str,aq)),normalizer_squared=str(N),old_form_ball=str(old),new_form_ball=str(new),strict_energy_improvement_ball=str(old-new),norm_ratio=str(norm),new_Rayleigh_ball=str(new/RB(norm)),fixed_old_readout=True,operator_domain=True,green_Dirichlet_only_hostile=list(map(str,bad))))
phase=json.load(open(D/'work2-two-parameter-output-v1.json'));PP=PolynomialRing(QQ,names=('a','b'));uu=vector(QQ,[PP(t)(0,0)for t in phase['scaled324']]);w=[1+QQ(i%3)/5 for i in range(324)];lookup={QQ(z['ell']):z for z in cases};total=RB(0);norm=QQ(0);oldtotal=RB(0)
for i,u in enumerate(uu):
 row=lookup[w[i]**-2];L=QQ(row['ell']);F=P(row['shape']);f=P(row['old_shape']);N=QQ(row['normalizer_squared']);total+=RB(u*u)*ball(form(F,F,L),L)/RB(N);oldtotal+=RB(u*u)*ball(form(f,f,L),L)/RB(N);norm+=u*u*QQ(row['norm_ratio'])
assert oldtotal-total>0
out=dict(schema='Theory428EnergyAdaptedFullCable-v1',status='PASS',cases=cases,actual_new_Work2_center=dict(full_form_ball=str(total),norm_squared=str(norm),Rayleigh_ball=str(total/RB(norm)),old_energy_ball=str(oldtotal),energy_improvement_ball=str(oldtotal-total)),map='J_new u has edge u_e F_ell/sqrt(N_ell); old bubble J0* J_new=I, hence A diag(w) J0* J_new u=A c for all324vectors. Exact original85 readouts persist.',source_application='2609.15486 Green/Riesz energy minimization applied only as variational mechanism; Dirichlet-Kirchhoff theorem and maximizing-root conclusion not imported to actual Hplus. Finite constrained Gram minimizes within declared3Dpolynomial space; rational approximation used and verified strictly improving.',guard='Energy improves while old L2 isometry is lost by explicit norm factors>1. Full operator flux/derivative domain is retained by zero endpoint values/derivatives. This is a trial map, not generator intertwining, PF state, sharp full gap or initialized clock.',automatic_promotions=0)
(D/'cable-energy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3edgeenergies',[(z['ell'],z['strict_energy_improvement_ball'])for z in cases],out['actual_new_Work2_center'],flush=True)
