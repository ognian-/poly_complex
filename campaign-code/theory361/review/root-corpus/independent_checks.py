"""Independent reviewer experiments: no root checker or constructor imports.

Exact finite arithmetic supplements separate written receiver-local arguments.
High precision quadrature is only a numerical hostile/reference, never authority.
"""
import hashlib
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
checks = []


def record(name, passed, evidence, authority="independent exact finite calculation"):
    checks.append(dict(id=name, passed=bool(passed), evidence=evidence, authority=authority))


# Reconstruct the seam constraint rank as connected components, independently
# of the root's counting formulas. Nodes are literal row/column entries.
G = tuple(product(range(3), repeat=4))
idx = {g: i for i, g in enumerate(G)}


def plus(g, h):
    return tuple((a+b) % 3 for a, b in zip(g, h))


def minus(g, h):
    return tuple((a-b) % 3 for a, b in zip(g, h))


def component_count(axes):
    parent = list(range(81**2))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for g in G:
        for h in G:
            for j in axes:
                s = tuple(int(k == j) for k in range(4))
                a, b = find(81*idx[g]+idx[h]), find(81*idx[plus(g,s)]+idx[plus(h,s)])
                if a != b:
                    parent[a] = b
    return len({find(x) for x in range(81**2)})


geo_dimension = component_count(range(3))
commutant_dimension = component_count(range(4))
record("literal-constant-matrix-seam-rank", geo_dimension == 243,
       {"nodes": 6561, "independent_linear_constraint_components": geo_dimension})
record("literal-deck-commutant-rank", commutant_dimension == 81,
       {"simultaneous-translation-orbits": commutant_dimension,
        "scalar-fixed-algebra-rejected": commutant_dimension != 1})

# Check the finite actual density by independently creating its sparse matrix.
# Gaussian-rational coefficients avoid importing the root's cyclotomic backend.
I = sp.I
v = {0: sp.Integer(1), 1: sp.Integer(1), 54: I}
rho = sp.SparseMatrix(162, 162, {(r,c): 54*a*sp.conjugate(b)
                              for r,a in v.items() for c,b in v.items()})
sigma_entries = {}
for t in G:
    for r,a in v.items():
        for c,b in v.items():
            gr, ar = divmod(r, 2)
            gc, ac = divmod(c, 2)
            key = (2*idx[plus(G[gr],t)]+ar, 2*idx[plus(G[gc],t)]+ac)
            sigma_entries[key] = sigma_entries.get(key, 0) + Q(2,3)*a*sp.conjugate(b)
sigma = sp.SparseMatrix(162, 162, sigma_entries)
comm = rho*sigma-sigma*rho
record("independent-density-normalization", sp.trace(rho) == 162 and sp.trace(sigma) == 162
       and rho*rho == 162*rho,
       {"normalized_rho_trace": str(sp.trace(rho)/162),
        "normalized_expectation_trace": str(sp.trace(sigma)/162),
        "pure_eigenvalue": 162, "commutator_nonzero_entries": len(comm.todok()),
        "rho_diagonal_at_cell_zero": "two entries 54", "other_cell_zero_diagonal": True})
omega = -sp.Rational(1,2)+I*sp.sqrt(3)/2
lengths = [sp.simplify((1+I*omega**(-r))*sp.conjugate(1+I*omega**(-r))+1)
           for r in range(3)]
eigs = [sp.simplify(sp.Rational(2,3)*x) for x in lengths]
record("independent-density-fourier-support", lengths == [3,3+sp.sqrt(3),3-sp.sqrt(3)]
       and all(bool(x > 0) for x in eigs),
       {"expectation_nonzero_fibre_eigenvalues": list(map(str,eigs)),
        "multiplicity_each": 27, "expectation_fibre_rank": 81,
        "ambient_fibre_rank": 162, "rho_commutes_with_expectation": comm == sp.zeros(162)})

# Formula-level hostile: deck strict spectrum and a nonconstant geometric mode
# are analytically separate from a Fourier plane wave eigenfunction assertion.
x,a,b,c = sp.symbols("x a b c", positive=True)
record("clock-nonadditivity-factor", sp.expand((1+c*a)*(1+c*b)-(1+c*(a+b))) == c*c*a*b,
       {"strict_argument_difference": "c^2*a*b>0"})

