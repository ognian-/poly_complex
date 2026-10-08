"""Exact hostile tests for the seven narrow component constructions.

These tests reconstruct rational chains and affine algebra independently.
They do not count a raw transcendental jet execution or prove smooth analysis.
"""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
import unittest

import sympy as s
import theory356_computation as c


def decode(rows):
    return {tuple(tuple(F(x) for x in vertex) for vertex in row['vertices']):
            row['coefficient'] for row in rows}


def sum_chains(*terms):
    result = Counter()
    for scale, chain in terms:
        for vertices, coefficient in chain.items():
            result[vertices] += scale*coefficient
    return {vertices: coefficient for vertices, coefficient in result.items() if coefficient}


def oriented(vertices):
    if len(set(vertices)) < len(vertices):
        return None, 0
    inversions = sum(vertices[i] > vertices[j] for i in range(len(vertices))
                     for j in range(i+1, len(vertices)))
    return tuple(sorted(vertices)), (-1)**inversions


def differential(chain):
    result = Counter()
    for vertices, coefficient in chain.items():
        for i in range(len(vertices)):
            key, sign = oriented(vertices[:i]+vertices[i+1:])
            if key is not None:
                result[key] += (-1)**i*sign*coefficient
    return {vertices: coefficient for vertices, coefficient in result.items() if coefficient}


def endpoint_pushforward(chain):
    result = Counter()
    for vertices, coefficient in chain.items():
        key, sign = oriented(tuple((5*x-1, y, (z+1)/5) for x, y, z in vertices))
        if key is not None:
            result[key] += sign*coefficient
    return {vertices: coefficient for vertices, coefficient in result.items() if coefficient}


def top_integral(chain, linear_x=False):
    value = F(0)
    for vertices, coefficient in chain.items():
        if len(vertices) != 4:
            raise ValueError('degree-three chain required')
        base = vertices[0]
        columns = [[s.Rational(v[i]-base[i]) for i in range(3)] for v in vertices[1:]]
        volume = F(s.Matrix(columns).det())/6
        average = sum(v[0] for v in vertices)/4 if linear_x else F(1)
        value += coefficient*volume*average
    return value


def independent_eml_dag():
    """Literal reviewed E-macros, without invoking native macro builders."""
    one = ('one',)
    def E(a, b): return ('E', a, b)
    def X(a): return E(a, one)
    def L(a): return E(one, X(E(one, a)))
    def S(a, b): return E(L(a), X(b))
    def G(a): return S(X(a), a)
    def N(a): return S(G(a), X(a))
    def A(a, b): return S(X(a), S(G(a), b))
    def P(a, b): return X(A(L(a), L(b)))
    def M(a, b):
        ex, ey, gx, gy = X(a), X(b), G(a), G(b)
        return S(A(P(ex, ey), P(gx, gy)), A(P(ex, gy), P(gx, ey)))
    def R(a): return X(N(L(a)))
    two = A(one, one)
    five = A(A(two, two), one)
    roots = [A(M(five, ('variable', 'X')), N(one)), ('variable', 'Y'),
             M(A(('variable', 't'), one), R(five))]
    nodes, addresses, visited = [], {}, {}
    def visit(term):
        if id(term) in visited:
            return visited[id(term)]
        key = ('E', visit(term[1]), visit(term[2])) if term[0] == 'E' else term
        if key not in addresses:
            addresses[key] = len(nodes)
            nodes.append(list(key))
        visited[id(term)] = addresses[key]
        return addresses[key]
    outputs = [visit(term) for term in roots]
    return dict(nodes=nodes, outputs=outputs,
                domain='all real X,Y,t; strict internal logarithm guards')


