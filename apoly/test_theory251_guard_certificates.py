#!/usr/bin/env python3
"""Dependency-scoped guard and typed-state hostile controls."""
from copy import deepcopy
import unittest

from mechanism_discovery import (
    append_guard_certificate, append_probe, certificate_applies, propose,
)
from test_mechanism_discovery import CONTRACT, state


class GuardCertificateTests(unittest.TestCase):
    def initial(self):
        old = state()
        old["source_versions"] = {"source-A": "sha-A"}
        return append_guard_certificate(
            old, guard="native-filler-unresolved",
            bindings={"boundary": "b", "observer": "o"},
            evidence="reviewed-native-census", issuer="receiver-local-review",
            source_versions={"source-A": "sha-A"},
        )

    def test_exact_context_certifies_and_wrong_same_sort_does_not(self):
        s = self.initial()
        row = propose(s, [CONTRACT], strict_certificates=True)
        self.assertEqual(row["portfolio"][0]["guard_debt"], [])
        different = deepcopy(s)
        different["objects"]["o2"] = deepcopy(different["objects"]["o"])
        different["relations"] = [["annihilated_by", "b", "o2"]]
        row = propose(different, [CONTRACT], strict_certificates=True)
        self.assertEqual(len(row["portfolio"]), 1)
        self.assertIn("uncertified-context:native-filler-unresolved",
                      row["portfolio"][0]["guard_debt"])

    def test_mutation_and_source_version_invalidate_only_dependents(self):
        s = self.initial()
        cert = s["guard_certificates"][0]
        self.assertTrue(certificate_applies(s, cert,
                                            {"boundary": "b", "observer": "o"}))
        unrelated = append_probe(s, {"id": "other", "candidate_id": "c",
                                     "outcome": "inconclusive", "evidence": "local",
                                     "new_objects": {"x": {"sort": "Other",
                                                           "category": "other"}}})
        self.assertTrue(certificate_applies(unrelated, cert,
                                            {"boundary": "b", "observer": "o"}))
        related = append_probe(s, {"id": "incident", "candidate_id": "c",
                                   "outcome": "narrowed-hypothesis", "evidence": "local",
                                   "new_objects": {"x": {"sort": "Other",
                                                         "category": "other"}},
                                   "new_relations": [["meets", "b", "x"]]})
        self.assertFalse(certificate_applies(related, cert,
                                             {"boundary": "b", "observer": "o"}))
        resourced = append_probe(s, {"id": "repin", "candidate_id": "c",
                                      "outcome": "source-mismatch", "evidence": "source-B",
                                      "source_version_updates": {"source-A": "sha-B"}})
        self.assertFalse(certificate_applies(resourced, cert,
                                             {"boundary": "b", "observer": "o"}))

    def test_certification_requires_known_pin_and_prior_status(self):
        s = state()
        s["source_versions"] = {"source-A": "sha-A"}
        with self.assertRaises(ValueError):
            append_guard_certificate(s, guard="native-filler-unresolved",
                                     bindings={"boundary": "b"}, evidence="receipt",
                                     issuer="reviewer",
                                     source_versions={"source-A": "wrong"})
        s["guards"]["native-filler-unresolved"] = "unknown"
        with self.assertRaises(ValueError):
            append_guard_certificate(s, guard="native-filler-unresolved",
                                     bindings={"boundary": "b"}, evidence="receipt",
                                     issuer="reviewer")

    def test_incident_map_invalidates_but_unrelated_map_does_not(self):
        s = self.initial()
        cert = s["guard_certificates"][0]
        unrelated = append_probe(s, {"id": "unrelated-map", "candidate_id": "c",
                                     "outcome": "inconclusive", "evidence": "typed",
                                     "new_objects": {"x": {"sort": "Other", "category": "other"},
                                                     "y": {"sort": "Other", "category": "other"}},
                                     "new_maps": {"xy": {"source": "x", "target": "y",
                                                         "authority": "candidate"}}})
        self.assertTrue(certificate_applies(unrelated, cert,
                                            {"boundary": "b", "observer": "o"}))
        incident = append_probe(s, {"id": "incident-map", "candidate_id": "c",
                                    "outcome": "narrowed-hypothesis", "evidence": "typed",
                                    "new_objects": {"x": {"sort": "Other", "category": "other"}},
                                    "new_maps": {"bx": {"source": "b", "target": "x",
                                                        "authority": "candidate"}}})
        self.assertFalse(certificate_applies(incident, cert,
                                             {"boundary": "b", "observer": "o"}))

    def test_typed_map_only_enters_through_probe(self):
        s = state()
        report = append_probe(s, {"id": "map", "candidate_id": "candidate",
                                  "outcome": "exact-positive", "evidence": "finite-check",
                                  "new_maps": {"f": {"source": "b", "target": "o",
                                                     "authority": "computational"}}})
        self.assertNotIn("maps", s)
        self.assertEqual(report["maps"]["f"]["authority"], "computational")
        with self.assertRaises(ValueError):
            append_probe(s, {"id": "invalid-map", "candidate_id": "candidate",
                             "outcome": "exact-positive", "evidence": "finite-check",
                             "new_maps": {"f": {"source": "b", "target": "missing",
                                                "authority": "proved"}}})


if __name__ == "__main__":
    unittest.main()