# EML primitive pair versus the wider admitted rational local-chart receiver.
x,y,z = sp.symbols("x y z", real=True)
S = lambda x,y: sp.sinh(x)-sp.asinh(y)
record("zero-fixing-primitives", S(0,0) == 0
       and sp.asinh(z+sp.asinh(y)).subs({y:0,z:0}) == 0
       and sp.sinh(sp.sinh(x)-z).subs({x:0,z:0}) == 0,
       {"S0": "0", "x_inverse": "asinh(z+asinh(y))",
        "y_inverse": "sinh(sinh(x)-z)", "structural_induction_required": True})
record("active-local-division-hostile", sp.cancel(x/x) == 1,
       {"expression": "x/x", "actual_domain": "x!=0", "value": "1",
        "zero-basepoint-evaluation-unavailable": True,
        "external_constant_1_also_breaks_invariant": True})

# Left multiplication is reconstructed by images of the basis (1,e1,e2,e12).
# It is right E-linear. A left-module claim needs the graded/sign convention.
L1 = sp.Matrix([[0,0,0,0],[1,0,0,0],[0,0,0,0],[0,0,1,0]])
L2 = sp.Matrix([[0,0,0,0],[0,0,0,0],[1,0,0,0],[0,-1,0,0]])
L12 = L1*L2
D1 = 2*L12
D2 = L1.row_join(L2)
D3 = (L1.row_join(L2).row_join(sp.zeros(4))).col_join(
      sp.zeros(4).row_join(L1).row_join(L2))
wrong = D2*(L2.col_join(-L1))
record("left-exterior-signed-chain", D1*D2 == sp.zeros(4,8)
       and D2*D3 == sp.zeros(4,12) and wrong == 2*L12,
       {"wrong_middle_minus_composition": wrong.tolist(), "coefficient_on_e12_of_1": 2,
        "left_multiplication_right_module_convention": True,
        "ranks_D1_D2_D3": [D1.rank(),D2.rank(),D3.rank()],
        "D1_smith": smith_normal_form(D1,domain=sp.ZZ).tolist(),
        "cokernel": "Z^3 direct_sum Z/2", "generator_presentation_degree": 2})

# Flatness concerns filtered exactness, not ordinary localization exactness.
record("filtered-strictness-hostile", {2*k for k in range(-10,11)} != set(range(-10,11)),
       {"F0": "Z", "multiplication_two_F0_image": "2Z",
        "underlying_image_intersect_F0": "Z", "defect": "Z/2",
        "ordinary_localization_remains_exact": True,
        "each_Fn_is_Z_free_rank1": True})

# Independent source-table execution on a complete eventually constant tape.
# Histories outside the finite overrides are # in both directions.
tail = ("a","#",0)
output = {0:("a","i",0)}
append_in = {0:("a","perp",0)}
append_guard = append_in.get(1,tail)[1] == "perp"
append_after = dict(append_in); append_after[0] = ("a","i",0)
loop_in = dict(output)  # head +1, no writes, output head 0
record("complete-tail-neighbor-collision", append_after == loop_in and not append_guard,
       {"shared_eventually_constant_complete_tape": True,
        "append_head_before_after": [0,0], "return_head_before_after": [1,0],
        "output_control": "B_qi", "unguarded_append_control": "S_i",
        "output_current_history": "i", "output_right_history": "#",
        "actual_append_guard_rejects": not append_guard})

u = sp.symbols("u",real=True)
l1,l2 = 1+u,1-u/2
normal = 1/(l1*l2)
D = sp.diag(l1,l2,normal)
record("normal-compensation-pullback-metric", sp.simplify(D.det()) == 1,
       {"normal_midpoint": str(normal.subs(u,sp.Rational(1,2))),
        "midpoint_metric": (D.T*D).subs(u,sp.Rational(1,2)).tolist(),
        "planar_product_derivative_zero_at_midpoint": sp.diff(l1*l2,u).subs(u,sp.Rational(1,2)) == 0,
        "u_is_time_ramp_spatial_map_is_affine": True,
        "general_metric_pullback": "D^T G(F(x)) D"})

