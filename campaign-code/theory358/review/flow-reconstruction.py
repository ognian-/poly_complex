"""Independent Fraction/incidence review; production imported only after reconstruction."""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
V = tuple(product(range(3), repeat=4))
VI = {v: i for i, v in enumerate(V)}
A = tuple(tuple(combinations(range(4), d)) for d in range(5))
N = tuple(len(V)*len(a) for a in A)


def addr(v, axes): return VI[tuple(v)]*len(A[len(axes)])+A[len(axes)].index(tuple(axes))
def cell(d, address):
    v, k = divmod(address, len(A[d])); return V[v], A[d][k]
def add(out, k, value):
    out[k] = out.get(k, 0)+value
    if not out[k]: del out[k]
def difference(a, b):
    out = dict(a)
    for k, v in b.items(): add(out, k, -v)
    return out
def boundary(d, c):
    out = {}
    for address, value in c.items():
        v, axes = cell(d, address)
        for k, j in enumerate(axes):
            face = axes[:k]+axes[k+1:]
            w = tuple((x+int(i==j)) % 3 for i, x in enumerate(v))
            add(out, addr(w, face), value*(-1)**k)
            add(out, addr(v, face), -value*(-1)**k)
    return out
def evaluate(cochain, chain): return sum((cochain.get(a, 0)*c for a, c in chain.items()), Q(0))
COLUMNS = tuple(tuple(boundary(d, {a: 1}) for a in range(N[d])) for d in range(5))
def delta(d, c):
    return {a: z for a, b in enumerate(COLUMNS[d+1]) if (z := evaluate(c, b))}
def periods(c):
    out = {('attachment', a): evaluate(c, COLUMNS[4][a]) for a in range(81)}
    for axes in A[3]:
        torus = {}
        for entries in product(range(3), repeat=3):
            p = dict(zip(axes, entries)); torus[addr(tuple(p.get(j, 0) for j in range(4)), axes)] = 1
        assert not boundary(3, torus)
        out[('torus', axes)] = evaluate(c, torus)
    return out
def norm(c): return max(map(abs, c.values()), default=Q(0))
def centered(z):
    z += Q(1, 2); return z-z.numerator//z.denominator-Q(1, 2)
def read_rows(d, rows):
    out = {}
    for a, text in rows:
        assert type(a) is int and 0 <= a < N[d] and a not in out
        z = Q(text); assert z and str(z)==text; out[a] = z
    return out
def serialize(c): return [[a, str(z)] for a, z in sorted(c.items())]
def map_cell(d, address, permutation, translation):
    v, axes = cell(d, address)
    w = [0]*4
    for i, x in enumerate(v): w[permutation[i]] = (x+translation[permutation[i]]) % 3
    ordered = tuple(permutation[i] for i in axes)
    sign = (-1)**sum(ordered[i]>ordered[j] for i in range(d) for j in range(i+1, d))
    return addr(tuple(w), tuple(sorted(ordered))), sign
def move(d, c, permutation, translation):
    out = {}
    for a, z in c.items():
        b, s = map_cell(d, a, permutation, translation); add(out, b, s*z)
    return out
def swap(missing):
    p = list(range(4)); p[0], p[missing] = p[missing], p[0]; return tuple(p)


