"""Production-closure services, literal guards, cache isolation and typed paths."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
import theory316_services as s
from theory316_probe import fixtures, composed_fixture, hostiles, _identity


class Theory316ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # This is the real frozen closure, never a mocked successful verify().
        s.verify()
        cls.rows = fixtures()
        cls.by_name = {row[1]: row for row in cls.rows}

    def value(self, name):
        return deepcopy(self.by_name[name][4])

    def test_frozen_closure_rechecked_without_trust_cache(self):
        s.verify()
        with patch.object(s, 'DEPENDENCY_SHA', 'PENDING'):
            with self.assertRaises(ValueError): s.rdic_spectrum(self.value('diffuse-law-spectrum'))
        with patch.object(s, 'file_sha', return_value='0'*64):
            with self.assertRaises(ValueError): s.rdic_spectrum(self.value('diffuse-law-spectrum'))
        s.verify()

    def test_ten_raw_native_services_and_derived_consumer(self):
        from theory316_interfaces import SPECS
        functions = {name: fn for name, _, _, fn in SPECS}
        for row in self.rows:
            with self.subTest(service=row[1]):
                result = functions[row[1]](deepcopy(row[4]))
                self.assertIsInstance(result, dict)
                self.assertEqual(result.get('automatic_promotions', 0), 0)
        spectral = s.rdic_spectrum(self.value('diffuse-law-spectrum'))
        self.assertEqual(s.rdic_mellin(spectral)['schema'], 'NativeDiffuseLawMellin-v1')

    def test_per_service_domain_and_extra_record_hostiles(self):
        from theory316_interfaces import SPECS
        functions = {name: fn for name, _, _, fn in SPECS}
        for row, kind, value in hostiles(self.rows):
            with self.subTest(service=row[1], hostile=kind):
                with self.assertRaises(ValueError): functions[row[1]](value)

    def test_global_operational_literals_before_native_parsing(self):
        for value in (1.0, (1, 2), {'bad': object()}, {'big': 'x'*4097},
                      {'big': 2**513}, {'array': [0]*5001}, {1: 'nonstring-key'}):
            with self.subTest(kind=type(value).__name__):
                with self.assertRaises(ValueError): s.literal(value)
        deep = 0
        for _ in range(26): deep = [deep]
        with self.assertRaises(ValueError): s.literal(deep)
        with patch('theory316_rdic.spectrum', side_effect=AssertionError('native parser reached')):
            with self.assertRaises(ValueError): s.rdic_spectrum({'tuple': (1, 2)})

    def test_transfer_nonzero_differential_and_same_object_domain(self):
        packet = self.value('differential-filtered-transfer')
        result = s.transfer(packet)
        self.assertEqual(result['operation'][9], '1/6')
        self.assertFalse(result['geometric_DB_identification'])
        packet['word'][0] = 0
        self.assertEqual(result['input']['word'][0], 9)
        for key, value in (('coefficient_object', 'noncommutative S,T'),
                           ('endpoint_object', 'dimension-matched subspace'),
                           ('phi', ['0', '1e10000']), ('word', [9]*6)):
            bad = self.value('differential-filtered-transfer'); bad[key] = value
            with self.assertRaises(ValueError): s.transfer(bad)

    def test_relative_hom_preserves_singular_second_not_singular_first(self):
        from theory316_hom import encode
        from theory315_hom import dilation_formula
        packet = self.value('relative-higher-Hom')
        packet['second'] = encode(dilation_formula(2, 0, packet['through']))
        result = s.hom(packet)
        self.assertFalse(result['invertible_relative'])
        packet['first'] = deepcopy(packet['second'])
        with self.assertRaises(ValueError): s.hom(packet)
        bad = self.value('relative-higher-Hom'); del bad['first']['2']
        with self.assertRaises(ValueError): s.hom(bad)

    def test_integral_transport_and_schur_keep_arithmetic(self):
        packet = self.value('unimodular-lattice-transport')
        first = s.metric_transport(packet)
        expected = deepcopy(first['all_transformed_minimizers'])
        first['all_transformed_minimizers'][0][0] += 100
        self.assertEqual(s.metric_transport(packet)['all_transformed_minimizers'], expected)
        result = s.metric_schur(self.value('integral-Schur-minimum'))
        self.assertEqual(result['arithmetic_correction'], '16/3')
        self.assertEqual(result['correction_class'], 1)

    def test_negative_fold_analysis_is_not_a_positive_fold(self):
        packet = self.value('multiplicative-octonion-fold')
        packet['blocks'] = [_identity('3/5'), _identity('4/5')]
        result = s.rdic_fold(packet)
        self.assertTrue(result['coisometric'])
        self.assertFalse(result['multiplicative'])
        self.assertFalse(result['positive_multiplicative_fold'])
        bound = s.rdic_repair(self.value('local-octonion-repair'))
        self.assertFalse(bound['nearest_automorphism_constructed'])

    def test_actual_spectrum_consumer_rejects_forged_or_aliased_data(self):
        packet = self.value('diffuse-law-spectrum')
        good = s.rdic_spectrum(packet)
        for key, value in (('kernel_trace', '0'), ('automatic_promotions', False),
                           ('positive_branches', ((8, 1),))):
            bad = deepcopy(good); bad[key] = value
            with self.assertRaises(ValueError): s.rdic_mellin(bad)
        good['positive_branches'][0][1] = 999
        fresh = s.rdic_spectrum(packet)
        self.assertEqual(fresh['positive_branches'][0], [8, 1])
        answer = s.rdic_mellin(fresh)
        fresh['positive_branches'][0][1] = 999
        self.assertEqual(answer['spectrum']['positive_branches'][0], [8, 1])
        self.assertEqual(answer['convergence_strip'], '0 < Re(z) < 1/2')

    def test_quotient_nonclosed_analysis_does_not_deny_Kahler_image(self):
        packet = self.value('invariant-polynomial-primitive')
        positive = s.quotient(packet)
        self.assertIn('mu_m', positive['authority'])
        packet['form'] = [[], [[2, 1, '2']]]
        result = s.quotient(packet)
        self.assertFalse(result['closed'])
        self.assertIsNone(result['primitive'])
        self.assertIn('not decided', result['quotient_Kahler_realization'])

    def test_hodge_fixture_and_service_detach_cached_field_data(self):
        from theory316_hodge import example_packet
        packet = example_packet('shared-degree1')
        saved = deepcopy(packet)
        packet['combination'][0] = '99'
        self.assertEqual(example_packet('shared-degree1'), saved)
        result = s.hodge(saved)
        result['automatic_promotions'] = 99
        self.assertEqual(s.hodge(saved)['automatic_promotions'], 0)

    def test_exact_inheritance_and_no_raw_derived_spectrum(self):
        import theory315_interfaces as old
        import theory316_interfaces as new
        from theory261_search import ObjectRegistry
        from theory258_constructors import GuardError
        inherited = old.engine([])
        disabled = new.engine([], include_new=False)
        current = new.engine([])
        self.assertEqual(set(disabled._rules), set(inherited._rules))
        self.assertEqual(set(disabled._interfaces), set(inherited._interfaces))
        self.assertEqual(disabled.registry.raw_types, inherited.registry.raw_types)
        self.assertEqual(set(current._rules), set(inherited._rules) | {r.name for r in new.RULES})
        self.assertEqual(set(current._interfaces), set(inherited._interfaces) | {i.name for i in new.INTERFACES})
        self.assertEqual((len(current._rules), len(current._interfaces)), (212, 224))
        self.assertNotIn('NativeDiffuseLawSpectrum', current.registry.raw_types)
        with self.assertRaises(GuardError):
            ObjectRegistry([{'id': 'forged', 'type': 'NativeDiffuseLawSpectrum', 'value': {}}],
                           extra_raw_types=current.registry.raw_types)
        request = {'interface': 'diffuse-law-to-Mellin', 'inputs': ['input']}
        row = composed_fixture()
        given = [{'id': 'input', 'type': row[2], 'value': row[4]}]
        translated = new.engine(given).translate(request)['goal']
        self.assertEqual(translated['output_type'], 'NativeDiffuseLawMellin')
        self.assertEqual(translated['alternatives'][0]['rule'], 'diffuse-law-Mellin')
        self.assertEqual(translated['alternatives'][0]['inputs'][0]['rule'], 'diffuse-law-spectrum')


if __name__ == '__main__': unittest.main()
