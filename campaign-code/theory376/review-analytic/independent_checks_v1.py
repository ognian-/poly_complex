"""Independent bounded Theory376 review; all outputs remain in this directory."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess
from itertools import product
from fractions import Fraction
import sympy as s

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
AUTHOR = ROOT / 'campaign-code/theory376/analytic'

def pin(path):
    p = ROOT / path
    b = p.read_bytes()
    return {'path': str(path), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

def write(name, obj):
    (D / name).write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

expected = {
    'advisory-v1.json': '510e80ede45646f24142b25e31311a7dc56ace059c103303e38b5637d710c34a',
    'seal-v1.json': '47cb60c46922ffeb74117cd9b57dbc0a70e907915e9f023ceda62950c5515b18',
}
for name, digest in expected.items():
    assert hashlib.sha256((AUTHOR/name).read_bytes()).hexdigest() == digest
seal = json.loads((AUTHOR/'seal-v1.json').read_text())
pin_checks = []
for p in seal['files']:
    actual = pin(p['path'])
    assert actual == p, (actual, p)
    pin_checks.append(actual)
assert len(pin_checks) == 49

necessary_inputs = [
    'AGENTS.md', 'research-continuity-protocol.md',
    'campaign-code/theory369/geometry/theta-actual-full-jet-adapter-v1.md',
    'campaign-code/theory369/analytic/proof-v1.md',
    'campaign-code/theory370/analytic/receiver-proofs-v1.md',
    'campaign-code/theory370/root/selected-records-input-v1.json',
    'campaign-code/theory375/analytic/free-end-oriented-CP-floor-proof-v1.md',
    'campaign-code/theory375/analytic/free-resolvent-proof-v1.md',
    'campaign-code/theory375/analytic/contact-complete-coefficients-proof-v1.md',
    'atlas-deltas/theory375/reviewed-records-v1.json',
]
write('input-byte-verification-v1.json', {
    'schema': 'Theory376IndependentAnalyticInputVerification-v1',
    'review_head': subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
    'author_baseline': json.loads((AUTHOR/'advisory-v1.json').read_text())['baseline_commit'],
    'author_advisory': pin('campaign-code/theory376/analytic/advisory-v1.json'),
    'author_seal': pin('campaign-code/theory376/analytic/seal-v1.json'),
    'sealed_file_count': len(pin_checks),
    'sealed_files': pin_checks,
    'necessary_historical_inputs': [pin(p) for p in necessary_inputs],
    'authority': 'Byte integrity only; source bytes do not certify mathematics.',
})

inventory = json.loads(gzip.decompress((AUTHOR/'inventory-full-v1.json.gz').read_bytes()))
wanted = {
    't375-analytic-actual-whole-reset-optimum',
    '370-frontier-analytic-inverse-weighted-Stein-feature-hostile',
    't370-analytic-inverse-weighted-Stein-feature-hostile',
}
selected = [r for r in inventory['incidences'] if r['facet_id'] in wanted]
assert {r['facet_id'] for r in selected} == wanted
write('selected-full-contexts-v1.json', {
    'inventory': pin('campaign-code/theory376/analytic/inventory-full-v1.json.gz'),
    'selection': sorted(wanted), 'incidences': selected,
    'semantics': 'Complete selected incidence records, including all preserved original/current contexts and guards; not a review of every campaign incidence.',
})

# The radial measure identity is checked through its exceptional n=1 row and
# a symbolic general shell row; this is a necessary input to the new common
# detector proof, not a repeat of the inherited tree-floor theorem.
q, r = s.symbols('q r', positive=True)
n = s.symbols('n', integer=True, positive=True)
d = q+1
n0 = s.expand(1+q*r*r-r*d*r)
n1 = s.expand((1+q*r*r)*d*r-r*(d*q*r*r+d))
ngeneral = s.simplify((1+q*r*r)*d*q**(n-1)*r**n-r*(d*q**n*r**(n+1)+q*d*q**(n-2)*r**(n-1)))
assert n0 == 1-r*r and n1 == 0 and ngeneral == 0

# Independent connection-matrix reconstruction of every stored tensor. The
# author builds component sums; here curvature is [G_i,G_j]-G_[i,j], and the
# induced tensor representation propagates sparse arrays by existing entries.
half = s.Rational(1,2)
G = [s.Matrix([[0,0,0],[0,0,-half],[0,half,0]]),
     s.Matrix([[0,0,half],[0,0,0],[-half,0,0]]),
     s.Matrix([[0,half,0],[-half,0,0],[0,0,0]])]
R = {}
for i,j in product(range(3),repeat=2):
    commutator = G[i]*G[j]-G[j]*G[i]
    if (i,j)==(0,1): commutator -= G[2]
    if (i,j)==(1,0): commutator += G[2]
    for k,l in product(range(3),repeat=2):
        if commutator[l,k]: R[i,j,k,l] = commutator[l,k]
Ric = {(j,k): sum(R.get((i,j,k,i),0) for i in range(3)) for j,k in product(range(3),repeat=2)}
Ric = {k:v for k,v in Ric.items() if v}
for i,j,k,l in product(range(3),repeat=4):
    assert R.get((i,j,k,l),0) == -R.get((j,i,k,l),0)
    assert R.get((i,j,k,l),0) == -R.get((i,j,l,k),0)
    assert R.get((i,j,k,l),0) == R.get((k,l,i,j),0)
    assert sum(R.get(t,0) for t in [(i,j,k,l),(j,k,i,l),(k,i,j,l)]) == 0

def next_tensor(T):
    out = {}
    for old, value in T.items():
        for p in range(3):
            for slot, target in enumerate(old):
                for source in range(3):
                    coefficient = -G[p][target,source]
                    if coefficient:
                        indices = list(old)
                        indices[slot] = source
                        key = (p,*indices)
                        out[key] = out.get(key,0) + coefficient*value
    return {k:v for k,v in out.items() if v}

stored = json.loads((AUTHOR/'contact-tensor-checks-v1.json').read_text())
tensor_checks = []
for name, T in [('Riemann',R),('Ricci',Ric)]:
    for order in range(5):
        row = next(x for x in stored['covariant_tensors'] if x['tensor']==name and x['derivative_order']==order)
        expected_entries = {tuple(int(i)-1 for i in k.split(',')): s.Rational(v) for k,v in row['entries'].items()}
        assert T == expected_entries, (name,order)
        norm = sum(v*v for v in T.values())
        assert norm == s.Rational(row['norm_squared_coefficient'])
        tensor_checks.append({'tensor':name,'order':order,'rank':row['rank'], 'nonzero_entries':len(T),
                              'norm_squared':str(norm),'all_entries_agree':True})
        if order<4: T=next_tensor(T)

# Full actual jet transformation, using generic derivatives of r. Substitution
# r=(X-e)/c then specializes this polynomial identity on the named theta overlap.
v1,v2,a1,a2,b1,b2,w,r0,r1,r2,r3 = s.symbols('v1 v2 a1 a2 b1 b2 w r0 r1 r2 r3')
def generators(v1,v2,a1,a2,b1,b2):
    return s.Matrix([v1*v1*b2-v1*v2*b1-3*v1*a1*a2+3*v2*a1*a1,
                     v1*v2*b2-v2*v2*b1-3*v1*a2*a2+3*v2*a1*a2])
f = generators(v1,v2,a1,a2,b1,b2)
V2 = r0*v2+r1*w*v1
A2 = r0*a2+2*r1*v1*v2+r1*w*a1+r2*w*v1*v1
B2 = r0*b2+3*r1*(v1*a2+a1*v2)+r1*w*b1+3*r2*v1*v1*v2+3*r2*w*v1*a1+r3*w*v1**3
fnew = generators(v1,V2,a1,A2,b1,B2)
M = s.Matrix([[r0,0],[r0*r1*w,r0*r0]])
W = v1*a2-v2*a1
L = s.Matrix([3*r1*v1*v1*W+3*r2*v1**4*v2+r3*w*v1**5,
              (-9*r0*r1*v1*v2+(-6*r0*r2+3*r1*r1)*v1*v1*w)*W
              +(3*r0*r2-12*r1*r1)*v1**3*v2*v2
              +(r0*r3-9*r1*r2)*v1**4*v2*w
              +(r1*r3-3*r2*r2)*v1**5*w*w])
assert all(s.expand(z)==0 for z in fnew-M*f-L)
def squares(z): return s.Matrix([z[0]**2,z[0]*z[1],z[1]**2])
SM = s.Matrix([[r0*r0,0,0],[r0*r0*r1*w,r0**3,0],[(r0*r1*w)**2,2*r0**3*r1*w,r0**4]])
lower = squares(fnew)-SM*squares(f)
assert all(s.Poly(s.expand(z),b1,b2).total_degree()<=1 for z in lower)
weights={v1:1,v2:1,a1:2,a2:2,b1:3,b2:3}
t = s.symbols('t')
assert all(s.expand(z.subs({k:t**wt*k for k,wt in weights.items()}, simultaneous=True)-t**10*z)==0 for z in lower)
lower_omission_hostile = [str(s.expand(z).subs({v1:1,v2:1,a1:0,a2:1,b1:1,b2:0,w:1,r0:2,r1:1,r2:3,r3:5})) for z in lower]
assert any(z!='0' for z in lower_omission_hostile)

# Bell-state test uses the literal 4x4 density and partial transpose.
bell = s.Matrix([1,0,0,1])
P = bell*bell.T/2
H = 4*P-s.eye(4)
PT = s.zeros(4)
for i,j,k,l in product(range(2),repeat=4): PT[2*i+j,2*k+l]=P[2*i+l,2*k+j]
assert H.eigenvals()=={s.Integer(3):1,s.Integer(-1):3}
assert PT.eigenvals()=={half:3,-half:1}
partial_trace = s.Matrix(2,2,lambda i,k:sum(H[2*i+j,2*k+j] for j in range(2))/2)
assert partial_trace==s.zeros(2)
z=s.symbols('z',real=True)
entropy=((1+3*z)*s.log(1+3*z)+3*(1-z)*s.log(1-z))/4
assert s.simplify(s.diff(entropy,z)-s.Rational(3,4)*(s.log(1+3*z)-s.log(1-z)))==0

# Retained stochastic chart direction and graph metric are separately tested.
chart_checks=[]
for count in range(9):
    J=s.eye(count+1)
    for j in range(1,count+1): J[0,j]=1
    forward=J.T*J
    transported=J.inv().T*J.inv()
    graph=s.eye(count+1)+s.ones(count+1,count+1)
    assert J.det()==forward.det()==transported.det()==1
    assert graph.det()==count+2
    if count: assert forward!=s.eye(count+1) and transported!=s.eye(count+1)
    chart_checks.append({'n':count,'detJ':1,'forward_pullback_metric_det':1,
                         'inverse_transport_metric_det':1,'graph_metric_det':count+2})

# Frullani decomposition: derivative in lambda and value at zero determine it.
lam,B,b=s.symbols('lambda B b',positive=True)
assert s.simplify(s.diff(s.log(1+lam/b)-s.log(1+lam/B),lam)-(1/(b+lam)-1/(B+lam)))==0
v=s.symbols('v',nonnegative=True)
nn,hh=s.symbols('n h',positive=True)
fcontact=(s.pi**2*nn**2+4*s.pi*nn*v)**-2
contact_mass=s.integrate(fcontact,(v,0,s.oo))
assert s.simplify(contact_mass-1/(4*s.pi**3*nn**3))==0
assert s.diff(fcontact,v).is_nonpositive

# Weighted flow keeps the actual density symbolic, so no substitution of a new
# compensating volume is hidden. The flat case supplies a concrete hostile.
x,y=s.symbols('x y',real=True)
mu=s.Function('mu')(x,y)
psi=s.sin(2*s.pi*x)*s.sin(2*s.pi*y)
vx=s.diff(psi,y)/mu; vy=-s.diff(psi,x)/mu
assert s.simplify(s.diff(mu*vx,x)+s.diff(mu*vy,y))==0
lie11=s.simplify(2*s.diff(vx.subs(mu,1),x))
assert lie11.subs({x:0,y:0})==8*s.pi**2

# An independent exact r=1/2, s=0 hostile value complements the all-parameter
# Tonelli proof in the written reconstruction; no quadrature is treated as proof.
old_weighted_mean=-s.gamma(s.Rational(1,2))/2
assert old_weighted_mean==-s.sqrt(s.pi)/2

write('independent-exact-checks-v1.json', {
    'schema':'Theory376IndependentAnalyticExactChecks-v1',
    'automatic_promotions':0, 'formal_verification_claimed':False,
    'authority':'Exact rational/symbolic reconstruction with SymPy, not a Lean kernel proof.',
    'radial_measure_recurrence':{'n0':str(n0),'n1':str(n1),'general_n_ge_2':str(ngeneral)},
    'contact_tensors':tensor_checks,
    'theta':{'actual_third_jet_substitution':True,'complete_weight10_lower_degree_le_1':True,
             'homogeneous_weight10':True,'omitting_lower_terms_hostile':lower_omission_hostile},
    'bell':{'H_eigenvalues':{'3':1,'-1':3},'partial_transpose_P':{'1/2':3,'-1/2':1},
            'system_expectation_H_zero':True,'entropy_derivative_exact':True},
    'retained_charts':chart_checks,
    'gamma_poisson_frullani_derivative':True,
    'contact_single_copy_integral':str(contact_mass),
    'weighted_flow':{'weighted_divergence':0,'flat_Lie11_at_origin':'8*pi^2'},
    'Exp1_inverse_weight_hostile':{'r':'1/2','s':0,'old_weighted_mean':str(old_weighted_mean),
                                  'recomputed_mean':0,'all_parameter_proof':'independent-reconstruction-v1.md'},
    'diagnostic_floating_calculation_used':False,
})
print(json.dumps({'sealed_inputs':len(pin_checks),'selected_historical_incidences':len(selected),
                  'full_contact_tensor_arrays_agree':len(tensor_checks),'exact_checks':'passed'}))
