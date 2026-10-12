"""Fresh changed/hostile checks; never writes another campaign lane."""
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector

ROOT = Path('/home/ogi-agent/github/poly_complex')
OUT = ROOT / 'campaign-code/theory390/review-geometry-root'
sys.path[:0] = [str(ROOT / ('campaign-code/theory' + x + '/root')) for x in ('390', '389', '387')]
sys.path.insert(0, str(ROOT / 'campaign-code/theory390/geometry'))
from positive_chain_service_v1 import execute as positive
from compression_metric_service_v1 import execute as compression
from cube_scale_service_v1 import execute as cube
from cantor_chain_service_v1 import haar
from k3_extension_service_v1 import check as k3
from primitive_orbit_service_v1 import actual_prime_jacobian, check as orbit

checks = []
def record(name, **kw):
    checks.append(dict(name=name, status='pass', **kw))

# Changed metric: an active boundary optimizer, computed independently in 1D.
z = json.loads((ROOT / 'campaign-code/theory390/root/experiments/edge-input-v1.json').read_text())
z['metric'] = [[1, 3, 0], [3, 10, 0], [0, 0, 2]]
r = positive(z)
assert r['status'] == 'checked' and r['optimal_section'] == [['1'], ['0'], ['0']]
assert QQ(r['optimal_energy']) == 5 and QQ(r['positivity_energy_penalty']) == 4
record('positive_changed_active_edge', optimum=r['optimal_section'], energy='5', penalty='4')
bad = dict(z, projection=[[2, 2, 0]], feasible_section=[['1/2'], [0], [0]])
try:
    positive(bad)
except ValueError as e:
    assert 'column-stochastic' in str(e)
    record('positive_hostile_scaled_mass', rejection=str(e))
else:
    raise AssertionError('unnormalized degree-zero projection admitted')

# Non-orthonormal marked basis; exact spectrum and Euclidean form differ.
G = matrix(QQ, [[2, 1, 1], [1, 2, 0], [1, 0, 2]])
R = matrix(QQ, [[1, 1], [0, 1], [0, 0]])
r = compression(dict(schema='MetricCompressionDefectInput-v1', metric=[[str(x) for x in row] for row in G], embedding=[[str(x) for x in row] for row in R]))
J = matrix(QQ, r['product'])
assert r['defect_rank'] == 1 and J != J.transpose()
form = (J + J.transpose())/2 - 1
assert form.det() < 0
record('compression_changed_nonorthogonal_basis', product=r['product'], defect_rank=1,
       symmetric_part_minus_identity_determinant=str(form.det()), euclidean_numerical_range_lower_bound_one_rejected=True)
same = compression(dict(schema='MetricCompressionDefectInput-v1', metric=[[2,0,0],[0,3,0],[0,0,5]], embedding=[[1,1],[0,1],[0,0]]))
assert same['equal_to_identity'] and same['defect_rank'] == 0
record('compression_hostile_strictness', product=same['product'])

# Shifted, wrapping addressed cells stress orientation and integral image.
for axes, origin in [([3], [0,0,0,2]), ([0,2], [2,0,2,0])]:
    r = cube(dict(schema='ActualCubeScaleInput-v1', axes=axes, origin=origin))
    n = len(axes)
    assert ZZ(r['total_index']) == 2**(n*3**(n-1))
    assert r['H0_image_index'] == 2**n
    for block in r['degree_lattices']:
        j = block['degree']
        expected = sorted([2**k for k in range(n-j+1)
                           for _ in range(math.comb(n,j)*math.comb(n-j,k))])
        assert block['smith'] == expected
    record('changed_wrapping_cube_' + str(n), axes=axes, origin=origin,
           total_index=r['total_index'], H0_image_index=r['H0_image_index'])
A, _, _ = haar(3)
W = matrix(ZZ, 8, 8, lambda i,j: (-1)**((i&j).bit_count()))
inclusion = A.change_ring(QQ).inverse()*W
assert inclusion.denominator() == 1 and abs(inclusion.det()) == 32
record('walsh_actual_sublattice_of_haar', transition_integral=True, inclusion_index=32)

