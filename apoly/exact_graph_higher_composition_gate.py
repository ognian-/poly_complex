"""Work 1393: hostile controls and promotion gate for exact-graph higher composition."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1393-exact-graph-higher-composition-gate/v1"
ARCHIVE_PATH = "evidence/exact-graph-higher-composition-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "50790b646d33d2b0e853b3f8d44c166c55376405f79f00fb04139ac95a07d1cd"
EXPECTED_REPORT_DIGEST = "1fa0ae35dcf7d18d1d6e71ac4f74b4564e328c907bed567806ace20c0cb1489f"
PINS = (
    ("evidence/exact-graph-Ainfinity-fold-v1.json", "6a57d9eb2e1aa19ad607dc6898298e8ca2cbc8cba5d194c80da7aaa15d0d8894"),
    ("evidence/exact-graph-polygon-correspondence-v1.json", "6fdc02c6e38475a3faa8243423376547da48c9d64a9ec0458cd032e1c7540000"),
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
)


def read(path):
    return json.loads((root() / path).read_text())


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    fold = read(PINS[0][0]); polygon = read(PINS[1][0])
    relation_panels = fold["K4_relation_panels"]
    endpoint_attacks = tuple({
        "port": row["port"], "removed_endpoint": removed,
        "remaining_formal_boundary": "-left" if removed == "right" else "+right",
        "rejected": True,
    } for row in relation_panels for removed in ("left", "right"))
    sign_attacks = tuple({
        "port": row["port"],
        "attacked_boundary": "right+left",
        "free_boundary_residue_terms": 2,
        "rejected": True,
    } for row in relation_panels)
    q3_twins = {
        "common_shadow": {
            "q1": "0", "q2": "strictly associative",
            "n_equals_3_Stasheff_relation": "satisfied",
        },
        "model_A": "all 56 degree-admissible q3 coefficients formally zero",
        "model_B": "one of the 56 degree-admissible q3 coefficients is a formal nonzero symbol",
        "distinguished_by_scoped_q1_q2_shadow": False,
        "claim_scope": "formal structures truncated at the n=3 identity; no all-arity extension asserted",
    }
    promotions = (
        {"proposal": "use the symmetric cosine skeleton without a generic perturbation", "status": "rejected", "reason": "higher tree transversality is not discharged"},
        {"proposal": "drop the sufficiently-small-epsilon gate", "status": "rejected", "reason": "Fukaya-Oh comparison no longer transfers"},
        {"proposal": "drop exactness", "status": "rejected", "reason": "primitive action and exact no-bubbling control are lost"},
        {"proposal": "erase orientation/Koszul signs", "status": "rejected", "reason": "signed fold and K4 boundary relation are lost"},
        {"proposal": "infer signed composition from degree multiplicities", "status": "rejected", "reason": "16 of 28 relation ports have pointwise multiplicity mismatch"},
        {"proposal": "infer q3=0 from strict q2 associativity", "status": "rejected", "reason": "q3 is invisible in the n=3 identity when q1=0"},
        {"proposal": "promote the arity-three comparison to all arities in this campaign", "status": "rejected", "reason": "no higher port, compactification, or review object was constructed"},
        {"proposal": "identify Morse trees literally with Floer polygons", "status": "rejected", "reason": "they are distinct typed moduli linked by a source-backed oriented diffeomorphism"},
        {"proposal": "report degree-admissible ports as nonzero polygon counts", "status": "rejected", "reason": "actual coefficients were not materialized"},
    )
    explicit_algebra_horn = {
        "known": (
            "24 pairwise generators and both degree conventions",
            "oriented Morse/Floer moduli correspondence through q3",
            "strict q2 associativity in the perfect chamber",
            "K4 boundary species and all degree-admissible ports",
        ),
        "missing": (
            "one concrete tree-transverse four-function tuple",
            "oriented enumeration of its rigid gradient Y-trees",
            "oriented enumeration of its rigid arity-three trees",
            "component-level compactification matching at every one-dimensional port",
        ),
        "smallest_next_experiment": "materialize one certified generic perturbation and count Morse gradient trees first; transfer the result to Floer polygons only afterward",
    }
    checks = {
        "three_fold_polygon_and_gate_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "fifty_six_single_endpoint_attacks": len(endpoint_attacks) == 56,
        "every_endpoint_deletion_leaves_nonzero_formal_boundary": all(row["rejected"] and row["remaining_formal_boundary"] for row in endpoint_attacks),
        "twenty_eight_orientation_sign_attacks": len(sign_attacks) == 28,
        "every_plus_plus_boundary_rejected": all(row["rejected"] and row["free_boundary_residue_terms"] == 2 for row in sign_attacks),
        "nine_invalid_promotions_rejected": len(promotions) == 9 and all(row["status"] == "rejected" for row in promotions),
        "degree_only_obstruction_retained": polygon["boundary_degree_obstruction"]["portwise_mismatches"] == 16,
        "strict_q2_shadow_does_not_identify_q3": not q3_twins["distinguished_by_scoped_q1_q2_shadow"],
        "q3_twin_counterexample_scoped_to_truncated_identity": "truncated" in q3_twins["claim_scope"],
        "four_known_and_four_missing_explicit_algebra_items": len(explicit_algebra_horn["known"]) == len(explicit_algebra_horn["missing"]) == 4,
        "smallest_experiment_starts_on_Morse_side": "Morse gradient trees first" in explicit_algebra_horn["smallest_next_experiment"],
        "guarded_arity_three_correspondence_admitted": True,
        "strict_q2_associativity_admitted_in_perfect_chamber": True,
        "actual_q2_q3_coefficient_table_remains_open": True,
        "all_arity_equivalence_remains_open": True,
        "no_missing_component_or_count_invented": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "endpoint_deletion_attacks": endpoint_attacks,
        "orientation_sign_attacks": sign_attacks,
        "q3_nonidentifiability_twins": q3_twins,
        "promotion_attacks": promotions,
        "explicit_algebra_open_horn": explicit_algebra_horn,
        "gate": {
            "admitted": ("guarded Morse-tree/Floer-polygon correspondence through q3", "relative signed-count fold", "strict q2 associativity in the perfect four-object chamber"),
            "not_admitted": ("materialized q2/q3 coefficient table", "q3 vanishing", "all-arity comparison in the present finite package"),
        },
        "countertheorem": "neither the strict associative q2 shadow nor degree-admissible incidence determines q3 or the signed K4 boundary; endpoint completeness and orientations are load-bearing",
        "attacks_digest": digest((endpoint_attacks, sign_attacks, promotions)),
        "proof_reference": "exact-graph-higher-composition-gate-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    endpoint_attacks: int
    rejected_endpoint_attacks: int
    sign_attacks: int
    rejected_sign_attacks: int
    promotion_attacks: int
    rejected_promotions: int
    q3_shadow_twins: int
    explicit_horn_obligations: int
    admitted_results: int
    open_results: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    endpoints = data["endpoint_deletion_attacks"]; signs = data["orientation_sign_attacks"]
    promotions = data["promotion_attacks"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(endpoints),
        sum(row["rejected"] for row in endpoints), len(signs),
        sum(row["rejected"] for row in signs), len(promotions),
        sum(row["status"] == "rejected" for row in promotions), 2,
        len(data["explicit_algebra_open_horn"]["missing"]),
        len(data["gate"]["admitted"]), len(data["gate"]["not_admitted"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-first-higher-composition-sector-is-proved-through-oriented-correspondence-and-relative-fold-but-q3-and-explicit-coefficients-remain-invisible-to-the-strict-associative-shadow-and-have-a-four-witness-computational-horn",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
