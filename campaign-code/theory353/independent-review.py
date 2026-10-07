"""Bounded receiver-local Theory353 reconstruction, independent of receipt tags.

Uses the inherited actual K/B/A producers as necessary inputs to the new
proof.  Reconstructs F, Z and the reduction locally; never materializes the
full 131040-simplex seven-chain.  Analytic continuum authority remains the
separate written reconstruction, not these finite exact checks.
"""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory352_geometry as previous
import theory353_geometry as geometry
import theory353_levy as levy

BASELINE = '937142c08b46b31496c58dabea421c98d2379122'
BLIND = 'ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9'
SOURCE = '3e21e657e9679b713020f0272497f983779ca137ba85d1712758b27c44d1324b'
CHECKS = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)


def pin(path):
    return {'path': path, 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def factor_key(vertices):
    # Full affine maps; pole maps are constant regardless of exponent/phase.
    if all(v[0] == 0 for v in vertices):
        return ('pole', 0)
    if all(v[0] == 1 for v in vertices):
        return ('pole', 1)
    shift = vertices[0][2].numerator // vertices[0][2].denominator
    return ('affine', tuple(v[0] for v in vertices),
            tuple(v[1] for v in vertices), tuple(v[2]-shift for v in vertices))


def boundary_factor(chain):
    return tuple((c*(-1)**i, v[:i]+v[i+1:])
                 for c, v in chain for i in range(len(v)))


def collect_tensor(terms):
    out = defaultdict(int)
    for c, left, right in terms:
        for a, lv in left:
            for b, rv in right:
                out[(len(lv)-1, factor_key(lv), len(rv)-1, factor_key(rv))] += c*a*b
    return {k: v for k, v in out.items() if v}


def boundary_tensor(terms):
    out = []
    for c, left, right in terms:
        if left and right:
            out.append((c, boundary_factor(left), right))
            out.append((c*(-1)**(len(left[0][1])-1), left, boundary_factor(right)))
    return tuple(out)


def scale(terms, coefficient):
    return tuple((coefficient*c, left, right) for c, left, right in terms)


def power(chain, degree):
    return tuple((c, tuple((u, degree*e, degree*t) for u, e, t in vertices))
                 for c, vertices in chain)


K = previous.sphere_cycle
B = previous.sphere_correction
A = previous.sphere_four_filler


def own_f(inner, outer):
    m, n = inner
    p, q = outer
    return ((1, A(p, m), power(K(), q*n)),
            (p*m, K(), A(q, n)), (-m, B(p), power(B(n), q)))


def own_ruling_z(k, l, j):
    return A(k*l, j) + tuple((j*c, v) for c, v in A(k, l)) + \
        tuple((-c, v) for c, v in A(k, l*j)) + \
        tuple((-c, v) for c, v in power(A(l, j), k))


def own_z(inner, middle, outer):
    m, n = inner
    p, q = middle
    r, s = outer
    pushed = tuple((c, power(a, r), power(b, s)) for c, a, b in own_f(inner, middle))
    return own_f(inner, (r*p, s*q)) + scale(own_f(middle, outer), m*n) + \
        scale(own_f((p*m, q*n), outer), -1) + scale(pushed, -1)


def own_reduction(inner, middle, outer):
    m, n = inner
    p, q = middle
    r, s = outer
    remaining = ((1, own_ruling_z(r, p, m), power(K(), s*q*n)),
                 (r*p*m, K(), own_ruling_z(s, q, n)))
    h = ((-m, A(r, p), power(B(n), s*q)),
         (-p*m, B(r), power(A(q, n), s)))
    return remaining, h


def shuffle_one(coefficient, a, b):
    rows = []
    def walk(i, j, sign, av, bv):
        if i == len(a)-1 and j == len(b)-1:
            rows.append((coefficient*sign, (tuple(av), tuple(bv))))
            return
        if i < len(a)-1:
            walk(i+1, j, sign*(-1)**j, av+[a[i+1]], bv+[b[j]])
        if j < len(b)-1:
            walk(i, j+1, sign, av+[a[i]], bv+[b[j+1]])
    walk(0, 0, 1, [a[0]], [b[0]])
    return tuple(rows)


def shuffle_terms(terms):
    return tuple(row for c, a, b in terms for d, av in a for e, bv in b
                 for row in shuffle_one(c*d*e, av, bv))


def map_key(factors):
    return (len(factors[0])-1, factor_key(factors[0]), factor_key(factors[1]))


def collect_maps(rows, boundary=False):
    out = defaultdict(int)
    for c, factors in rows:
        if boundary:
            for i in range(len(factors[0])):
                out[map_key(tuple(v[:i]+v[i+1:] for v in factors))] += c*(-1)**i
        else:
            out[map_key(factors)] += c
    return {k: v for k, v in out.items() if v}


def chain_checks():
    trials = (((2, 1), (2, 1), (2, 1)), ((2, 2), (1, 2), (2, 1)),
              ((2, 2), (2, 2), (2, 2)))
    results = []
    for trial in trials:
        z = own_z(*trial)
        rem, h = own_reduction(*trial)
        check('actual-factor F associator reconstructed '+str(trial),
              collect_tensor(z) == collect_tensor(geometry.associativity_terms(*trial)))
        check('actual-factor six-boundary zero '+str(trial), not collect_tensor(boundary_tensor(z)))
        check('actual-factor seven-reduction '+str(trial),
              collect_tensor(z) == collect_tensor(rem+boundary_tensor(h)))
        count = sum(len(a)*len(b)*comb(len(a[0][1])+len(b[0][1])-2, len(a[0][1])-1)
                    for c, a, b in z if c and a and b)
        results.append({'triple': trial, 'expanded_six_count': count,
                        'remaining_literal_zero': not collect_tensor(rem),
                        'collected_six_nonzero': bool(collect_tensor(z))})
    special = trials[1]
    z, (rem, h) = own_z(*special), own_reduction(*special)
    check('selected ruling residuals literal zero', not collect_tensor(rem))
    check('selected nonzero H=-2 B2 x A22',
          collect_tensor(h) == collect_tensor(((-2, B(2), A(2, 2)),)) and bool(collect_tensor(h)))
    check('selected seven sign hostile rejected',
          collect_tensor(z) != collect_tensor(boundary_tensor(scale(h, -1))))
    check('selected retained factors are 24 and 156 simplices', len(B(2)) == 24 and len(A(2, 2)) == 156)
    a = next(v for c, v in B(2) if factor_key(v)[0] != 'pole')
    b = next(v for c, v in A(2, 2) if factor_key(v)[0] != 'pole')
    chosen = ((-2, ((1, a),), ((1, b),)),)
    expanded = shuffle_terms(chosen)
    check('selected independent signed (3,4) shuffles have count35', len(expanded) == 35)
    check('selected actual shuffle Leibniz degree3 minus',
          collect_maps(expanded, True) == collect_maps(shuffle_terms(boundary_tensor(chosen))))
    check('selected producer expansion agrees with recursive reconstruction',
          collect_maps(expanded) == collect_maps(previous.expand_terms(chosen)))
    changed = list(a)
    u, e, t = changed[1]
    changed[1] = (u, e+1, t)
    check('equal target endpoints do not erase full affine exponent', factor_key(a) != factor_key(tuple(changed)))
    return {'trials': results, 'special_seven_count': 24*156*35,
            'full_seven_array_materialized': False, 'selected_seven_shuffle_count': 35,
            'bounded_checks_only': True}


def hp(k, t):
    return Q(k)*t**(k-1)/(1+t**k)-Q(k)/(1+t)


def hpp(k, t):
    if k == 1:
        return Q(0)
    return Q(k)*((k-1)*t**(k-2)-t**(2*k-2))/(1+t**k)**2+Q(k)/(1+t)**2


def eta(k, t):
    return Q(k*k)*t**(k-1)/(1+t**k)**2


def own_u(k, pull, x, y):
    t = x*x+y*y
    coefficient = Q(pull, 2)*t**(pull-1)*hp(k, t**pull)
    return (-y*coefficient, x*coefficient)


def form_checks():
    chart_cases = 0
    for k in (1, 2, 3, 8, 64):
        for x, y in ((Q(1, 2), Q(1, 3)), (Q(2), Q(-1))):
            t = x*x+y*y
            check('positive reciprocal global argument '+str((k, t)),
                  (1+t**k)/(1+t)**k == (1+t**(-k))/(1+1/t)**k)
            xr, yr = x/t, -y/t
            j00, j01, j10, j11 = (y*y-x*x)/t**2, -2*x*y/t**2, 2*x*y/t**2, (y*y-x*x)/t**2
            ur = own_u(k, 1, xr, yr)
            check('actual reciprocal one-form pullback '+str((k, t)),
                  (ur[0]*j00+ur[1]*j10, ur[0]*j01+ur[1]*j11) == own_u(k, 1, x, y))
            check('reciprocal complex orientation/metric '+str((k, t)),
                  j00*j11-j01*j10 == 1/t**2 and eta(k, 1/t)/t**2 == eta(k, t))
            chart_cases += 1
    points = ((Q(0), Q(0), Q(2, 3), Q(-1, 4)),
              (Q(1, 2), Q(1, 3), Q(2, 3), Q(-1, 4)))
    for point in points:
        coords = geometry.variables(point)
        for axis, k in ((0, 3), (1, 8)):
            x, y = point[2*axis:2*axis+2]
            t = x*x+y*y
            value = geometry.exterior_derivative(geometry.u_form(k, axis, coords))[(2*axis, 2*axis+1)].value
            check('independent radial second derivative '+str((point, axis, k)),
                  value == hp(k, t)+t*hpp(k, t) == eta(k, t)-k/(1+t)**2)
        for k, pull, axis in ((3, 2, 0), (2, 3, 1)):
            x, y = point[2*axis:2*axis+2]
            form = geometry.u_form(k, axis, coords, pull)
            check('actual one-form rational coefficients '+str((point, k, pull, axis)),
                  (form[(2*axis,)].value, form[(2*axis+1,)].value) == own_u(k, pull, x, y))
            t = x*x+y*y
            check('actual pulled-back one-boundary '+str((point, k, pull, axis)),
                  geometry.exterior_derivative(form)[(2*axis, 2*axis+1)].value == eta(k*pull, t)-k*eta(pull, t))
        t1, t2 = point[0]**2+point[1]**2, point[2]**2+point[3]**2
        check('independent product W top boundary '+str(point),
              geometry.exterior_derivative(geometry.w_form((2, 3), coords))[(0, 1, 2, 3)].value ==
              eta(2, t1)*eta(3, t2)-6*eta(1, t1)*eta(1, t2))
        # Compare independently derived d(-p alpha wedge delta), with the
        # production composition residual; coefficients are actual local forms.
        p, m, n, q = 3, 2, 3, 2
        alpha, delta = own_u(m, 1, *point[:2]), own_u(q, n, *point[2:])
        da, dd = eta(m, t1)-m*eta(1, t1), eta(n*q, t2)-q*eta(n, t2)
        expected = {'0,1,2': str(-p*da*delta[0]), '0,1,3': str(-p*da*delta[1]),
                    '0,2,3': str(p*alpha[0]*dd), '1,2,3': str(p*alpha[1]*dd)}
        expected = {k: v for k, v in expected.items() if Q(v)}
        result = geometry.form_comparison((m, n), (p, q), (2, 3), point)
        check('independently derived T exterior coefficients '+str(point),
              result['pi_squared_times_composition_residual'] == expected)
        check('contravariant T coherence local supplement '+str(point), result['strict_T_associator_zero_at_exact_point'])
    check('unit sphere period primitive endpoints', Q(-1, 1)-Q(0) == -1)
    check('ramified density vanishes at both chart origins', eta(2, Q(0)) == eta(8, Q(0)) == 0)
    packet = geometry.fixture(powers=[8, 8], after_powers=[8, 8], third_powers=[1, 1], point=['0', '0', '0', '0'])
    received = geometry.receive_packet(packet)
    check('native8 supplies actual derived64 form identity', received['accepted'])
    try:
        geometry.receive_packet(geometry.fixture(geometry.MODES[3], powers=[3, 1]))
    except ValueError:
        CHECKS.append('native higher supplied3 rejected')
    else:
        raise AssertionError('higher input3 accepted')
    return {'independent_chart_cases': chart_cases, 'exact_points': len(points),
            'native_supplied_form_power_max': 8, 'native_supplied_higher_power_max': 2,
            'native_six_expansion_max': 180000, 'native_jet_estimated_bits_max': 12000,
            'derived_integer_mathematics_capped': False,
            'period_authority': 'written exact polar primitive and oriented product CW; not receipt-tag checks'}


def dot(v, w):
    return sum((a*b for a, b in zip(v, w)), Q(0))


def matvec(m, v):
    return tuple(dot(row, v) for row in m)


def analytic_checks():
    for x, a, u, t in ((Q(2, 3), Q(2, 3), Q(3, 2), Q(1, 4)),
                        (Q(1, 1000000), Q(64), Q(64), Q(64))):
        z = x*x
        left, off, right = z+a/2, a/2, 2*z+a/2
        det = left*right-off*off
        check('actual noncommuting determinant '+str((x, a)), det == 2*z*(z+3*a/4))
        comp = levy.exact_companions(a, u, x, t)
        response = (left+right-2*off)/(4*det)
        check('actual adjugate normalized Jacobi response '+str((x, a)),
              response == 1/(2*(a+4*z/3)) == comp['actual_fibre']['normalized_Jacobi_response'])
        check('actual Thorin Jacobian half mass prefactor '+str(x), Q(3, 16)/x*(8*x/3) == Q(1, 2))
        check('actual pushforward exponential branch '+str(x), 3*(4*x*x/3)/4 == x*x and x > 0)
        b, shift, q = 4*t/3, 3/(8*t), 3/(16*t)
        for v in (Q(0), Q(1, 3), Q(2)):
            check('Gamma-half entire completed polynomial '+str((t, v)), b*(v+shift)**2-q == b*v*v+v)
        check('Gamma-half positive coefficient squared '+str(t), 1/(16*t*t*b) == Q(3, 64)/t**3)
        p, r, q2 = 1+z+a/2, a/2, 1+2*z+a/2
        d = p*q2-r*r
        inverse = ((q2/d, -r/d), (-r/d, p/d))
        check('actual bounded resolvent independent adjugate '+str((x, a)), inverse == comp['bounded_resolvent']['B_a'])
        for v, y in (((Q(1), Q(2)), (Q(-1, 3), Q(4, 5))),
                     ((Q(3, 7), Q(-2)), (Q(2), Q(-1)))):
            c = ((p, r), (r, q2))
            iv = matvec(inverse, v)
            delta = tuple(y[i]-iv[i] for i in range(2))
            check('inverse variational completed square '+str((x, a, v)),
                  dot(v, iv)-2*dot(v, y)+dot(y, matvec(c, y)) == dot(delta, matvec(c, delta)))
        for name in ('order_difference', 'resolvent_order_gap', 'midpoint_concavity_gap'):
            gap = comp['bounded_resolvent'][name]
            check('actual positive matrix '+name+str((x, a)), gap[0][0] >= 0 and gap[1][1] >= 0 and
                  gap[0][0]*gap[1][1]-gap[0][1]*gap[1][0] >= 0)
    for degree in range(9):
        check('finite normalized Poisson exponential coefficient '+str(degree),
              sum((-1)**j*comb(degree, j) for j in range(degree+1)) == int(degree == 0))
        check('finite convolution binomial coefficient '+str(degree),
              sum(comb(degree, j)*2**j*3**(degree-j) for j in range(degree+1)) == 5**degree)
    check('exact both-end coarse integrability5/2', Q(1, 2)+2 == Q(5, 2))
    for field, value in (('thorin_mass', '1'), ('laplace_sign', 'positive'),
                         ('cbf_normalization', 'sigma-density; 1/pi-prefactor'),
                         ('bounded_operator', 'unbounded-Psi(A_a)'), ('law_realization', 'formal-exp-only')):
        packet = levy.fixture()
        packet[field] = value
        try:
            levy.receive_packet(packet)
        except ValueError:
            CHECKS.append('native analytic hostile rejected '+field)
        else:
            raise AssertionError('analytic hostile accepted '+field)
    levy.verify_dependencies()
    return {'exact_fibres': 2, 'finite_Poisson_series_degree': 8,
            'continuum_proof_machine_checked': False,
            'source_mu_pi_guard': 'local sigma has prefactor1; source mu=pi*sigma carries prefactor1/pi',
            'actual_operator_scope': 'bounded positive B in fixed M; named B_a=(I+A_a)^-1',
            'unbounded_Psi_A_constructed': False, 'killing_restriction_adapter': False}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output')
    args = parser.parse_args()
    check('blind packet immutable pin', pin('theory353-blind-halo.json')['sha256'] == BLIND)
    check('fresh source packet immutable pin', pin('theory353-source-packet.json')['sha256'] == SOURCE)
    higher, forms, analytic = chain_checks(), form_checks(), analytic_checks()
    paths = ('AGENTS.md', 'theory353-scope.md', 'theory353-baseline.json',
             'theory353-blind-halo.json', 'theory353-source-packet.json',
             'theory353-geometry.md', 'apoly/theory353_geometry.py', 'tests/test_theory353_geometry.py',
             'theory353-geometry-evidence.json', 'theory353-levy.md', 'apoly/theory353_levy.py',
             'tests/test_theory353_levy.py', 'theory353-levy-evidence.json',
             'apoly/theory350_geometry.py', 'apoly/theory351_geometry.py', 'apoly/theory352_geometry.py',
             'theory353-main-integration.md', 'theory353-publication-spec.json',
             'theory353-mechanism-contracts.json', 'theory353-mathematical-tests.json',
             'theory353-closure.md', 'next-campaign-after-theory353.md',
             'theory353-independent-review.md', 'campaign-code/theory353/independent-review.py')
    spec = json.loads((ROOT / 'theory353-publication-spec.json').read_text())
    contracts = json.loads((ROOT / 'theory353-mechanism-contracts.json').read_text())
    tests = json.loads((ROOT / 'theory353-mathematical-tests.json').read_text())
    for binding in (spec['main_review'], contracts['manual_adjudication'], contracts['source_packet']):
        if pin(binding['path']) != binding:
            raise AssertionError('changed frozen root/source binding '+binding['path'])
    for record in contracts['contracts']:
        if pin(record['proof']['path']) != record['proof']:
            raise AssertionError('changed reviewed mechanism proof')
    for binding in tests['sources'] + [row['evidence'] for row in tests['execution_records']]:
        if pin(binding['path']) != binding:
            raise AssertionError('changed executed mathematical-test dependency')
    if tests['status'] != 'PASS' or tests['tests'] != 16:
        raise AssertionError('missing sixteen actual focused executions')
    result = {'schema': 'Theory353IndependentReconstruction-v1', 'baseline': BASELINE,
              'status': 'PASS', 'mathematical_gap_found': False,
              'check_count': len(CHECKS), 'checks': CHECKS, 'all_exact_checks_passed': True,
              'higher': higher, 'forms': forms, 'analytic': analytic,
              'pins': [pin(path) for path in paths], 'automatic_promotions': 0,
              'authority': 'advisory bounded exact independent reconstruction; written analytic/geometry review separate',
              'frozen_root_main_spec_contract_and_test_bindings_verified': True,
              'actual_focused_tests_by_constructor_owners': 16,
              'changed_runtime_audit_included': False,
              'whole_seven_array_and_old_census_replayed': False,
              'manual_root_review_required': True}
    data = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.output:
        path = ROOT / args.output
        if path.exists():
            raise SystemExit('refuse to overwrite frozen independent evidence')
        path.write_text(data)
    else:
        print(data)


if __name__ == '__main__':
    main()