class SevenComponents(unittest.TestCase):
    def test_runtime_wrapper_preserves_input_and_guarded_construction(self):
        for mode in c.MODES:
            with self.subTest(mode=mode):
                packet = c.fixture(mode)
                original = deepcopy(packet)
                received = c.receive_packet(packet)
                self.assertIs(received['accepted'], True)
                self.assertEqual(received['automatic_promotions'], 0)
                result = received['analysis']['result']
                self.assertEqual(result['output_sort'], c.OUTPUT_SORT)
                self.assertEqual(result['mode'], mode)
                self.assertEqual(result['automatic_promotions'], 0)
                self.assertIs(result['full_fluid_turing_compiler'], False)
                self.assertIs(result['native_original_poly_realization'], False)
                self.assertIs(result['algebraic_hodge_correspondence'], False)
                frozen = deepcopy(received)
                packet['tail'][0] = '0'
                packet['context'] = 'changed-after-call'
                packet['automatic_promotions'] = 1
                self.assertEqual(received, frozen)
                self.assertEqual(received['analysis']['input'], original)
        packet = c.fixture(); packet['automatic_promotions'] = True
        with self.assertRaisesRegex(ValueError, 'automatic_promotions=0 exactly'):
            c.receive_packet(packet)

    def test_each_fixture_retains_its_authority_and_exact_branch(self):
        for mode in c.MODES:
            with self.subTest(mode=mode):
                out = c.construct(c.fixture(mode))
                self.assertEqual(out['mode'], mode)
                self.assertEqual(out['automatic_promotions'], 0)
                self.assertEqual(out['determinant'], '1')
                self.assertEqual(out['source'][0], ['3/10', '1/2', '1/2'])
                self.assertEqual(out['target'][0], ['1/2', '1/2', '3/10'])
                for field in ('native_original_poly_realization', 'full_fluid_turing_compiler',
                              'uniform_unbounded_tape_noise_margin', 'algebraic_hodge_correspondence'):
                    self.assertIs(out[field], False)

    def test_prefix_inverse_preserves_all_three_independent_tails(self):
        grid = (F(0), F(1, 5), F(1, 2), F(4, 5), F(1))
        for tail in product(grid, repeat=3):
            for digit in (1, 3):
                start = ((digit+tail[0])/5, tail[1], tail[2])
                target = (tail[0], tail[1], (tail[2]+digit)/5)
                self.assertEqual(c.source(digit, tail), start)
                self.assertEqual(c.affine(digit, start), target)
                self.assertEqual(c.inverse(digit, target), start)
                self.assertEqual(c.recover_digit(target), digit)
        for z in (F(-1), F(0), F(1, 2), F(1)):
            with self.subTest(z=z), self.assertRaisesRegex(ValueError, 'unique full history'):
                c.recover_digit((F(0), F(0), z))

    def test_eml_literal_dag_matches_safe_macros_and_scope(self):
        received = c.construct(c.fixture('eml-affine-jet'))['eml']
        independent = independent_eml_dag()
        self.assertEqual(received['dag'], independent)
        self.assertEqual(received['node_count'], 234)
        self.assertEqual(sum(node[0] == 'E' for node in independent['nodes']), 230)
        raw = json.dumps(independent, sort_keys=True, separators=(',', ':')).encode()
        self.assertEqual(received['dag_sha256'], sha256(raw).hexdigest())
        self.assertEqual(received['dag_sha256'], '2ecaa9f36174256f9fbdb8a99ec9be8e02f866e2630c20c54e8d2b784e8e763d')
        for i, node in enumerate(independent['nodes']):
            if node[0] == 'E':
                self.assertTrue(all(type(j) is int and 0 <= j < i for j in node[1:]))
        x, y, z = s.symbols('x y z', real=True)
        affine = s.Matrix([5*x-1, y, (z+1)/5])
        jacobian = affine.jacobian([x, y, z])
        self.assertEqual(jacobian, s.diag(5, 1, s.Rational(1, 5)))
        self.assertEqual(jacobian.det(), 1)
        self.assertTrue(all(s.hessian(term, [x, y, z]) == s.zeros(3) for term in affine))
        self.assertIs(received['raw_gate_by_gate_jet_execution_completed'], False)
        self.assertIs(received['flat_cutoff_port'], False)
        packet = c.fixture('eml-affine-jet')
        packet['tail'] = ['0', '1', '1/5']
        out = c.construct(packet)
        self.assertEqual(out['branch_target_coordinates'], ['0', '1', '6/25'])
        self.assertEqual(out['eml']['fixed_affine_probe_point'], ['3/10', '1/2', '1/2'])
        self.assertEqual(out['eml']['exact_values'], ['1/2', '1/2', '3/10'])

    def test_oriented_cube_boundary_and_all_faces_commute(self):
        out = c.construct(c.fixture('poly-oriented-box'))['poly']
        source, target, boundary = [decode(out[key]) for key in ('source_chain', 'target_chain', 'boundary')]
        self.assertEqual((len(source), len(boundary)), (6, 12))
        self.assertEqual(differential(source), boundary)
        self.assertEqual(differential(boundary), {})
        self.assertEqual(endpoint_pushforward(source), target)
        self.assertEqual(differential(target), endpoint_pushforward(boundary))
        self.assertEqual(top_integral(source), F(1, 5))
        self.assertEqual(top_integral(target), F(1, 5))
        faces = set(source)
        frontier = set(source)
        while frontier:
            frontier = {v[:i]+v[i+1:] for v in frontier if len(v) > 1 for i in range(len(v))}-faces
            faces |= frontier
        self.assertEqual(len(faces), 51)
        for face in faces:
            chain = {face: 1}
            self.assertEqual(differential(endpoint_pushforward(chain)),
                             endpoint_pushforward(differential(chain)))
        self.assertIs(out['original_C4_added'], False)
        self.assertIs(out['original_rank84_claim'], False)

    def test_dimension_does_not_erase_prefix_or_history_objects(self):
        out = c.construct(c.fixture('object-retained-transition'))
        first, second = deepcopy(out['objects'])
        first.pop('rule_occurrence'); second.pop('rule_occurrence')
        self.assertEqual(first['geometric_dimension'], second['geometric_dimension'])
        self.assertNotEqual(first, second)
        self.assertEqual([first['history_letter'], second['history_letter']], [1, 3])
        self.assertEqual(first['offsets'], ['-1', '0', '1/5'])
        self.assertEqual(second['offsets'], ['-3', '0', '3/5'])
        self.assertIs(out['dimension_only_identification_rejected'], True)

    def test_fold_collision_disappears_only_with_retained_history(self):
        out = c.construct(c.fixture('fold-full-tail-history'))
        targets = [tuple(map(F, point)) for point in out['target']]
        self.assertEqual(targets[0][:2], targets[1][:2])
        self.assertNotEqual(targets[0][2], targets[1][2])
        self.assertEqual(out['fold']['exact_history_gap'], '1/5')
        self.assertEqual(F(3, 5)-F(2, 5), F(1, 5))
        for n in range(1, 10):
            self.assertLess(F(1, 5**(n+1)), F(1, 5**n))
        self.assertIs(out['fold']['parallel_choice_resolved'], False)
        self.assertIs(out['fold']['initialized_orbit_only'], False)

    def test_weighted_trace_defect_and_heat_sign_guard(self):
        x, y, z = s.symbols('x y z', real=True)
        u = s.Matrix([s.log(5)*(x-s.Rational(1, 4)), 0,
                      -s.log(5)*(z-s.Rational(1, 4))])
        self.assertEqual(sum(s.diff(u[i], v) for i, v in enumerate((x, y, z))), 0)
        w = s.exp(s.sin(s.pi*x/3))
        defect = sum(s.diff(w*u[i], v) for i, v in enumerate((x, y, z)))/w
        self.assertEqual(s.simplify(defect.subs({x: 0, y: 0, z: 0})), -s.pi*s.log(5)/12)
        received = c.construct(c.fixture('rdic-normalized-core'))['rdic']
        self.assertIn('nu>=0', received['viscosity_guard'])
        self.assertIn('dx/216', received['trace'])
        self.assertIs(received['original_diffuse_gamma_domain_bridge'], False)
        self.assertIs(received['entropy_or_RDIC_theorem'], False)
        # For f=cos(pi*x/3), tau(f^2)=1/2; negative viscosity reverses dissipation.
        self.assertEqual(-(-1)*s.pi**2/18, s.pi**2/18)

    def test_compiler_path_box_guard_and_straight_path_hostile(self):
        received = c.construct(c.fixture('compiler-volume-transport'))
        compiler = received['compiler']
        self.assertEqual(len(received['source']), 1)
        self.assertEqual(len(received['target']), 1)
        self.assertIn('beta>=0', compiler['smooth_time'])
        for scale in (F(1), F(3, 2), F(2), F(4), F(5)):
            self.assertEqual(scale/F(scale), 1)
            for x, y, z in product((F(1, 5), F(2, 5)), (F(0), F(1)), (F(0), F(1))):
                path = (F(1, 4)+scale*(x-F(1, 4)), y,
                        F(1, 4)+(z-F(1, 4))/scale)
                self.assertTrue(all(0 <= coordinate <= 1 for coordinate in path))
                if scale == 5:
                    self.assertEqual(path, (5*x-1, y, (z+1)/5))
        # Signed bump beta=3b1-2b2 permits theta=3 and leaves the cutoff plateau.
        self.assertEqual(F(1, 4)+125*(F(2, 5)-F(1, 4)), 19)
        self.assertEqual(F(1+5, 2)*F(1+F(1, 5), 2), F(9, 5))
        self.assertEqual(compiler['straight_interpolation_midpoint_determinant'], '9/5')
        self.assertIs(compiler['literal_force_or_universal_machine_constructed'], False)
        self.assertIs(compiler['algebraic_correspondence'], False)

    def test_prism_sides_coefficients_and_closed_form_hostile(self):
        received = c.construct(c.fixture('work2-prism-chain'))['work2']
        source, prism, sides = [decode(received[key]) for key in ('C', 'prism_C', 'prism_boundary_C')]
        endpoint = sum_chains((1, endpoint_pushforward(source)), (-1, source))
        self.assertEqual(sum_chains((1, differential(prism)), (1, sides), (-1, endpoint)), {})
        omitted = sum_chains((1, differential(prism)), (-1, endpoint))
        self.assertEqual(omitted, decode(received['side_omission_residual']))
        self.assertEqual(len(omitted), 36)
        self.assertEqual((len(source), len(prism), len(sides)), (6, 24, 36))
        self.assertEqual([sum(abs(n) for n in chain.values()) for chain in (source, prism, sides)], [6, 24, 36])
        self.assertTrue(all(len(vertices) == 5 for vertices in prism))
        self.assertEqual(top_integral(source, True), F(3, 50))
        self.assertEqual(top_integral(endpoint_pushforward(source), True), F(1, 10))
        self.assertEqual(top_integral(sides, True), F(1, 25))
        self.assertEqual(top_integral(endpoint_pushforward(source), True)-top_integral(source, True), F(1, 25))
        self.assertIs(received['closed_cycle_required_for_general_closed_form_period'], True)
        self.assertIs(received['original_C4_added'], False)
        self.assertIs(received['affine_prism_is_source_incompressible_path'], False)
        self.assertIs(received['general_higher_filler'], False)

    def test_schema_coefficients_context_precision_and_promotions_fail_closed(self):
        changed = {'schema': 'other', 'coefficient': 'F2', 'context': 'compiled-universal-machine',
                   'precision': 'float64', 'automatic_promotions': True, 'mode': 'hodge-theorem'}
        for key, value in changed.items():
            packet = c.fixture(); packet[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                c.construct(packet)
        for bad in (None, [], {**c.fixture(), 'budget': 100}, {k: v for k, v in c.fixture().items() if k != 'context'}):
            with self.subTest(packet=bad), self.assertRaisesRegex(ValueError, 'literal component input fields'):
                c.construct(bad)

    def test_tail_arity_domain_canonical_rationals_and_bit_budget(self):
        for bad in (('0', '0', '0'), [], ['0', '0'], ['0', '0', '0', '0']):
            packet = c.fixture(); packet['tail'] = bad
            with self.subTest(tail=bad), self.assertRaisesRegex(ValueError, 'three independent full-box tails'):
                c.construct(packet)
        for value in (0, True, '01', '2/4', '1.0', ' 1/2', '1/0', 'bad', str(2**32), '1/'+str(2**32), '0'*65):
            packet = c.fixture(); packet['tail'][0] = value
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'canonical exact rational'):
                c.construct(packet)
        for value in ('-1', '6/5'):
            packet = c.fixture(); packet['tail'][0] = value
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, r'tail lies in\[0,1\]'):
                c.construct(packet)


if __name__ == '__main__':
    unittest.main()