# Low dimensions are where overlapping spectral-sequence degrees can fail.
base = dict(schema='K3ActualExtensionRequest-v1', receiver='theory389-literal-K3-D-C0-minus-C1', extension='nonzero-xi-tensor-s')
for ds in ([2], [2,3], [1,2,1,3]):
    r = k3(dict(base, polarization_type=list(ds)))
    g, e = len(ds), 10*math.prod(ds)
    a = lambda k: (math.comb(g,k) if 0<=k<=g else 0) + (math.comb(g,k-2) if 0<=k-2<=g else 0)
    independent = [2*a(k) + e*int(k==1) + e*int(k==g+1)
                   - int(k in (0,1)) - int(k in (g+1,g+2)) for k in range(g+3)]
    assert r['all_Ext_dimensions'] == independent
    assert sum((-1)**k*v for k,v in enumerate(independent)) == -(1+(-1)**g)*e
    assert r['evaluation_surjective'] is (True if g>=2 else None)
    record('changed_K3_dimension_' + str(g), polarization=ds, dimensions=independent,
           evaluation_rank=r['full_evaluation_rank'], semiregularity_guard_g_ge2=r['semiregularity_proved_for_g_ge2'])

# Actual distinct prime receiver, and orbit failure despite smoothness.
r = actual_prime_jacobian(7, 5)
assert r['inverse_pair_orbit'] == [1,2,3] and r['norm_scalar'] == '1'
record('changed_actual_CM7_over_F5', genus=3, orbit=r['inverse_pair_orbit'], norm='1')
try:
    actual_prime_jacobian(13, 3)
except ValueError as e:
    assert 'not transitive' in str(e)
    record('hostile_smooth_prime_curve_nontransitive_arithmetic_orbit', n=13, p=3, rejection=str(e))
else:
    raise AssertionError('incomplete arithmetic orbit admitted')

# The new rank-five specialization really is primitive in the retained basis.
d = json.loads((ROOT / 'campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json').read_text())
r = json.loads((ROOT / 'campaign-code/theory390/geometry/CM11-rational-chow-specialization-v1.json').read_text())
L = matrix(QQ, d['divisor_lattice_basis'])
S = matrix(ZZ, r['specialization']['specialization_matrix_rank5_to_full_NS25'])
assert S*L == matrix.identity(QQ,25)[:5,:]
assert list(S.elementary_divisors()) == [1]*5
cv = vector(QQ, r['full_NS_rational_C_over5_pairings'])
assert (S*cv)[0] == 1 and cv.denominator() == 5
record('CM11_specialization_and_rational_cycle_cross_check', smith=[1]*5,
       rational_cycle_theta_degree='1', denominator='5', inherited_full_NS_marking_required=True)

# Two nonunits survive separately; symmetric replication is a prime guard.
for p in (2,3,5):
    for power in (1,3):
        modulus = p**power
        kernels = [sum((a*x)%modulus == 0 for x in range(modulus)) for a in (2,5)]
        assert kernels == [math.gcd(a,modulus) for a in (2,5)]
record('independent_2_5_finite_cokernel_sizes', primes=[2,3,5], powers=[1,3],
       infinite_c0_statement_requires_written_inverse_limit_proof=True)

pins=[]
for path in [
    'campaign-code/theory390/geometry/advisory-packet-v1.json',
    'campaign-code/theory390/geometry/geometry-derivations-v1.md',
    'campaign-code/theory390/root/root-derivations-v1.md',
    'campaign-code/theory390/root/positive_chain_service_v1.py',
    'campaign-code/theory390/root/compression_metric_service_v1.py',
    'campaign-code/theory390/root/cube_scale_attachment_v1.py',
    'campaign-code/theory390/root/tag_cube_entropy_v1.py',
    'campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json']:
    b=(ROOT/path).read_bytes()
    pins.append(dict(path=path, sha256=hashlib.sha256(b).hexdigest(), bytes=len(b)))
out=dict(schema='Theory390GeometryRootSkepticalChecks-v1', automatic_promotions=0,
         checks=checks, pins=pins, scope='Changed and hostile checks only; no blanket historical replay.')
(OUT/'targeted-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(passed=len(checks), automatic_promotions=0)))
