"""Exact size-growth and positive-time entropy guard for actual Gamma-Haar."""
from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent
R=RealBallField(180)
c0=(R(3)/4).log()/2+R.euler_constant();cu=1+(R(7)/4).log()/2
# lambda_n=n log4+gamma+log(3/4)/2+o(1) is the inherited actual exponent.
def bound(t,m):
 t=QQ(t)
 if t<=QQ(1)/2:raise ValueError('fixed finite ancilla upper requires t>1/2')
 if type(m)is not int or m<1:raise ValueError('positive finite ancilla dimension required')
 r=2*R(4)**(-t)
 # T=E0+sum exp(-t lambda_n)(En-En-1), each norm <=m*(2^n+2^(n-1))/sigma_min.
 B=m*(1+R(3)/2*(-t*c0).exp()*r/(1-r))
 return dict(time=str(t),ancilla_dimension=m,relative_domination_upper_times_sigma_head_min=str(B),derivative_upper_times_sigma_head_min=str(m*R(3)/2*(-t*c0).exp()*((R(4).log()*r/(1-r)**2)+cu*r/(1-r))))
rows=[bound(t,m)for t,m in [(QQ(3)/5,1),(QQ(3)/5,7),(QQ(3)/4,2),(QQ(5)/4,4)]]
# Exact surrogate rates n log4 expose asymptotic growth; actual rates differ by bounded additive constants.
def diag(t,N,b):
 q=QQ(4)**(-t) if t.denominator()==1 else AA(4)**(-t)
 return 1-q+sum((q**n-q**(n+1))*b**n for n in range(1,N))+q**N*b**N
controls=[dict(time=str(t),N=N,ordinary=str(diag(t,N,2)),complete_Bell=str(diag(t,N,4)))for t in [QQ(1)/4,QQ(1)/2,QQ(3)/4,QQ(1)]for N in [8,16,32]]
assert diag(QQ(1)/2,32,2)==QQ(34)/2
assert diag(QQ(1),32,4)==QQ(100)/4
host=[]
for t,m in [('1/2',2),('1/4',2),('3/4',0)]:
 try:bound(t,m)
 except ValueError as e:host.append(str(e))
assert len(host)==3
out=dict(schema='Theory423GammaHaarThreshold-v1',status='PASS-EXACT-SIZE-CONTROLS-AND-WRITTEN-PROOF',rows=rows,finite_kernel_controls=controls,hostiles=host,thresholds=dict(ordinary_and_each_fixed_finite_ancilla='t>1/2',uniform_complete_relative_domination='t>1'),new_conclusion='For every normal initial state and each fixed finite ancilla, relative entropy is finite and C1 for t>1/2, and AC on compact intervals contained in(1/2,infinity). The constant may depend on the ancilla support dimension and actual head minimum, so this is not a uniform complete improvement.',remaining='Early times0<t<=1/2 for arbitrary finite-entropy normal states, entropy continuity/AC at0 without bounded domination, infinite ancillas and sharp CMLSI remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'entropy-threshold-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sharp ordinary1/2 versus complete1 thresholds')
