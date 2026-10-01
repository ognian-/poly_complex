"""Lossless input compression and hostile occurrence/guard reconstruction."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

import theory342_compact as compact
import theory342_overlap as native
from theory261_search import ObjectRegistry


class CompactNative3DInput(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full = {mode: native.fixture(mode) for mode in native.MODES}
        cls.compact = {mode: compact.fixture(mode) for mode in native.MODES}

    def test_all_modes_fit_unchanged_one_million_character_and_byte_registry_budget(self):
        for mode, packet in self.compact.items():
            with self.subTest(mode=mode):
                self.assertLess(len(json.dumps(packet)), 1_000_000)
                self.assertLess(len(json.dumps(packet).encode("utf-8")), 1_000_000)
                registry = ObjectRegistry([{"id": "input", "type": native.SCHEMA, "value": packet}],
                                          extra_raw_types={native.SCHEMA})
                self.assertIsNotNone(registry)
                # Preserve the failure as an unchanged ingress bound, not a
                # native mathematical failure or permission to enlarge it.
                self.assertGreater(len(json.dumps(self.full[mode])), 1_000_000)
                with self.assertRaises(ValueError):
                    ObjectRegistry([{"id": "input", "type": native.SCHEMA, "value": self.full[mode]}],
                                   extra_raw_types={native.SCHEMA})

    def test_exact_roundtrip_changes_only_carrier_models(self):
        for mode in native.MODES:
            full, encoded = self.full[mode], self.compact[mode]
            self.assertEqual(set(encoded), set(full))
            self.assertEqual(encoded["schema"], native.SCHEMA)
            for key in set(full)-{"carrier_models"}:
                self.assertEqual(encoded[key], full[key])
            self.assertEqual(compact.decode(encoded), full)
            self.assertEqual(compact.encode(compact.decode(encoded)), encoded)
            self.assertEqual(compact.decode(full), full)

    def test_full_and_compact_native_analysis_are_exactly_equal_in_all_modes(self):
        for mode in native.MODES:
            with self.subTest(mode=mode):
                direct = native.analyze(self.full[mode])
                self.assertEqual(compact.receive_packet(self.compact[mode]), direct)
                self.assertEqual(compact.receive_packet(self.full[mode]), direct)
                self.assertEqual(compact.execute(self.compact[mode]), direct)

    def test_cochains_and_nondefault_degree_jets_remain_lossless(self):
        packet = deepcopy(self.full["tertiary-comparison"])
        packet["p"], packet["q"] = 0, 1
        packet["cochain_a"] = [i % 9-4 for i in range(len(native.cells(packet["carrier_models"][0])[0]))]
        packet["cochain_b"] = [i % 11-5 for i in range(len(native.cells(packet["carrier_models"][-1])[1]))]
        encoded = compact.encode(packet)
        self.assertEqual(compact.decode(encoded), packet)
        self.assertEqual(compact.receive_packet(encoded), native.analyze(packet))

    def test_identity_stage_occurrences_are_not_deduplicated(self):
        full = native.fixture("fold-fibres", stages=((1, 1, 1),)*4)
        encoded = compact.encode(full)
        recipe = encoded["carrier_models"]
        self.assertEqual(recipe["model_occurrence_count"], 5)
        self.assertEqual([row["occurrence"] for row in recipe["ordered_model_occurrences"]], list(range(5)))
        self.assertEqual(len({row["model_sha256"] for row in recipe["ordered_model_occurrences"]}), 1)
        self.assertEqual(compact.decode(encoded), full)
        wrong = deepcopy(encoded)
        wrong["carrier_models"]["ordered_model_occurrences"] = wrong["carrier_models"]["ordered_model_occurrences"][:1]
        wrong["carrier_models"]["model_occurrence_count"] = 1
        with self.assertRaises(ValueError):
            compact.receive_packet(wrong)
        wrong = deepcopy(encoded)
        wrong["carrier_models"]["ordered_model_occurrences"].reverse()
        with self.assertRaises(ValueError):
            compact.receive_packet(wrong)

    def test_stale_hash_count_order_axis_tag_and_nested_extra_fields_are_rejected(self):
        mutations = []
        for field, value in (("canonical_carrier_models_sha256", "0"*64),
                             ("model_occurrence_count", 3), ("schema", "digest-only"),
                             ("generator", "filesystem:path"), ("native_baseline", "unknown"),
                             ("axes", [4, 3, 3]), ("extra", 0)):
            packet = deepcopy(self.compact["tertiary-comparison"])
            packet["carrier_models"][field] = value
            mutations.append(packet)
        for field, value in (("model_sha256", "0"*64), ("occurrence", 2),
                             ("cell_counts", [27, 189, 324, 161]), ("axes", [3, 3, 4]), ("extra", 0)):
            packet = deepcopy(self.compact["tertiary-comparison"])
            packet["carrier_models"]["ordered_model_occurrences"][0][field] = value
            mutations.append(packet)
        packet = deepcopy(self.compact["tertiary-comparison"])
        packet["carrier_models"]["ordered_model_occurrences"].reverse()
        mutations.append(packet)
        for packet in mutations:
            with self.subTest(recipe=packet["carrier_models"]):
                with self.assertRaises(ValueError):
                    compact.receive_packet(packet)

    def test_bool_float_tuple_aliases_and_removed_occurrences_are_rejected(self):
        for replacement in (True, 0.0):
            packet = deepcopy(self.compact["tertiary-comparison"])
            packet["carrier_models"]["ordered_model_occurrences"][0]["occurrence"] = replacement
            with self.assertRaises(ValueError):
                compact.decode(packet)
        packet = deepcopy(self.compact["tertiary-comparison"])
        packet["carrier_models"]["ordered_model_occurrences"][0]["axes"] = (3, 3, 3)
        with self.assertRaises(ValueError):
            compact.decode(packet)
        packet = deepcopy(self.compact["tertiary-comparison"])
        packet["carrier_models"]["ordered_model_occurrences"].pop()
        with self.assertRaises(ValueError):
            compact.decode(packet)

    def test_unknown_outer_scalar_fields_and_old_cochain_guards_reach_unchanged_checker(self):
        for field, value in (("extra", 0), ("source_record", "unverified"),
                             ("automatic_promotions", 1), ("coefficient", "Q"),
                             ("authority", "promoted"), ("p", 4)):
            full = deepcopy(self.full["tertiary-comparison"])
            full[field] = value
            encoded = compact.encode(full)
            self.assertEqual(encoded[field], value)
            self.assertEqual(compact.decode(encoded)[field], value)
            with self.assertRaises(ValueError):
                native.analyze(full)
            with self.assertRaises(ValueError):
                compact.receive_packet(encoded)
        for value in (True, 0.5, 65):
            encoded = deepcopy(self.compact["tertiary-comparison"])
            encoded["cochain_a"][0] = value
            with self.assertRaises(ValueError):
                compact.receive_packet(encoded)
        encoded = deepcopy(self.compact["tertiary-comparison"])
        encoded["cochain_b"].pop()
        with self.assertRaises(ValueError):
            compact.receive_packet(encoded)

    def test_altered_full_geometry_cannot_be_hash_laundered(self):
        full = deepcopy(self.full["tertiary-comparison"])
        full["carrier_models"][0]["simplices"][3][0]["boundary"][0][1] *= -1
        with self.assertRaises(ValueError):
            compact.encode(full)
        with self.assertRaises(ValueError):
            compact.decode(full)
        forged = deepcopy(self.compact["tertiary-comparison"])
        forged["carrier_models"]["ordered_model_occurrences"][0]["model_sha256"] = native.digest(full["carrier_models"][0])
        forged["carrier_models"]["canonical_carrier_models_sha256"] = native.digest(full["carrier_models"])
        with self.assertRaises(ValueError):
            compact.receive_packet(forged)

    def test_encode_decode_are_caller_owned_and_certificate_delegates_unchanged(self):
        full = deepcopy(self.full["tertiary-comparison"])
        encoded = compact.encode(full)
        encoded["cochain_a"][0] += 1
        self.assertNotEqual(encoded["cochain_a"], full["cochain_a"])
        decoded = compact.decode(self.compact["tertiary-comparison"])
        decoded["carrier_models"][0]["simplices"][0][0]["vertices"][0] = 1
        self.assertEqual(self.full["tertiary-comparison"]["carrier_models"][0]["simplices"][0][0]["vertices"], [0])
        self.assertEqual(compact.decode(self.compact["tertiary-comparison"]), self.full["tertiary-comparison"])
        sentinel = {"unchanged": 1}
        with patch.object(native, "certificate", return_value=sentinel) as delegated:
            self.assertIs(compact.certificate(), sentinel)
            delegated.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
