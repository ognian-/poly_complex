"""Independent finite reconstruction for the Theory404 geometry review.

Reads producer evidence; writes only this review directory. No promotion.
"""
from pathlib import Path
from fractions import Fraction as Q
import hashlib, importlib.util, json, random, re, subprocess, sys
import sympy as s

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
GEO = ROOT / 'campaign-code/theory404/geometry'
pins = {}
def read(path):
    data = path.read_bytes()
    pins[str(path.relative_to(ROOT))] = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
    return json.loads(data)

service = OUT / 'reconstruction_service_v3.py' if '--reviewed-service' in sys.argv else GEO / 'reconstruction_service_v2.py'
spec = importlib.util.spec_from_file_location('reviewed_constructor', service)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
pins[str(service.relative_to(ROOT))] = {'sha256': hashlib.sha256(service.read_bytes()).hexdigest(), 'bytes': service.stat().st_size}
base = read(GEO / 'reconstruction-positive-v1.json')
sign_matrix = [[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]]

def request(basis, inverse=False):
    v = list(basis[:38]) + [Q(0)] * 80
    v += [basis[38] * int(i == j) + basis[39] * sign_matrix[i][j] for i in range(4) for j in range(4)]
    return {'schema': module.SCHEMA, 'marking': module.INVERSE_MARK if inverse else module.MARK,
            'coordinates': list(map(str, v))}

def recover(output):
    """Recover declared classes from actual signed cycles, independently of service arithmetic."""
    v = [Q(0)] * 40
    for row in output['signed_ideal_cycles']:
        name, c = row['cycle_id'], Q(row['coefficient'])
        assert row['dimension'] == 2 and row['multiplicity'] == 1 and row['ideal_generators']
        if '--reviewed-service' in sys.argv and name in ('W0','sigma_W0'):
            assert all(not re.search(r'\bc\b', equation) for equation in row['ideal_generators'])
            assert 'cube_root_3^3=3' in row['coefficient_field']['defining_relations']
        if name == 'pointS_times_A': v[0] += c
        elif name == 'S_times_pointA': v[1] += c
        elif name in ('W0', 'sigma_W0'):
            v[38 if name == 'W0' else 39] += c
            for k, m in [(0,8),(1,3),(2,3),(3,4),(4,3),(5,4)]: v[k] += m*c
        else:
            divisor, factor = name.split('_times_F')
            j = int(factor) - 1
            if divisor[0] == 'D': v[2 + 2*int(divisor[1:]) + j] += c
            else:
                v[22 + 2*int(divisor[1:]) + j] += c
                v[2+j] += c
                v[4+j] += c
    if output['marking'] == module.INVERSE_MARK:
        for k in range(22,38): v[k] = -v[k]
    return v

positive = 0
for inverse in [False, True]:
    for k in range(40):
        basis = [Q(int(i == k)) for i in range(40)]
        output = module.run(request(basis, inverse))
        assert output['status'] == 'checked'
        assert recover(output) == basis == list(map(Q, output['complete40_basis_coefficients']))
        assert output['projective_ideal_output_complete'] and not output['original_Betti_input_adapter']
        positive += 1
    rng = random.Random(404)
    for _ in range(8):
        basis = [Q(rng.randrange(-13,14), rng.randrange(1,12)) for _ in range(40)]
        output = module.run(request(basis, inverse))
        assert recover(output) == basis == list(map(Q, output['complete40_basis_coefficients']))
        positive += 1

hostiles = 0
zero = [Q(0)] * 40
for k in range(38,134):
    q = request(zero)
    q['coordinates'][k] = '1'
    assert module.run(q)['status'] == 'rejected'
    hostiles += 1
for k in range(134):
    for wrong in [True, 0.25]:
        q = request(zero)
        q['coordinates'][k] = wrong
        try: module.run(q)
        except ValueError: pass
        else: raise AssertionError(('bad exact rational accepted', k, wrong))
        hostiles += 1
for label in ['rho18-S-times-Eplus-Eomega-Ctransport-rational-v1', 'rho18-S-times-Eplus-Eomega-Ctransport-v1']:
    q = request(zero); q['marking'] = label
    try: module.run(q)
    except ValueError: pass
    else: raise AssertionError('ambiguous old marking accepted')
    hostiles += 1
for text in [json.dumps(request(zero))[:-1] + ',"schema":"Theory404MarkedHodgeInput-v1"}',
             json.dumps(request(zero)).replace('"0"', 'NaN', 1)]:
    p = subprocess.run(['python', str(service)], input=text, text=True, capture_output=True)
    assert p.returncode == 2 and json.loads(p.stdout)['status'] == 'rejected'
    hostiles += 1

