#!/usr/bin/env python3
"""Fresh state-specific two-mode native-matrix controls, no Source execution."""
from pathlib import Path
import json
import sympy as S
HERE=Path(__file__).resolve().parent
goals=json.loads((HERE/'BKM-independent-goals-v1.json').read_text())
psi=S.zeros(9,1)
for k in range(3):psi[3*k+k]=1/S.sqrt(3)
chi=S.zeros(9,1);chi[0]=1/S.sqrt(2);chi[4]=-1/S.sqrt(2)
assert (psi.T*psi)[0]==1 and (chi.T*chi)[0]==1 and (psi.T*chi)[0]==0
b=psi*psi.T;c=chi*chi.T;t=psi*chi.T
x=t+t.T;y=-S.I*t+S.I*t.T
rho=S.eye(9)/2+S.Rational(9,2)*b
assert S.trace(rho)/9==1
assert rho*psi==5*psi and rho*chi==chi/2
assert x*x==b+c and y*y==b+c and x*y-y*x==2*S.I*(b-c)
assert S.trace(x)/9==0 and S.trace(y)/9==0
# Spectral divided differences are independently obtained by scalar integration.
s=S.symbols('s',positive=True)
primitive=S.Rational(2,9)*(S.log(s+S.Rational(1,2))-S.log(s+5))
assert S.simplify(S.diff(primitive,s)-1/((5+s)*(S.Rational(1,2)+s)))==0
coef=S.expand_log(S.limit(primitive,s,S.oo)-primitive.subs(s,0),force=True)
assert S.simplify(coef-S.Rational(2,9)*S.log(10))==0
# Since both modes have only psi-orthogonal off-diagonal entries, the BKM
# superoperator is coef times identity on their two-dimensional span.
gram=S.Matrix([[S.simplify(coef*S.trace(k.conjugate().T*l)/9) for l in (x,y)] for k in (x,y)])
assert all(S.simplify(S.expand_log(z,force=True))==0 for z in gram-S.Rational(4,81)*S.log(10)*S.eye(2))
assert S.trace(x*x)/9==S.Rational(2,9)
out=dict(schema='Theory368ActualEntangledBKMReceipt-v1',status='PASS',automatic_promotions=0,
 normalized_trace='1',rho_spectrum={'1/2':8,'5':1},
 offdiagonal_resolvent_integral=str(coef),gram=[list(map(str,gram.row(i))) for i in range(2)],
 nonzero_commutator_rank=int((x*y-y*x).rank()),commutator='2*i*(P_psi-P_chi)',
 HS_norm_squared_each='2/9',lower_BKM_HS_factor='1/5',upper_BKM_HS_factor='2',
 actual_receiver='Original unital crossed-M3 tensor literal M3 ancilla; original expectation retained',
 full_generator_or_global_variational_optimum_claimed=False,analytic_proof_kernel_verified=False,
 authority='Exact symbolic native matrices and scalar divided-difference integral; full analytic metric/state proof separate')
with (HERE/'actual-BKM-receipt-v1.json').open('x') as f:json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
print('PASS: actual noncommuting BKM two-mode Gram4log10/81, native commutator and density bounds')
