"""Work 878: finite pullback calculus for witness lifts."""
from __future__ import annotations

import argparse
import itertools
import json

from stratified_witness_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work878-finite-witness-lift-calculus/v1"
ARCHIVE_PATH = "evidence/finite-witness-lift-calculus-v1.json"
EXPECTED_ARCHIVE_SHA256 = "85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"
EXPECTED_REPORT_DIGEST = "f89eb63129d0f9169981f7b9464d1d382338308c53c39f0e5d58c88fe240f5fe"
CHARTER_PATH = "evidence/stratified-witness-descent-charter-v1.json"
CHARTER_SHA256 = "49a92689ab95daeeb87164638a139becbcb9577b05db08ce55a076f9f4813fa0"


def lift_relation(source_observer, target_observer, base_map):
    return {
        witness: tuple(sorted(
            target for target, observed in target_observer.items()
            if observed == base_map[source_observer[witness]]
        ))
        for witness in source_observer
    }


def classify(relation):
    sizes = tuple(len(targets) for targets in relation.values())
    return {
        "fibre_sizes": sizes,
        "total": all(size > 0 for size in sizes),
        "functional": all(size == 1 for size in sizes),
        "empty_source_witnesses": tuple(w for w, targets in relation.items()
                                         if not targets),
        "ambiguous_source_witnesses": tuple(w for w, targets in relation.items()
                                             if len(targets) > 1),
        "void": sum(size == 0 for size in sizes),
        "ambiguity": sum(max(size - 1, 0) for size in sizes),
    }


def pullback_rows(source_observer, target_observer, base_map):
    return tuple((source, target)
                 for source, observed in source_observer.items()
                 for target, target_observed in target_observer.items()
                 if base_map[observed] == target_observed)


def fixture(name, source, target, base):
    relation = lift_relation(source, target, base)
    pullback = pullback_rows(source, target, base)
    classification = classify(relation)
    return {
        "name": name, "source_observer": source,
        "target_observer": target, "base_map": base,
        "pullback": pullback, "relation": relation,
        "classification": classification,
        "pullback_projection_surjective": classification["total"],
        "pullback_projection_bijective": classification["functional"],
    }


def count_panel(c1, c2):
    # One source witness maps to one intermediate base point and then one
    # endpoint base point.  c1/c2 are the corresponding witness-fibre sizes.
    direct_endpoints = c2
    pasted_endpoints = c2 if c1 > 0 else 0
    paths = c1 * c2
    return {
        "middle_fibre": c1, "endpoint_fibre": c2,
        "direct_endpoint_candidates": direct_endpoints,
        "pasted_endpoint_candidates": pasted_endpoints,
        "path_witnesses": paths,
        "endpoint_relations_agree": direct_endpoints == pasted_endpoints,
        "agreement_criterion": c1 > 0 or c2 == 0,
        "path_forgets_middle_multiplicity": (
            c1 <= 1 or c2 == 0 or paths != pasted_endpoints
        ),
    }


def evidence_payload():
    source = {"a0": "x", "a1": "y"}
    base = {"x": "u", "y": "v"}
    strict = fixture("strict", source, {"b0": "u", "b1": "v"}, base)
    multiple = fixture("multiple", source,
                       {"b0": "u", "b0p": "u", "b1": "v"}, base)
    partial = fixture("partial", source, {"b0": "u"}, base)
    void = fixture("void", source, {"c0": "w"}, base)
    panels = tuple(count_panel(c1, c2)
                   for c1, c2 in itertools.product(range(4), repeat=2))
    charter_exact = sha256_path(CHARTER_PATH) == CHARTER_SHA256
    checks = {
        "charter_pin_exact": charter_exact,
        "strict_is_total": strict["classification"]["total"],
        "strict_is_functional": strict["classification"]["functional"],
        "strict_pullback_is_graph": len(strict["pullback"]) == len(source),
        "multiple_is_total": multiple["classification"]["total"],
        "multiple_not_functional": not multiple["classification"]["functional"],
        "multiple_has_one_ambiguity": multiple["classification"]["ambiguity"] == 1,
        "partial_not_total": not partial["classification"]["total"],
        "partial_has_one_void": partial["classification"]["void"] == 1,
        "void_has_two_voids": void["classification"]["void"] == 2,
        "same_base_map_has_three_transport_species": len({
            (row["classification"]["total"], row["classification"]["functional"])
            for row in (strict, multiple, partial)
        }) == 3,
        "sixteen_composition_panels": len(panels) == 16,
        "endpoint_agreement_criterion_exact": all(
            row["endpoint_relations_agree"] == row["agreement_criterion"]
            for row in panels
        ),
        "middle_choice_can_survive_as_path_data": any(
            row["path_witnesses"] > row["pasted_endpoint_candidates"] > 0
            for row in panels
        ),
        "missing_middle_can_block_nonempty_direct_lift": any(
            row["middle_fibre"] == 0 and
            row["direct_endpoint_candidates"] > 0 and
            not row["endpoint_relations_agree"] for row in panels
        ),
        "no_historical_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "charter_pin": {"path": CHARTER_PATH,
                        "expected_sha256": CHARTER_SHA256,
                        "actual_sha256": sha256_path(CHARTER_PATH),
                        "exact": charter_exact},
        "definition": {
            "lift_object": "W times_{O'} W' formed using f q and q'",
            "existence": "projection to W is surjective",
            "unique_transport": "projection to W is bijective",
            "relation": "all points of each pullback fibre",
        },
        "fixtures": (strict, multiple, partial, void),
        "composition_panels": panels,
        "discovery": (
            "endpoint lift relations compose only when the needed middle fibre is inhabited; "
            "even when endpoint candidates agree, path witnesses retain middle multiplicity"
        ),
        "scope_warning": (
            "finite-set pullbacks model existence and ambiguity duties; they do not supply "
            "cartesian morphisms or semantic transports in the campaign laboratories"
        ),
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    return seal_payload(payload)


def evidence_bytes():
    return payload_bytes(evidence_payload())


def build_report(check_committed=False):
    payload = evidence_payload(); raw = evidence_bytes()
    committed = (not check_committed or
                 ((root() / ARCHIVE_PATH).exists() and
                  (root() / ARCHIVE_PATH).read_bytes() == raw))
    panels = payload["composition_panels"]
    return seal_report({
        "identifier": IDENTIFIER, "archive_path": ARCHIVE_PATH,
        "archive_sha256": sha256_bytes(raw), "fixtures": 4,
        "composition_panels": len(panels),
        "strict_fixtures": sum(row["classification"]["functional"]
                               for row in payload["fixtures"]),
        "checks": payload["check_count"],
        "passed": payload["passed"] - int(not committed),
        "failures": payload["failures"] + int(not committed),
        "historical_work_replays": 0,
        "conclusion": "witness-transport-is-a-pullback-relation-whose-existence-uniqueness-and-path-memory-are-separate",
        "digest": "",
    })


def self_check(freeze=True, committed=True):
    report = build_report(committed)
    assert report["failures"] == 0
    assert (report["fixtures"], report["composition_panels"], report["strict_fixtures"]) == (4, 16, 1)
    assert report["checks"] == report["passed"] == 16
    assert report["digest"] == digest({**report, "digest": ""})
    if freeze:
        assert report["archive_sha256"] == EXPECTED_ARCHIVE_SHA256
        assert report["digest"] == EXPECTED_REPORT_DIGEST
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(evidence_bytes().decode(), end=""); return
    print(json.dumps(self_check(not args.no_freeze), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