# All eight affine leaf charts are reconstructed from the original monomial ideal.
A,B,z,w,v,beta,q,r = s.symbols('A B z w v beta q r')
leaves = []
for swap in [False, True]:
    aa,bb,zz,ww = (B,A,w,z) if swap else (A,B,z,w)
    ideal = [A*w,B*z,z*w]
    first = [s.expand(f.subs(ww,zz*v)) for f in ideal]
    second_easy = [s.expand(f.subs(v,bb*q)) for f in first]
    gcd = s.polys.polytools.terms_gcd(s.gcd_list(second_easy))
    residual = [s.cancel(f/gcd) for f in second_easy]
    assert 1 in residual
    leaves.append({'swap': swap, 'last_pivot': None, 'gcd': str(gcd), 'unit': residual.index(1)})
    second = [s.expand(f.subs(bb,v*beta)) for f in first]
    for pivot, substitution in [(aa,{beta:aa*q,zz:aa*r}), (beta,{aa:beta*q,zz:beta*r}), (zz,{aa:zz*q,beta:zz*r})]:
        final = [s.expand(f.subs(substitution, simultaneous=True)) for f in second]
        gcd = s.polys.polytools.terms_gcd(s.gcd_list(final))
        residual = [s.cancel(f/gcd) for f in final]
        assert 1 in residual
        # The final exceptional parameter occurs to order two generically.
        assert min(s.Poly(f,pivot).degree() for f in final) == 2
        leaves.append({'swap':swap, 'last_pivot':str(pivot), 'gcd':str(gcd), 'unit':residual.index(1)})
assert len(leaves) == 8
genus = (8-1)*(8-2)//2
surface_b2 = 8*(8**2-4*8+6)-2
exceptional = [64*surface_b2,16*(2+4*genus**2),512*2]
assert exceptional == [19328,28256,1024] and sum(exceptional) == 48608

# Frame invertibility is the algebraic product-metric identity, independent of samples.
x,y,z = s.symbols('x y z', real=True)
n = s.Matrix([x,y,z]); sphere = x*x+y*y+z*z-1
frame = n.T.col_join(s.eye(3)-n*n.T)
for entry in frame.T*frame-s.eye(3): assert s.rem(s.expand(entry),sphere,x) == 0
e3 = s.Matrix([0,0,1]); a=e3-z*n; k=e3.cross(n)
metric = 2*s.eye(3)-z*z*n*n.T+a*a.T+n*k.T+k*n.T
assert s.rem(s.expand(metric.det()-(3-z*z)**2),sphere,x) == 0

# Quartic invariant and conductor identities.
k=s.symbols('k')
I=12*(2*k)-3*2*(k-6)+(-3)**2
J=72*(-3)*(2*k)+9*2*(-3)*(k-6)-27*(k-6)**2-27*4*(2*k)-2*(-3)**3
j=s.factor(6912*I**3/(4*I**3-J**2))
assert s.factor(j + 6912*(2*k+5)**3/((k-2)**3*(k+2))) == 0
assert j.subs(k,s.Rational(-5,2)) == 0
assert (4*I**3-J**2).subs(k,s.Rational(-5,2)) != 0
t,ss=s.symbols('t ss'); xx=t*(t-ss); yy=t*t*(t-ss)
assert s.expand(yy**2-ss*xx*yy-xx**3) == 0

output={'schema':'Theory404IndependentGeometryChecks-v1','status':'PASS','automatic_promotions':0,
        'service_positive_checks':positive,'service_hostile_checks':hostiles,
        'all40_in_both_named_conventions':True,'independent_cycle_class_recovery':True,
        'all80_off_type_and_all16_singleton_matrix_controls_rejected':True,
        'octic_leaf_charts':leaves,'exceptional_H4_dimensions':exceptional,
        'rank7_global_frame_reconstruction':True,'quartic_and_conductor_identities':True,
        'input_pins':pins,'bounds':'Exact finite algebra and service tests; global claims separately reviewed in prose. No original-marking integration replay.'}
(OUT/('independent-geometry-reviewed-service-output-v1.json' if '--reviewed-service' in sys.argv else 'independent-geometry-output-v1.json')).write_text(json.dumps(output,indent=2)+'\n')
print('PASS',positive,'positive service cases,',hostiles,'hostile cases, eight independent octic leaves, frame/quartic/conductor identities')
