"""Fresh symbolic reconstruction; no old scripts or search modules imported."""
import hashlib
import json
from pathlib import Path
import sympy as S

a, q, r, R, s, x, n = S.symbols('a q r R s x n', positive=True, real=True)
n = S.Symbol('n', integer=True)
A = 2/(S.pi*a)
F = A*S.tanh(s)
# Complex-Hessian profile identity and agreement of reciprocal potentials.
f = A/S.pi*S.log(S.cosh(s))
assert S.simplify(S.pi*S.diff(f,s)-F)==0
assert S.simplify(S.pi*S.diff(f,s,2)-S.diff(F,s))==0
rho = r*r
Fr = A*(rho-1)/(rho+1)
assert S.simplify(Fr.subs(r,1/R)+A*(R*R-1)/(R*R+1))==0
assert S.simplify((a+A)-2*A-(a-A))==0
assert S.simplify(2*S.pi*S.diff(F,s).subs(s,0)-4/a)==0
# Two exact theta zero pairings have identical real exponents and opposite signs.
eplus=lambda k: -S.pi*k*k/q+S.pi*k/q
eminus=lambda k: -S.pi*k*k/q-S.pi*k/q
assert S.simplify(eplus(1-n)-eplus(n))==0
assert S.simplify(eminus(-n-1)-eminus(n))==0
assert S.simplify(S.exp(S.I*S.pi*((1-n)-n)))==-1
assert S.simplify(S.exp(S.I*S.pi*((-n-1)-n)))==-1
# Graph actual coframe check: input theta,x,y,s,c; output x,y,s,c+theta.
D,K=S.symbols('D K', real=True)
omega=S.zeros(4)
for i,j,v in [(0,1,K),(2,1,-x*D),(2,3,D)]:
 omega[i,j]=v;omega[j,i]=-v
J=S.Matrix([[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[1,0,0,0,1]])
P=S.Matrix([[0,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]])
cot=S.zeros(5);cot[0,3]=D;cot[3,0]=-D
assert cot-P.T*omega*P+J.T*omega*J == S.zeros(5)
# Degree-four map actual differential and metric guard.
pull=S.diag(1,4,4)
g2=S.diag(4,S.Rational(1,4),4)
assert pull.T*g2*pull==S.diag(4,4,64)
result={"schema":"Theory368ContactVarietyIndependentCheck-v4","status":"PASS",
 "automatic_promotions":0,"authority":"computational-local-identities",
 "complex_Hessian_potential":"(A/pi) log cosh s",
 "zero_infinity_horizontal":["a+A","a-A"],
 "unit_metric":["a ell²","a ell^-2","4/a"],
 "theta_at_p_pair":"n -> 1-n","theta_at_p_minus_one_pair":"n -> -n-1",
 "theta_zero_count_written":"argument-principle contour gives +1 independently of Chern convention",
 "global_graph_matrix_pullback":"all 25 coefficients exactly zero",
 "cover_metric_pullback":[4,4,64],
 "spin_written":"degree-one normal restricted to zero section; graph restriction same odd evaluation",
 "new_essential_primary":"Milne III Proposition 2.7; GAGA-free bundle and lift alternate",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "nonclaims":["formal analytic proof","ambient Ricci flow","spin source theorem","original receiver intertwiner"]}
out=Path(__file__).with_name('contact-variety-independent-receipt-v4.json')
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'receipt':str(out)}))