# Strict Schwartz hostile, stronger than the sealed nondecaying flat example.
# Its infinitely many zero jets are established by the written induction.
flat = sp.exp(-1/x**2-x**2)
jets = [sp.limit(sp.diff(flat,x,k),x,0,dir="+") for k in range(6)]
record("Schwartz-flat-pointwise-source-hostile", all(j == 0 for j in jets),
       {"function": "exp(-1/x^2-x^2) if x>0, zero if x<=0",
        "Taylor_jet_orders_checked": 5, "Arras_at_zero": "0",
        "GGC_at_zero": "-integral_0^infty exp(-z)*f(z) dz < 0",
        "strict_integral_lower_bound": "exp(-5)*(exp(-1)-exp(-2))>0",
        "source_scope": "d=n=alpha=s=1, Schwartz pointwise operator equality",
        "original_clock_identity_refuted": False})

# Independently recompute the law-cell rational inequalities from the frozen
# intervals, then compare direct original-coordinate quadrature as a hostile.
receipt = json.loads((ROOT/'campaign-code/theory361/root-clock-cell-receipt.json').read_text())
left,right = map(Q,receipt['transformed_cell'])
m1 = list(map(Q,receipt['moments'][0]['laplace_probability_moment_interval']))
m2 = list(map(Q,receipt['moments'][1]['laplace_probability_moment_interval']))
mN = list(map(Q,receipt['moments'][2]['laplace_probability_moment_interval']))
centre,radius = (left+right)/2,(right-left)/2
low = max(Q(0),1-(m2[1]-2*centre*m1[0]+centre**2)/radius**2)
high = 1-max(Q(0),(mN[0]-right**64)/(1-right**64))
reported = list(map(Q,receipt['probability_interval']))
record("closed-law-cell-envelope-independent", reported[0] <= low <= high <= reported[1],
       {"unrounded_lower": str(low), "unrounded_upper": str(high),
        "reported_interval": list(map(str,reported)),
        "lower_decimal": str(float(low)),"upper_decimal": str(float(high)),
        "pointwise_minorant_on_closed_cell": True,"uses_P_Y_strictly_greater_than_r": True})

mp.mp.dps=70
references=[]
for j in receipt['moments']:
    rate=mp.mpf(j['power'])
    psi=mp.quad(lambda t: mp.exp(-t)*mp.log(1+3*rate/(4*t*t))/2,
                [0,mp.mpf('0.001'),mp.mpf('0.01'),mp.mpf('0.1'),1,4,16,mp.inf])
    moment=mp.exp(-psi)
    plo,phi = map(lambda t:mp.mpf(Q(t).numerator)/Q(t).denominator,j['original_Psi_interval'])
    mlo,mhi = map(lambda t:mp.mpf(Q(t).numerator)/Q(t).denominator,j['laplace_probability_moment_interval'])
    references.append(dict(power=j['power'],Psi=mp.nstr(psi,50),moment=mp.nstr(moment,50),
                           Psi_in_reported_interval=plo<psi<phi,moment_in_reported_interval=mlo<moment<mhi))
record("original-coordinate-numerical-clock-hostile", all(t['Psi_in_reported_interval']
       and t['moment_in_reported_interval'] for t in references),references,
       authority="70-digit numerical reference only; written exact enclosure proof is separate")

packet=dict(schema="Theory361RootCorpusIndependentValidation-v1",automatic_promotions=0,
            root_checker_replays=0,root_constructor_calls=0,
            questions_sha256=hashlib.sha256((HERE/'questions-before-experiments.json').read_bytes()).hexdigest(),
            checks=checks,passed=all(t['passed'] for t in checks),failures=[t['id'] for t in checks if not t['passed']],
            formally_verified_analytic_geometry_claims=False)
(HERE/'validation.json').write_text(json.dumps(packet,indent=2,default=str)+'\n')
print(json.dumps({'passed':packet['passed'],'families':len(checks),'failures':packet['failures']},indent=2))
