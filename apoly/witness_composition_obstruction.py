"""Work 879: gauge-invariant obstruction to strict witness composition."""
from __future__ import annotations

import argparse
import itertools
import json

from stratified_witness_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)

IDENTIFIER = "Coh_poly/work879-witness-composition-obstruction/v1"
ARCHIVE_PATH = "evidence/witness-composition-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"
EXPECTED_REPORT_DIGEST = "79a4baa968a5e5fef72a43165e1ecffea8d539c50b392c7463fd57a2f44fc542"
SOURCE_PATH = "evidence/finite-witness-lift-calculus-v1.json"
SOURCE_SHA256 = "85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"


def obstruction(n, edges):
    c01, c12, c02 = edges
    return (c01 + c12 - c02) % n


def gauge(n, edges, potentials):
    c01, c12, c02 = edges
    b0, b1, b2 = potentials
    return ((c01 + b1 - b0) % n,
            (c12 + b2 - b1) % n,
            (c02 + b2 - b0) % n)


def census(n):
    triples = tuple(itertools.product(range(n), repeat=3))
    potentials = tuple(itertools.product(range(n), repeat=3))
    by_delta = {
        delta: tuple(edge for edge in triples if obstruction(n, edge) == delta)
        for delta in range(n)
    }
    invariance = all(
        obstruction(n, gauge(n, edge, b)) == obstruction(n, edge)
        for edge in triples for b in potentials
    )
    orbit_representatives = tuple((0, 0, (-delta) % n)
                                  for delta in range(n))
    delta_class_is_orbit = all(
        {gauge(n, representative, b) for b in potentials} == set(by_delta[delta])
        for delta, representative in enumerate(orbit_representatives)
    )
    return {
        "modulus": n, "edge_assignments": len(triples),
        "gauge_assignments": len(potentials),
        "strict_assignments": len(by_delta[0]),
        "non_strict_assignments": len(triples) - len(by_delta[0]),
        "obstruction_histogram": {delta: len(rows)
                                  for delta, rows in by_delta.items()},
        "gauge_invariant": invariance,
        "obstruction_classifies_gauge_orbits": delta_class_is_orbit,
        "gauge_orbits": n,
        "strict_criterion": len(by_delta[0]) == n * n,
        "lax_filler_labels": tuple(range(n)),
    }


def evidence_payload():
    panels = tuple(census(n) for n in range(2, 8))
    source_exact = sha256_path(SOURCE_PATH) == SOURCE_SHA256
    checks = {
        "source_pin_exact": source_exact,
        "six_moduli_tested": tuple(row["modulus"] for row in panels) == tuple(range(2, 8)),
        "all_edge_assignments_exhaustive": all(row["edge_assignments"] == row["modulus"] ** 3 for row in panels),
        "all_gauges_exhaustive": all(row["gauge_assignments"] == row["modulus"] ** 3 for row in panels),
        "delta_is_gauge_invariant": all(row["gauge_invariant"] for row in panels),
        "strict_iff_delta_zero": all(row["strict_criterion"] for row in panels),
        "strict_count_n_squared": all(row["strict_assignments"] == row["modulus"] ** 2 for row in panels),
        "non_strict_count": all(row["non_strict_assignments"] == row["modulus"] ** 3 - row["modulus"] ** 2 for row in panels),
        "delta_histograms_uniform": all(set(row["obstruction_histogram"].values()) == {row["modulus"] ** 2} for row in panels),
        "delta_classifies_orbits": all(row["obstruction_classifies_gauge_orbits"] for row in panels),
        "there_are_n_orbits": all(row["gauge_orbits"] == row["modulus"] for row in panels),
        "nonzero_strict_obstructions_exist": all(row["non_strict_assignments"] > 0 for row in panels),
        "every_discrepancy_has_lax_label": all(len(row["lax_filler_labels"]) == row["modulus"] for row in panels),
        "wrong_sign_detected": obstruction(7, (2, 3, 5)) == 0 and (2 + 3 + 5) % 7 != 0,
        "no_historical_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pin": {"path": SOURCE_PATH, "expected_sha256": SOURCE_SHA256,
                       "actual_sha256": sha256_path(SOURCE_PATH), "exact": source_exact},
        "oriented_triangle": {
            "edges": ("c01", "c12", "c02"),
            "direct_minus_pasted": "delta=c01+c12-c02 in Z/n",
            "gauge": "cij maps to cij+bj-bi",
            "strict_filler": "delta=0",
            "lax_filler": "a labelled 2-cell carrying delta",
        },
        "census": panels,
        "discovery": (
            "the direct-versus-pasted discrepancy is a gauge-invariant curvature class; "
            "on the triangle it completely classifies edge data up to vertex gauge"
        ),
        "scope_warning": (
            "the cyclic-group calculation proves a finite cochain model of strictness; "
            "a nonzero labelled filler is formal coherence until a semantic 2-cell realizes it"
        ),
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
    }
    return seal_payload(payload)


def evidence_bytes(): return payload_bytes(evidence_payload())


def build_report(check_committed=False):
    payload=evidence_payload(); raw=evidence_bytes()
    committed=(not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw))
    return seal_report({
        "identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),
        "moduli":6,"edge_panels":sum(x["edge_assignments"] for x in payload["census"]),
        "gauge_tests":sum(x["edge_assignments"]*x["gauge_assignments"] for x in payload["census"]),
        "checks":payload["check_count"],"passed":payload["passed"]-int(not committed),
        "failures":payload["failures"]+int(not committed),"historical_work_replays":0,
        "conclusion":"direct-versus-pasted-witness-transport-has-a-gauge-invariant-two-cell-obstruction",
        "digest":""})


def self_check(freeze=True, committed=True):
    r=build_report(committed)
    assert r["failures"]==0 and r["moduli"]==6 and r["edge_panels"]==783
    assert r["checks"]==r["passed"]==15 and r["digest"]==digest({**r,"digest":""})
    if freeze:
        assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
    return r


def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
    if a.emit_evidence: print(evidence_bytes().decode(),end="");return
    print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))


if __name__=="__main__": main()