def main():
    certificate_path = ROOT/'campaign-code/theory358/work2/unit-flow-certificate.json'
    certificate = json.loads(certificate_path.read_text())
    unit_g = read_rows(3, certificate['unit_flow'])
    unit_h = read_rows(2, certificate['coboundary_primitive'])
    e = {3: Q(1)}
    assert certificate['template_edge_address']==3
    assert N == (81, 324, 486, 324, 81)
    assert norm(unit_g)==Q(1, 8)
    assert delta(2, unit_h)==difference(unit_g, e)
    assert periods(unit_g)==periods(e)
    assert len(periods(unit_g))==85
    assert all(not boundary(3, b) for b in COLUMNS[4])
    assert not boundary(4, {a: 1 for a in range(81)})
    template_lower = COLUMNS[4][0]
    assert sum(map(abs, template_lower.values()))==8 and evaluate(e, template_lower)==-1
    # Every orientation permutation and every deck generator commutes with
    # incidence, independently, on all actual basis cells through degree3.
    permutation_checks = deck_checks = address_bijections = 0
    for missing in range(4):
        p = swap(missing)
        for d in range(4):
            image = [map_cell(d, a, p, (0,)*4)[0] for a in range(N[d])]
            assert len(set(image))==N[d]; address_bijections += 1
            if not d: continue
            for a in range(N[d]):
                assert boundary(d, move(d, {a: 1}, p, (0,)*4))==move(d-1, COLUMNS[d][a], p, (0,)*4)
                permutation_checks += 1
    for j in range(4):
        translation = tuple(int(i==j) for i in range(4))
        for d in range(1, 4):
            for a in range(N[d]):
                assert boundary(d, move(d, {a: 1}, tuple(range(4)), translation))==move(d-1, COLUMNS[d][a], tuple(range(4)), translation)
                deck_checks += 1
    # Independently construct dense exact inputs; never call producer fixture
    # or family_input to obtain the family identity being checked.
    dense_h = {a: Q(a%19-9, 37) for a in range(486) if a%19!=9}
    dense_J = {a: Q(a%7-3) for a in range(324) if a%7!=3}
    dense_delta = delta(2, dense_h)
    orbits = []; seen = set()
    for edge in range(324):
        origin, axes = cell(3, edge); missing = next(j for j in range(4) if j not in axes)
        p = swap(missing); moved_e = move(3, e, p, origin)
        assert set(moved_e)=={edge}; seen.add(edge); sign = moved_e[edge]
        g = {a: sign*z for a, z in move(3, unit_g, p, origin).items()}
        h = {a: sign*z for a, z in move(2, unit_h, p, origin).items()}
        assert delta(2, h)==difference(g, {edge: 1})
        assert norm(g)==Q(1, 8) and periods(g)==periods({edge: 1})
        lower = COLUMNS[4][VI[origin]]
        assert not boundary(3, lower) and len(lower)==8
        assert evaluate({edge: 1}, lower)==(-1)**(missing+1)
        orbits.append({'edge': edge, 'missing_axis': missing, 'origin': list(origin),
            'transport_orientation_sign': int(sign), 'all324_coboundary_equations': True,
            'all85_period_equalities': True, 'unit_norm': '1/8'})
    assert len(seen)==324
    # Production import occurs only after the full independent reconstruction.
    sys.path.insert(0, str(ROOT/'apoly'))
    import theory358_flow as producer
    exact_native_runs = []; hostile = []
    def exercise(edge, t):
        origin, axes = cell(3, edge); missing = next(j for j in range(4) if j not in axes)
        p = swap(missing); sign = move(3, e, p, origin)[edge]
        input_f = dict(dense_delta)
        for a, z in dense_J.items(): add(input_f, a, z)
        if t: add(input_f, edge, t)
        packet = {'schema': 'Theory358NativeFlowInput-v1', 'edge': edge, 'parameter': str(t),
            'input_cochain': serialize(input_f), 'given_primitive': serialize(dense_h),
            'given_integer_cochain': serialize(dense_J), 'automatic_promotions': 0}
        native = producer.receive_packet(packet)
        assert native['accepted'] is True and native['automatic_promotions']==0
        output = native['analysis']['result']['construction']
        g = read_rows(3, output['output_cochain']); h = read_rows(2, output['coboundary_primitive'])
        correction = read_rows(3, output['integral_correction'])
        expected_g = {a: t*sign*z for a, z in move(3, unit_g, p, origin).items() if t*z}
        assert g==expected_g and correction=={a: -z for a, z in dense_J.items()}
        residual = difference(difference(g, input_f), correction)
        assert delta(2, h)==residual
        before, after = periods(input_f), periods(g)
        assert all((after[k]-before[k]).denominator==1 for k in before)
        lower = COLUMNS[4][VI[origin]]
        assert read_rows(3, output['lower_cycle'])==lower
        assert abs(centered(evaluate(input_f, lower)))==abs(t)
        assert norm(g)==abs(t)/8==Q(output['exact_family_optimum'])
        assert output['arbitrary_rank84_optimum_supplied'] is False and output['original_C4_added']==0
        exact_native_runs.append({'edge': edge, 'parameter': str(t), 'dense_input_nonzero_cells': len(input_f),
            'norm_and_lower_bound': str(abs(t)/8), 'all85_period_differences_integral': True,
            'all324_literal_coboundary_equations': True})
        return packet
    # Root already runs all324 expensive native constructions. Independent
    # signed incidence checks above cover every orbit; a bounded native set
    # checks the cross-implementation contract without repeating that audit.
    for edge, t in [(3, Q(1, 10)), (0, Q(-1, 2)), (1, Q(0)),
                    (2, Q(1, 2)), (111, Q(-1, 7)), (323, Q(1, 7))]: exercise(edge, t)
    valid = exercise(3, Q(1, 10))
    def reject(label, packet):
        try: producer.receive_packet(packet)
        except (ValueError, TypeError, ZeroDivisionError, ArithmeticError) as error:
            hostile.append({'case': label, 'status': 'rejected', 'exception_type': type(error).__name__, 'message': str(error)})
        else: raise AssertionError('accepted hostile input '+label)
    reject('metadata_only', {'description': 'flow source card'})
    for key, value in [('edge', True), ('edge', 324), ('parameter', '2/3'), ('parameter', '0.10'), ('automatic_promotions', 1)]:
        bad = deepcopy(valid); bad[key] = value; reject(key+'='+str(value), bad)
    bad = deepcopy(valid); bad['input_cochain'][0][1] = str(Q(bad['input_cochain'][0][1])+Q(1, 7)); reject('input_outside_given_family', bad)
    bad = deepcopy(valid); bad['given_integer_cochain'][0][1] = '1/2'; reject('nonintegral_correction', bad)
    bad = deepcopy(valid); bad['given_primitive'].append(bad['given_primitive'][0]); reject('duplicate_primitive_address', bad)
    tampered = deepcopy(certificate); tampered['unit_flow'][0][1] = '1/9'
    temporary = OUT/'flow-tampered-certificate.json'
    temporary.write_text(json.dumps(tampered, sort_keys=True, indent=2)+'\n')
    original_path = producer.CERTIFICATE
    producer.CERTIFICATE = str(temporary.relative_to(ROOT))
    try: reject('tampered_unit_certificate', valid)
    finally: producer.CERTIFICATE = original_path
    unit_periods = [{'kind': key[0], 'address_or_axes': key[1], 'input': str(z),
                    'flow': str(periods(unit_g)[key])} for key, z in periods(e).items()]
    pins = ['apoly/theory358_flow.py', 'campaign-code/theory358/work2/unit-flow-certificate.json',
            'apoly/theory348_integral.py', 'apoly/theory349_integral.py', 'apoly/theory345_overlap.py']
    result = {'schema': 'Theory358IndependentFlowReview-v1', 'status': 'PASS',
        'independent_backend': 'stdlib Fraction and independently written cubical incidence/address/period/transport formulas',
        'producer_import_before_independent_math_checks': False,
        'cochain_cells': 324, 'primitive_cells': 486, 'unit_norm': '1/8',
        'full_period_count': 85, 'unit_periods': unit_periods,
        'all_unit_coboundary_equations_checked': 324, 'all324_edge_orbits': orbits,
        'signed_permutation_basis_incidence_checks': permutation_checks,
        'deck_generator_basis_incidence_checks': deck_checks, 'address_bijections': address_bijections,
        'dense_native_executions': exact_native_runs, 'dense_native_execution_count': len(exact_native_runs),
        'dense_primitive_nonzero_cells': len(dense_h), 'dense_integer_nonzero_cells': len(dense_J),
        'hostile_controls': hostile, 'modular_global_lower_proof': 'For retained cycle B_v with l1=8, any admissible cochain g has g(B_v)=sign*t+integer. For |t|<=1/2 its absolute value is at least|t|; hence8||g||infinity>=|t|. The independently reconstructed flow attains|t|/8.',
        'nonclaims': ['No arbitrary rank84 phase optimum', 'No canonical or natural choice of unit flow',
            'No original C4 attachment', 'No integral weight-filtration comparison', 'No RDIC analytic/Floer response',
            'No kernel formal verification'],
        'physical_pins': [{'path': p, 'sha256': sha256((ROOT/p).read_bytes()).hexdigest()} for p in pins],
        'automatic_promotions': 0}
    (OUT/'flow-review.json').write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'all324_edge_orbits': len(orbits),
        'all85_periods': len(unit_periods), 'dense_native_executions': len(exact_native_runs),
        'hostile_controls': len(hostile), 'automatic_promotions': 0}))


if __name__=='__main__': main()
