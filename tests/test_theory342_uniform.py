import itertools
import json
import unittest
from copy import deepcopy
import theory342_uniform as native


def times(a, b, ell):
    return [sum(a[j]*b[n-j] for j in range(n+1)) % ell for n in range(len(a))]


def vector_product(a, v, ell):
    return [sum(c*d for c, d in zip(row, v)) % ell for row in a]


def rank(a, ell, columns):
    # Separate column elimination, not the production RREF or Smith backend.
    vectors = [[row[j] % ell for row in a] for j in range(columns)]
    basis = {}
    for vector in vectors:
        for pivot, old in sorted(basis.items()):
            factor = vector[pivot]
            vector = [(a-factor*b) % ell for a, b in zip(vector, old)]
        pivot = next((i for i, value in enumerate(vector) if value), None)
        if pivot is not None:
            factor = pow(vector[pivot], -1, ell)
            basis[pivot] = [(factor*c) % ell for c in vector]
    return len(basis)


def polynomial_matrix(a, B, ell, ncols):
    result = []
    for row in a:
        for i in range(B):
            result.append([polynomial[i-j] % ell if i >= j else 0
                           for polynomial in row for j in range(B)])
    return result


def residual(packet, vector):
    B, ell = packet['B'], packet['ell']
    values = {node: vector[i*B:(i+1)*B] for i, node in enumerate(packet['nodes'])}
    result = []
    for edge in packet['edges']:
        left, right = times(edge['beta'], values[edge['source']], ell), times(edge['alpha'], values[edge['target']], ell)
        result.extend((a-b+h) % ell for a, b, h in zip(left, right, edge['h']))
    return result


