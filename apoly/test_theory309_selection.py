"""Sage-free independent exact verification of all native fixed-fiber cases."""
import json
import unittest
from itertools import combinations

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix
from theory309_selection import (load_native_receiver, select_address, select_native_sharp,
                                 affine_action, column_words, xor_sum)


def binary_rank(words):
    pivots = {}
    for word in words:
        while word:
            j = word.bit_length() - 1
            if j not in pivots:
                pivots[j] = word
                break
            word ^= pivots[j]
    return len(pivots)


class NativeSelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = json.loads((ROOT / 'theory309-integral.json').read_text())
        cls.d = load_native_receiver()

    def test_pins_and_complete_native_group(self):
        p = self.p
        for source in p['sources'] + [p['producer'], p['sage_free_service']]:
            self.assertEqual(file_sha(ROOT / source['path']), source['sha256'])
        group = [tuple(map(tuple, g['signed_permutation'])) for g in p['group_elements']]
        identity = tuple((j, 1) for j in range(48))
        self.assertEqual(group[0], identity)
        self.assertEqual(len(set(group)), 24)
        def compose(g, h):
            return tuple((g[j][0], sign * g[j][1]) for j, sign in h)
        for i, g in enumerate(group):
            self.assertEqual(sorted(j for j, s in g), list(range(48)))
            for j, h in enumerate(group):
                self.assertEqual(compose(g, h), group[p['multiplication_table'][i][j]])
        for g, receipt in zip(group, p['group_elements']):
            evaluated = identity
            for letter in receipt['word']:
                evaluated = compose(group[letter + 1], evaluated)
            self.assertEqual(g, evaluated)

    def test_completeness_of_subgroups_subspaces_and_exclusion_guards(self):
        c, table = self.p['finite_fixed_fiber_certificate'], self.p['multiplication_table']
        stable, excluded = c['receipts'], c['nonstable_pair_guards']
        groups = {frozenset(r['subgroup_indices']) for r in stable}
        spaces = {frozenset(r['syndrome_subspace_words']) for r in stable
                  if r['subgroup_indices'] == [0]}
        self.assertEqual(len(groups), 30)
        self.assertEqual(len(spaces), 67)
        def closure(generators):
            reached, queue = {0}, [0]
            for current in queue:
                for generator in generators:
                    image = table[generator][current]
                    if image not in reached:
                        reached.add(image)
                        queue.append(image)
            return frozenset(reached)
        # Contains trivial subgroup and is closed under adjoining each group
        # element: induction proves this list includes EVERY subgroup.
        self.assertIn(frozenset([0]), groups)
        for group in groups:
            self.assertEqual(closure(group), group)
            for j in range(24):
                self.assertIn(closure(group | {j}), groups)
        self.assertIn(frozenset([0]), spaces)
        for W in spaces:
            self.assertIn(0, W)
            self.assertTrue(all(a ^ b in W for a in W for b in W))
            for j in range(16):
                self.assertIn(W | {a ^ j for a in W}, spaces)
        pairs = set()
        for receipt in stable + excluded:
            key = (frozenset(receipt['subgroup_indices']), frozenset(receipt['syndrome_subspace_words']))
            self.assertNotIn(key, pairs)
            pairs.add(key)
        self.assertEqual(pairs, {(G, W) for G in groups for W in spaces})
        self.assertEqual(len(stable), 546)
        self.assertEqual(len(excluded), 1464)
        for receipt in excluded:
            W = set(receipt['syndrome_subspace_words'])
            j, k = receipt['violating_generator'], receipt['syndrome_word']
            self.assertIn(j, receipt['subgroup_indices'])
            self.assertIn(k, W)
            image = xor_sum(self.d['group'][j]['V'][a] for a in range(4) if k >> a & 1)
            self.assertEqual(image, receipt['image_word'])
            self.assertNotIn(image, W)

    def test_every_universal_fixed_carry_certificate_independently(self):
        d = self.d
        for receipt in self.p['finite_fixed_fiber_certificate']['receipts']:
            G, W = receipt['subgroup_indices'], set(receipt['syndrome_subspace_words'])
            basis_packet = receipt['invariant_code_basis']
            L = column_words(unpack_matrix(basis_packet), basis_packet['columns'])
            WBpacket = receipt['syndrome_subspace_basis']
            WB = column_words(unpack_matrix(WBpacket), WBpacket['columns'])
            Ypacket = receipt['fixed_carry_solution_matrix']
            Y = column_words(unpack_matrix(Ypacket), Ypacket['columns'])
            span = {0}
            for column in WB:
                span |= {k ^ column for k in span}
            self.assertEqual(span, W)
            # Independently characterize the whole invariant code space by
            # equations in 48 variables, not producer orbit indicators.
            equations = [sum(((d['H'][j] >> a) & 1) << j for j in range(48)) for a in range(4)]
            equations += [1 << j for j in range(48) if d['H'][j] not in W]
            for g in G:
                equations += [(1 << j) ^ (1 << dest) for j, (dest, _) in enumerate(d['group'][g]['signed'])]
                for k in W:
                    image = xor_sum(d['group'][g]['V'][a] for a in range(4) if k >> a & 1)
                    self.assertIn(image, W)
            self.assertEqual(binary_rank(L), len(L))
            self.assertEqual(len(L), 48 - binary_rank(equations))
            self.assertTrue(all((equation & p).bit_count() % 2 == 0 for equation in equations for p in L))
            self.assertEqual(len(Y), len(L))
            for p, coefficients in zip(L, Y):
                k = xor_sum(WB[a] for a in range(len(WB)) if coefficients >> a & 1)
                self.assertIn(k, W)
                for g in G:  # all subgroup elements, not only generators
                    self.assertEqual(affine_action(d, g, p, k), (p, k))

    def test_public_service_all_low_weight_code_tails_and_transport_choices(self):
        d = self.d
        checked = 0
        for size in (0, 2, 3):
            for support in combinations(range(48), size):
                if xor_sum(d['H'][j] for j in support):
                    continue
                checked += 1
                tail = [int(j in support) for j in range(48)]
                result = select_address(tail, d)
                p = sum(value << j for j, value in enumerate(tail))
                k = sum(value << a for a, value in enumerate(result['carry']))
                q, k0 = int(result['canonical_tail_hex'], 16), result['canonical_carry_word']
                # Every possible transport from q to p gives the same carry.
                for g in range(24):
                    pp, kk = affine_action(d, g, q, k0)
                    if pp == p:
                        self.assertEqual(kk, k)
                for g in (1, 2, 3):
                    pp, kk = affine_action(d, g, p, k)
                    selected = select_address([(pp >> j) & 1 for j in range(48)], d)
                    self.assertEqual(kk, sum(value << a for a, value in enumerate(selected['carry'])))
        self.assertEqual(checked, 1097)

    def test_full_175_123_service_and_nonadditivity(self):
        p = self.p
        for sample in p['exact_section_samples']:
            selected = select_native_sharp(sample['tail'])
            # Independent eliminators can choose different signed vectors but
            # must retain exact native class, tail and carry.
            for key in ('tail', 'carry', 'full_175_parity_hex', 'full_123_address_hex', 'exact_minimum'):
                self.assertEqual(selected[key], sample[key])
            v = selected['twice_half_vector']
            self.assertEqual(selected['full_175_parity_hex'], hex(sum((a & 1) << j for j, a in enumerate(v))))
            self.assertEqual(selected['automatic_promotions'], 0)
        witness = p['explicit_nonadditivity']
        self.assertNotEqual(witness['sum_of_section_addresses'][1], witness['section_at_sum']['carry'])
        self.assertEqual(witness['code_basis_pair'], [0, 1])

    def test_literal_hostile_guards(self):
        for bad in ([True] + [0] * 47, [0.0] * 48, [0] * 47, [2] + [0] * 47, '0' * 48):
            with self.assertRaises(ValueError):
                select_native_sharp(bad)
        with self.assertRaises(ValueError):
            select_native_sharp([1] + [0] * 47)


if __name__ == '__main__':
    unittest.main()
