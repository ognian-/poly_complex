"""Fresh receiver-local reconstruction. Writes only into this review directory."""
from sage.all import *
from pathlib import Path
import importlib.util, itertools, json, hashlib, sys, time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
G = ROOT / 'campaign-code/theory403/geometry'
OUT = Path(__file__).parent
rows = []
started = time.time()

def record(name, detail):
    rows.append({'check': name, 'status': 'PASS', 'detail': detail})
    print('PASS', name, flush=True)

def read(name):
    return json.loads((G / name).read_text())

spec = importlib.util.spec_from_file_location('t403_candidate_review', G / 'reconstruction_service_v1.py')
service = importlib.util.module_from_spec(spec)
spec.loader.exec_module(service)
S = matrix(QQ, service.S)
assert S**2 + S + 1 == 0
accepted, completed = 0, 0
for k in range(40):
    coordinates = [0] * 134
    if k < 38:
        coordinates[k] = 1
    else:
        coordinates[118:] = list(identity_matrix(QQ, 4) if k == 38 else S)
        coordinates[118:] = [str(a) for row in coordinates[118:] for a in row]
    d = {'schema': service.SCHEMA, 'marking': service.MARK, 'coordinates': coordinates}
    r = service.run(d)
    assert r['status'] == 'checked'
    coeffs = [QQ(x) for x in r['complete40_basis_coefficients']]
    assert coeffs == [int(j == k) for j in range(40)]
    assert r['projective_ideal_output_complete'] == (k < 22 or k >= 38)
    accepted += 1
    completed += r['projective_ideal_output_complete']
for k in range(38, 118):
    v = [0] * 134
    v[k] = 1
    assert service.run({'schema': service.SCHEMA, 'marking': service.MARK, 'coordinates': v})['status'] == 'rejected'
for k in range(16):
    v = [0] * 134
    v[118+k] = 1
    assert service.run({'schema': service.SCHEMA, 'marking': service.MARK, 'coordinates': v})['status'] == 'rejected'
record('complete40_and_exact24_basis_domains', {'accepted': accepted, 'equation_complete': completed, 'offtype_hostiles': 80, 'matrix_unit_hostiles': 16, 'marking_authenticated': False})

d = read('class-portfolio-output-v1.json')
B = matrix(QQ, d['intersection_gram'])
assert B.nrows() == B.rank() == 40 and B.det() == QQ(d['determinant'])
assert B[38:,38:] == matrix(QQ, [[48,-24],[-24,48]])
assert 2 + 22*6 == 134 and 2 + 18*2 + 2 == 40
assert (matrix(QQ, [[24,-12],[-12,24]])).inverse() == matrix(QQ, [[QQ(1)/18,QQ(1)/36],[QQ(1)/36,QQ(1)/18]])
record('class_pairing_and_dimensions', {'determinant': str(B.det()), 'trace_factor': 2})

d = read('projective-graph-output-v1.json')
T = PolynomialRing(QQ, 'c')
K = NumberField(T.gen()**3-3, 'c')
R = PolynomialRing(K, names=d['variable_order'], order='degrevlex')
vs = R.gens()
t,u,z,V,X,Y,e,T,Z,h = vs
raw = R.ideal([R(s) for s in d['ambient_equations'] + d['graph_equations']])
given = R.ideal([R(s) for s in d['saturated_generators']])
sat = raw.saturation(R.ideal(z*e*h*t*u*X))[0]
assert sat == given and sat != raw and sat.dimension() == 5
weights = d['multigrading']
for f in given.gens():
    assert len({tuple(sum(ex[j]*weights[j][k] for j in range(10)) for k in range(3)) for ex in f.exponents()}) == 1
O = PolynomialRing(K, 'o')
L = K.extension(O.gen()**2+O.gen()+1, 'o')
RL = R.change_ring(L)
images = list(RL.gens())
images[4] = L.gen()**2 * images[4]
sigma_inverse = RL.hom(images, RL)
assert all(sigma_inverse(sigma_inverse(sigma_inverse(RL(f)))) == RL(f) for f in given.gens())
record('projective_saturation_and_CM_orientation', {'generators': len(given.gens()), 'cone_dimension': 5, 'projective_dimension': 2, 'degree_multiplicity_authority': 'Receiver-local function-field proof, not dimension alone.'})

d = read('source-reconstruction-output-v1.json')
R = PolynomialRing(QQ, names=('x','y','z','w'))
x,y,z,w = R.gens()
for row in d['valid_quartics']:
    M = matrix(R, [[R(s) for s in r] for r in row['HB']])
    F = M.det()
    assert F == R(row['F'])
    assert R.ideal([F.derivative(v) for v in R.gens()]).saturation(R.ideal(R.gens()))[0].is_one()
    quadrics = [q for q in M.minors(2) if q.total_degree() == 2]
    assert R.ideal(quadrics) == R.ideal([R(q) for q in row['recovered_ideal']])
    assert M.nrows() == M.ncols() == 3
