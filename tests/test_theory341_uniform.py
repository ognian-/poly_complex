import itertools
import unittest
from copy import deepcopy
import theory341_uniform as m


def times(a, b, ell):
    out = [0]*len(a)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j < len(out):
                out[i+j] = (out[i+j]+x*y) % ell
    return out


def residual(p, vec):
    B, ell = p['B'], p['ell']
    values = dict(zip(p['nodes'], [list(vec[i*B:(i+1)*B]) for i in range(len(p['nodes']))]))
    out = []
    for e in p['edges']:
        a = times(e['beta'], values[e['source']], ell)
        b = times(e['alpha'], values[e['target']], ell)
        out.extend((h+x-y) % ell for h, x, y in zip(e['h'], a, b))
    return out


class DiagramTests(unittest.TestCase):
    def result(self, p):
        return m.receive_packet(p)['analysis']['result']

    def test_modes_and_individual_global_separator(self):
        good = self.result(m.fixture())
        bad = self.result(m.fixture('cycle-obstruction'))
        self.assertEqual((good['rank'], good['cokernel_dimension'], good['solution_count']), (4, 2, 9))
        self.assertTrue(good['simultaneous_gauge_exists'])
        self.assertTrue(bad['all_individual_edges_soluble'])
        self.assertFalse(bad['simultaneous_gauge_exists'])
        self.assertTrue(m.receive_packet(m.fixture('nonunit-obstruction'))['accepted'])

    def test_direct_polynomial_operator(self):
        p = m.fixture()
        r = self.result(p)
        for v in itertools.product(range(3), repeat=6):
            self.assertEqual(residual(p, v), [(a+b) % 3 for a, b in zip(r['defect'], m.mv(r['operator'], v, 3))])
        self.assertFalse(any(residual(p, r['chosen_vector'])))

    def test_exhaustive_triangle_coefficients(self):
        polys = list(map(list, itertools.product(range(2), repeat=2)))
        for hh in itertools.product(polys, repeat=3):
            p = m.fixture()
            p['ell'] = 2
            for e, h in zip(p['edges'], hh):
                e['h'] = h
            r = self.result(p)
            allv = itertools.product(range(2), repeat=6)
            solutions = [v for v in allv if not any(residual(p, v))]
            self.assertEqual(r['solution_count'], len(solutions))
            self.assertEqual(r['simultaneous_gauge_exists'], bool(solutions))
            if solutions:
                self.assertIn(tuple(r['chosen_vector']), solutions)

    def test_left_null_certificate(self):
        r = self.result(m.fixture('cycle-obstruction'))
        w = r['obstruction_witness']
        lam = w['lambda_coefficients']
        self.assertEqual(sum(x*y for x, y in zip(lam, r['defect'])) % 3, w['pairing_with_h'])
        self.assertNotEqual(w['pairing_with_h'], 0)
        for col in range(6):
            self.assertEqual(sum(lam[i]*r['operator'][i][col] for i in range(6)) % 3, 0)

    def test_explicit_kernel_torsor(self):
        p = m.fixture()
        r = self.result(p)
        seen = set()
        for cs in itertools.product(range(3), repeat=len(r['kernel_basis'])):
            v = tuple((r['chosen_vector'][j]+sum(c*u[j] for c, u in zip(cs, r['kernel_basis']))) % 3 for j in range(6))
            self.assertFalse(any(residual(p, v)))
            seen.add(v)
        self.assertEqual(len(seen), r['solution_count'])

    def test_nonunit_and_selector_obstruction(self):
        p = m.fixture('nonunit-obstruction')
        r = self.result(p)
        self.assertFalse(r['coefficient_actions_are_units'])
        self.assertFalse(r['simultaneous_gauge_exists'])
        p['edges'][0]['h'] = [0, 1]
        r = self.result(p)
        self.assertTrue(r['simultaneous_gauge_exists'])
        self.assertEqual(r['solution_count'], 27)
        # Every vector annihilated by x maps to zero; a module-linear
        # preimage of the annihilated image generator x is impossible.
        for v in itertools.product(range(3), repeat=4):
            if all(times([0, 1], list(v[i:i+2]), 3) == [0, 0] for i in (0, 2)):
                self.assertEqual(m.mv(r['operator'], v, 3), [0, 0])
        self.assertFalse(r['module_linear_selector_claim'])

    def test_parallel_occurrences_and_loop(self):
        p = m.fixture()
        p['nodes'] = ['v0', 'v1']
        p['edges'] = [deepcopy(p['edges'][0]), deepcopy(p['edges'][0])]
        p['edges'][1]['id'] = 'parallel'
        self.assertTrue(self.result(p)['simultaneous_gauge_exists'])
        p['edges'][1]['h'] = [0, 1]
        self.assertFalse(self.result(p)['simultaneous_gauge_exists'])
        p['edges'] = [dict(id='loop', source='v0', target='v0', alpha=[1, 0], beta=[1, 0], h=[1, 0])]
        r = self.result(p)
        self.assertEqual(r['rank'], 0)
        self.assertFalse(r['simultaneous_gauge_exists'])

    def test_empty_and_disconnected_graphs(self):
        p = m.fixture()
        p['edges'] = []
        r = self.result(p)
        self.assertEqual((r['rank'], r['cokernel_dimension'], r['solution_count']), (0, 0, 3**6))
        self.assertEqual(len(r['kernel_basis']), 6)
        self.assertTrue(r['x_commutation_verified'])

    def test_graph_rank_independent_forest(self):
        for mask in range(8):
            p = m.fixture()
            p['edges'] = [e for i, e in enumerate(p['edges']) if mask & (1 << i)]
            seen = [{n} for n in p['nodes']]
            for e in p['edges']:
                aa = next(s for s in seen if e['source'] in s)
                bb = next(s for s in seen if e['target'] in s)
                if aa is not bb:
                    seen.remove(aa); seen.remove(bb); seen.append(aa | bb)
            r = self.result(p)
            self.assertEqual(r['rank'], 2*(3-len(seen)))
            self.assertEqual(r['cokernel_dimension'], 2*(len(p['edges'])-3+len(seen)))

    def test_full_hidden_tail_not_finite_descent(self):
        for B in range(1, 5):
            r = m.hidden_tail_control(B, 3)
            self.assertEqual(r['truncated_cycle'], [0]*B)
            self.assertEqual(B+r['probe_laurent_exponent'], r['output_laurent_exponent'])
            self.assertEqual(r['output_laurent_exponent'], -1)
            self.assertFalse(r['actual_Baer_retraction_or_section_executed'])

    def test_nonidentity_and_module_commutation(self):
        p = m.fixture('nonunit-obstruction')
        p['edges'][0].update(alpha=[2, 0], beta=[2, 0], h=[1, 1])
        r = self.result(p)
        self.assertTrue(r['coefficient_actions_are_units'])
        self.assertFalse(r['identity_actions'])
        self.assertTrue(r['x_commutation_verified'])

    def test_prime_bound_and_caller_owned(self):
        p = m.fixture('cycle-obstruction')
        for ell in (2, 3, 5, 7, 11, 31):
            q = deepcopy(p)
            q['ell'] = ell
            for e in q['edges']:
                e['h'] = [v % ell for v in e['h']]
            before = deepcopy(q)
            m.receive_packet(q)
            self.assertEqual(q, before)
        r = m.receive_packet(p)
        r['analysis']['input']['nodes'].append('mutated')
        self.assertEqual(len(p['nodes']), 3)

    def test_equal_ranks_different_module_cokernels(self):
        p = m.fixture()
        p['nodes'] = ['v0', 'v1']
        p['edges'] = [dict(id='l0', source='v0', target='v0', alpha=[1, 0], beta=[1, 0], h=[0, 0]),
                      dict(id='l1', source='v1', target='v1', alpha=[1, 0], beta=[2, 0], h=[0, 0])]
        a = self.result(p)
        p['edges'][0]['beta'] = [1, 1]
        p['edges'][1]['beta'] = [1, 1]
        b = self.result(p)
        self.assertEqual((a['rank'], a['kernel_dimension'], a['cokernel_dimension']), (2, 2, 2))
        self.assertEqual((b['rank'], b['kernel_dimension'], b['cokernel_dimension']), (2, 2, 2))
        image_a = {tuple(m.mv(a['operator'], v, 3)) for v in itertools.product(range(3), repeat=4)}
        image_b = {tuple(m.mv(b['operator'], v, 3)) for v in itertools.product(range(3), repeat=4)}
        X = m.nilpotent_blocks(2, 2)
        self.assertNotIn(tuple(m.mv(X, [1, 0, 0, 0], 3)), image_a)
        for v in itertools.product(range(3), repeat=4):
            self.assertIn(tuple(m.mv(X, v, 3)), image_b)

    def test_literal_hard_guards(self):
        for key, val in [('B', True), ('ell', 4), ('ell', 37), ('category', 'solid'),
                         ('choice_rule', 'canonical-module-linear'), ('mode', 'unknown'),
                         ('nodes', ['v0', 'v0']), ('edges', {})]:
            p = m.fixture(); p[key] = val
            with self.assertRaises(ValueError): m.receive_packet(p)
        for change in ('unknown-field', 'unknown-endpoint', 'bool-coefficient', 'duplicate-edge'):
            p = m.fixture()
            if change == 'unknown-field': p['promote_to_global_theorem'] = True
            if change == 'unknown-endpoint': p['edges'][0]['source'] = 'missing'
            if change == 'bool-coefficient': p['edges'][0]['h'][0] = True
            if change == 'duplicate-edge': p['edges'][1]['id'] = p['edges'][0]['id']
            with self.assertRaises(ValueError): m.receive_packet(p)


if __name__ == '__main__':
    unittest.main()