def shifted_columns(rows, B, exponent):
    return [[int(i//B == j//B and i % B == j % B+exponent)
             for j in range(rows)] for i in range(rows)]


class IntrinsicModuleTests(unittest.TestCase):
    def result(self, packet):
        return native.receive_packet(packet)['analysis']['result']

    def test_modes_and_equal_rank_native_separator(self):
        for mode in native.MODES:
            self.assertTrue(native.receive_packet(native.fixture(mode))['accepted'])
        result = self.result(native.fixture('same-rank-hostile'))
        pair = result['same_rank_separator']
        self.assertEqual(pair['common_field_fingerprint'], [2, 2, 2])
        self.assertEqual(pair['cokernel_lengths'], [[2], [1, 1]])
        self.assertEqual(pair['cokernel_x_power_ranks'], [[2, 1, 0], [2, 0, 0]])
        self.assertEqual(pair['image_section_exists'], [True, False])
        self.assertTrue(result['coefficient_actions_are_units'])
        self.assertTrue(pair['comparison']['coefficient_actions_are_units'])

    def test_exhaustive_R2_two_by_two_smith(self):
        polynomials = list(map(list, itertools.product(range(2), repeat=2)))
        for entries in itertools.product(polynomials, repeat=4):
            a = [list(entries[:2]), list(entries[2:])]
            normal = native.smith(a, 2, 2, 2)
            field = polynomial_matrix(a, 2, 2, 2)
            self.assertEqual(rank(field, 2, 4), sum(2-v for v in normal['nonzero_valuations']))
            # Independent polynomial evaluation verifies exact UDV on every vector.
            for vector in itertools.product(polynomials, repeat=2):
                apply = lambda matrix, values: [
                    [sum(times(c, v, 2)[i] for c, v in zip(row, values)) % 2 for i in range(2)]
                    for row in matrix]
                self.assertEqual(apply(normal['U'], apply(a, apply(normal['V'], vector))),
                                 apply(normal['diagonal'], vector))

    def test_cokernel_power_ranks_independent_ambient_quotient(self):
        packet = native.fixture()
        for B in range(1, 5):
            packet['B'] = B
            for edge in packet['edges']:
                for key in ('alpha', 'beta', 'h'):
                    edge[key] = (edge[key]+[0]*B)[:B]
            result = self.result(packet)
            a, rows = result['operator'], len(result['operator'])
            ranks = []
            for exponent in range(B+1):
                X = shifted_columns(rows, B, exponent)
                union = [left+right for left, right in zip(X, a)]
                ranks.append(rank(union, 3, rows+len(packet['nodes'])*B)-rank(a, 3, len(packet['nodes'])*B))
            self.assertEqual(result['intrinsic_modules']['cokernel']['x_power_ranks'], ranks)

    def test_exhaustive_two_parallel_diagrams(self):
        polynomials = list(map(list, itertools.product(range(2), repeat=2)))
        packet = native.fixture('module-section')
        packet['ell'] = 2
        packet['edges'] = [dict(id='a', source='v0', target='v1', beta=[1, 0], alpha=[1, 0], h=[0, 0]),
                           dict(id='b', source='v0', target='v1', beta=[1, 0], alpha=[1, 0], h=[0, 0])]
        for alpha, beta, h0, h1 in itertools.product(polynomials, repeat=4):
            packet['edges'][0].update(alpha=alpha, beta=beta, h=h0)
            packet['edges'][1]['h'] = h1
            result = self.result(packet)
            vectors = list(itertools.product(range(2), repeat=4))
            solutions = [v for v in vectors if not any(residual(packet, v))]
            self.assertEqual(result['solution_count'], len(solutions))
            self.assertEqual(result['simultaneous_gauge_exists'], bool(solutions))
            kernel = [v for v in vectors if not any(vector_product(result['operator'], v, 2))]
            X = shifted_columns(4, 2, 1)
            shifted = [vector_product(X, v, 2) for v in kernel]
            shifted_matrix = [[v[i] for v in shifted] for i in range(4)]
            self.assertEqual(result['intrinsic_modules']['kernel']['x_power_ranks'][1], rank(shifted_matrix, 2, len(shifted)))

    def test_actual_module_section_and_relative_kernel_projection(self):
        packet = native.fixture()
        result = self.result(packet)
        section = result['module_image_section']
        self.assertTrue(section['exists'])
        self.assertFalse(any(residual(packet, [c for polynomial in result['chosen_module_gauge'] for c in polynomial])))
        self.assertEqual(result['relative_gauge_torsor']['cyclic_lengths'], [2])
        self.assertEqual(section['all_sections_on_image_count'], 3**4)
        for vector in itertools.product(range(3), repeat=6):
            polys = [list(vector[i:i+2]) for i in range(0, 6, 2)]
            projected = [native._ring_sum((times(c, v, 3) for c, v in zip(row, polys)), 3, 2)
                         for row in section['kernel_projection']]
            self.assertFalse(any(vector_product(result['operator'], [c for poly in projected for c in poly], 3)))

    def test_pointwise_success_nonsection_exact_annihilator(self):
        packet = native.fixture('module-section')
        result = self.result(packet)
        self.assertTrue(result['simultaneous_gauge_exists'])
        self.assertFalse(result['module_image_section']['exists'])
        self.assertFalse(result['intrinsic_modules']['RREF_selector_module_linear_on_image'])
        self.assertTrue(any(any(row) for row in result['intrinsic_modules']['RREF_x_commutator_on_image']))
        witness = result['module_image_section']['obstruction']
        self.assertEqual(witness['annihilator'], [0, 1])
        generator = [c for poly in witness['target_generator'] for c in poly]
        for vector in itertools.product(range(3), repeat=4):
            if vector_product(result['operator'], vector, 3) == generator:
                coordinate = native._ring_sum((times(c, list(vector[i*2:i*2+2]), 3)
                    for i, c in enumerate(witness['normalized_source_coordinate'])), 3, 2)
                self.assertEqual(times(witness['annihilator'], coordinate, 3), [0, 1])

    def test_B3_nonunit_all_lifts_force_only_leading_annihilator_coefficient(self):
        packet = native.fixture('module-section')
        packet['B'] = 3
        packet['edges'] = [dict(id='loop', source='v0', target='v0',
            alpha=[1, 0, 0], beta=[1, 0, 1], h=[0, 0, 0])]
        result = self.result(packet)
        witness = result['module_image_section']['obstruction']
        self.assertFalse(result['module_image_section']['exists'])
        self.assertEqual(witness['forced_annihilator_leading_exponent'], 1)
        self.assertEqual(witness['forced_annihilator_leading_coefficient'], 1)
        products = set()
        for z in itertools.product(range(3), repeat=3):
            if times([0, 0, 1], z, 3) == [0, 0, 1]:
                product = times([0, 1, 0], z, 3)
                self.assertEqual(product[1], 1)
                self.assertNotEqual(product, [0, 0, 0])
                products.add(tuple(product))
        self.assertEqual(products, {(0, 1, 0), (0, 1, 1), (0, 1, 2)})

    def test_empty_graph_identity_loops_and_disconnected_free_parts(self):
        packet = native.fixture()
        packet['edges'] = []
        result = self.result(packet)
        self.assertEqual(result['intrinsic_modules']['kernel']['cyclic_lengths'], [2, 2, 2])
        self.assertEqual(result['intrinsic_modules']['cokernel']['cyclic_lengths'], [])
        self.assertTrue(result['module_image_section']['exists'])
        packet['edges'] = [dict(id='loop', source='v0', target='v0', alpha=[1, 0], beta=[1, 0], h=[1, 0])]
        result = self.result(packet)
        self.assertFalse(result['simultaneous_gauge_exists'])
        self.assertTrue(result['module_image_section']['exists'])
        self.assertEqual(result['intrinsic_modules']['cokernel']['cyclic_lengths'], [2])

    def test_unit_factors_and_B3_companion(self):
        normal = native.smith([[[0, 2, 1], [0, 0, 1]], [[0, 0, 1], [0, 0, 0]]], 3, 3, 2)
        self.assertEqual(normal['nonzero_valuations'], [1])
        result = native.certificate()['B3_equal_rank']['analysis']['result']['same_rank_separator']
        self.assertEqual(result['common_field_fingerprint'], [3, 3, 3])
        self.assertEqual(result['cokernel_lengths'], [[3], [1, 2]])

    def test_B1_and_prime_controls(self):
        for ell in (2, 3, 5, 7, 11, 31):
            packet = native.fixture()
            packet['ell'], packet['B'] = ell, 1
            for edge in packet['edges']:
                for key in ('alpha', 'beta', 'h'):
                    edge[key] = [edge[key][0] % ell]
            result = self.result(packet)
            self.assertTrue(result['module_image_section']['exists'])
            for name in ('kernel', 'image', 'cokernel'):
                self.assertTrue(all(length == 1 for length in result['intrinsic_modules'][name]['cyclic_lengths']))

    def test_tail_guard_and_noncanonical_authority(self):
        result = self.result(native.fixture())
        self.assertFalse(result['infinite_descent_inferred'])
        self.assertFalse(result['full_ordinary_hidden_tail_control']['actual_Baer_retraction_or_section_executed'])
        self.assertTrue(result['module_image_section']['noncanonical_choice'])
        self.assertFalse(result['module_image_section']['naturality_across_changed_diagrams_claim'])
        self.assertFalse(result['continuous_solid_canonical_or_infinite_section_claim'])

    def test_module_split_can_repair_nonmodule_RREF_selector(self):
        result = native.certificate()['module_split_with_nonmodule_RREF']['analysis']['result']
        self.assertEqual(result['polynomial_operator'], [[[0, 1], [1, 0]], [[0, 0], [0, 1]]])
        self.assertTrue(result['module_image_section']['exists'])
        self.assertFalse(result['intrinsic_modules']['RREF_selector_module_linear_on_image'])
        self.assertEqual(result['intrinsic_modules']['image']['cyclic_lengths'], [2])
        packet = native.fixture()
        packet['edges'][-1]['h'] = [2, 0]
        defect = self.result(packet)['intrinsic_defect_class']
        self.assertFalse(defect['zero'])
        self.assertEqual(defect['annihilator_x_power'], 1)

    def test_strict_guards_and_no_aliases(self):
        for key, value in [('B', True), ('ell', 4), ('ell', 37), ('coefficient', 'ZZ'),
                           ('mode', 'unknown'), ('nodes', ['same', 'same']), ('comparison', {})]:
            packet = native.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                native.receive_packet(packet)
        for change in ('unknown', 'coefficient-bool', 'duplicate-edge', 'wrong-comparison'):
            packet = native.fixture('same-rank-hostile')
            if change == 'unknown': packet['promote'] = True
            if change == 'coefficient-bool': packet['edges'][0]['beta'][0] = True
            if change == 'duplicate-edge': packet['edges'][1]['id'] = packet['edges'][0]['id']
            if change == 'wrong-comparison': packet['comparison']['edges'] = deepcopy(packet['edges'])
            with self.assertRaises(ValueError):
                native.receive_packet(packet)
        packet = native.fixture()
        saved = deepcopy(packet)
        receipt = native.receive_packet(packet)
        receipt['analysis']['result']['smith']['V'][0][0][0] = 99
        receipt['analysis']['input']['nodes'].append('mutated')
        self.assertEqual(packet, saved)
        self.assertEqual(json.loads(json.dumps(native.receive_packet(packet))), native.receive_packet(packet))


if __name__ == '__main__':
    unittest.main()