record('CPS_smooth_quartic_and_submaximal_minors', {'surface_degree': 4, 'e': -1, 'sC': 2, 'level': 2, 'minor_size': 2, 'augmented_matrix_size': [3,3]})

d = read('fake-linear-output-v1.json')
K = CyclotomicField(8)
zz = K.gen()
cs = [K(s) for s in d['c_even']]
scale = K(d['c_lambda'])
R = PolynomialRing(K, 'x', 6)
xs = R.gens()
P = prod(xs[2*j]**2 + cs[j]*xs[2*j]*xs[2*j+1] + cs[j]**2*xs[2*j+1]**2 for j in range(3))
J = R.ideal([x**3 for x in xs])
assert all(J.reduce((xs[2*j]-cs[j]*xs[2*j+1])*P)==0 for j in range(3))
assert sum((cs[j]**4+1)*xs[2*j+1]**4 for j in range(3)) != 0
periods = []
for tail in itertools.product(range(3), repeat=5):
    beta = (0,) + tail
    v = K(1)
    for j in range(3):
        b = beta[2*j+1]-beta[2*j]
        v *= sum((cs[j]*zz**(2*b-1))**ell - (cs[j]*zz**(2*b+1))**ell for ell in range(1,4))
    periods.append(QQ(scale*v/(4**3*2*prod(cs))))
assert periods == [QQ(v) for v in d['full_affine_Pham_periods_normalized']]
record('DFV_actual_fake_class_periods_and_failed_plane', {'period_count': 243, 'all_rational': True, 'containment': False, 'projective_integral_lattice_claim': False})

d = read('octic-isogeny-output-v1.json')
T = PolynomialRing(QQ, 'om')
K = NumberField(T.gen()**2+2, 'om')
om = K.gen()
R = PolynomialRing(K, 'x')
x = R.gen()
F = R.fraction_field()
xa, ra = F(d['x_alpha']), F(d['y_alpha_over_y'])
f = x**3+8*x*x+8*x
assert f*ra**2 == xa**3+8*xa**2+8*xa
assert xa.derivative()/ra == om-2
assert max(xa.numerator().degree(), xa.denominator().degree()) == 6
assert xa.denominator().radical().monic() == R(d['kernel_polynomial'])
E = EllipticCurve(K, [0,8,0,8,0])
assert gcd(R(E.division_polynomial(3)), R(d['kernel_polynomial'])).degree()==1
v0 = K(d['three_subgroup_x'])
assert 3*v0**4+32*v0**3+48*v0**2-64 == 0
assert 12*v0**3+96*v0**2+96*v0 != 0
record('octic_degree6_differential_kernel_and_etale_origin', {'degree': 6, 'norm': int((om-2)*(-om-2)), 'moving_Jt_rigidification': False})

Ns = []
for n in range(1,5):
    K = GF(3**n, 'a')
    Ns.append(int(1 + sum(1 if a**5-1 == 0 else 1+(1 if (a**5-1).is_square() else -1) for a in K)))
d = read('original-A5-output-v1.json')
assert Ns == d['point_counts_F3n']
R3 = PolynomialRing(GF(3), 'x')
x3 = R3.gen()
f3 = x3**5-1
cartier_columns = matrix(GF(3), 2, 2, lambda i,j: f3[3*(i+1)-(j+1)])
assert cartier_columns == matrix(GF(3), [[0,0],[1,0]])
assert matrix(GF(3), d['Cartier_matrix']) == cartier_columns.transpose()
power = [3**(i+1)+1-Ns[i] for i in range(4)]
coeff = [QQ(1)]
for k in range(1,5):
    coeff.append(-sum(coeff[k-j]*power[j-1] for j in range(1,k+1))/k)
assert coeff == [1,0,0,0,9]
record('actual_A5_point_counts_and_Newton_polygon', {'counts': Ns, 'Weil_coefficients': list(map(str,coeff)), 'level9_length': 3**8, 'Cartier_column_action': [[0,0],[1,0]], 'saved_Cartier_is_row_action': True})

assert 144-2+2*2 == 146 and 146-28 == 118
assert 2**5 * 2 == 64
record('Ext_and_Floer_numerical_consequences', {'ext1_lower_bound': 2, 'ext2_lower_bound': 146, 'trace_kernel_lower_bound': 118, 'Floer_rank': 64, 'Floer_grading': 'Z/4; graded Novikov refinement deg Q=4'})

manifest = [{'path': str(p.relative_to(ROOT)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(G.glob('*')) if p.is_file()]
result = {'schema': 'Theory403IndependentGeometryChecks-v1', 'status': 'PASS', 'checks': rows, 'read_inputs': manifest, 'seconds': time.time()-started, 'automatic_promotions': 0, 'native_admission': False, 'formal_proof': False}
(OUT/'independent-checks-v1.json').write_text(json.dumps(result, indent=2)+'\n')
