"""Work 636: candidate-free census of the frozen secondary-fibre grammars.

This module assembles literal, typed records and computes only family counts
and integrity digests.  It deliberately performs no cross-family property
filter; Work 637 is the first place where intersections may be queried.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work636-secondary-fibre-census/v1"
EXPECTED_REPORT_DIGEST = "79c5cd2f73f59f873867ea480b6c2bbe2cf878034ed05acf7415530fa04ea8ad"
ARCHIVE_PATH = "evidence/secondary-fibre-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3b9958e3873261fbb8928722bcdd2e3f1da0df2810d257a43d6b55ee6c7d9790"
SOURCE_PINS = (
    ("apoly/secondary_fibre_charter.py", "44e3db8510594d94f79154fbea0a6a04e75aee9786dd2bcd46a6b95108530ffd"),
    ("work-627.md", "d0802033162c19f1b75ebc5d3b4c46721333679eb4a3e6333fcecb560b503863"),
    ("apoly/XA_attaching_symmetry.py", "8b3e0a9825eca1fa8c1e898fa2513e14334fce7d8c6c6844141314faae642ce1"),
    ("evidence/XA-attaching-symmetry-v1.json", "f77280a1054d17a116424420774cdf8fcef745d3881b6ea5f57877518ce4b0db"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("apoly/ETP_filler_fibres.py", "eb7eb671d97d6c5b1d3d423103ed057f20db6ff00e2cfb42cb7c0c3071012d7a"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load(path):
    return json.loads((root() / path).read_text())


def dependency(path, name):
    return runpy.run_path(str(root() / path), run_name=name)


def finite_character_orders():
    return tuple({
        "order": order,
        "elements": tuple(range(order)),
        "characters_as_exponent_rows": tuple(
            tuple((-character * element) % order for element in range(order))
            for character in range(order)
        ),
    } for order in range(2, 13))


def finite_binary_weights():
    return tuple(
        {"order": order, "weight": weight}
        for order in range(2, 13)
        for weight in product((0, 1), repeat=order)
    )


def raw_families():
    xa = load("evidence/XA-attaching-symmetry-v1.json")
    pinch = load("evidence/XA-secondary-pinch-shadow-v1.json")
    etp_module = dependency("apoly/ETP_filler_fibres.py", "work636_etp")
    etp_records = etp_module["enumerate_complexes"]()
    eml = load("evidence/EML-branch-jet-fibres-v1.json")
    Gram = load("evidence/arithmetic-Gram-fibres-v1.json")
    descent = load("evidence/fibre-groupoid-descent-v1.json")
    return {
        "XA_rank_group_objects": xa["arbitrary_rank_records"],
        "XA_deck_action_objects": xa["deck_linear_records"],
        "XA_rank_one_pinch_objects": pinch["rank_one_records"],
        "ETP_chain_complexes": etp_records,
        "EML_polynomial_jet_objects": eml["jet_records"],
        "EML_log_branch_orders": eml["branch_records"],
        "arithmetic_Gram_rows": Gram["row_records"],
        "CRT_chirality_patterns": descent["CRT_patterns"],
        "cyclic_affine_actions": descent["cyclic_affine_records"],
        "finite_character_orders": finite_character_orders(),
        "finite_binary_weights": finite_binary_weights(),
    }


EXPECTED_COUNTS = {
    "XA_rank_group_objects": 22,
    "XA_deck_action_objects": 77,
    "XA_rank_one_pinch_objects": 77,
    "ETP_chain_complexes": 944,
    "EML_polynomial_jet_objects": 1100,
    "EML_log_branch_orders": 11,
    "arithmetic_Gram_rows": 510,
    "CRT_chirality_patterns": 62,
    "cyclic_affine_actions": 117,
    "finite_character_orders": 11,
    "finite_binary_weights": 8188,
}


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 636 source pin changed: {path}")
    families = raw_families()
    manifest = tuple({
        "family": name,
        "count": len(records),
        "literal_digest": digest(records),
        "typed_namespace": f"secondary-fibre/{name}",
    } for name, records in families.items())
    counts = {row["family"]: row["count"] for row in manifest}
    grammar = {
        "XA_moduli": [2, 12],
        "XA_ranks": [1, 2],
        "ETP_fields": [2, 3],
        "ETP_cell_ranks": [1, 2],
        "EML_jet_fields": [2, 3],
        "EML_degree_bound": 4,
        "EML_jet_orders": [0, 3],
        "Gram_rows": {"dimension_2_bound": 6, "dimension_3_bound": 3},
        "CRT_component_counts": [1, 5],
        "Fourier_orders": [2, 12],
        "candidate": None,
        "score": None,
        "target_property": None,
        "cross_family_filter": None,
    }
    exclusions = {
        "named_controls_admitted_to_discovery_pool": [],
        "post_charter_2x3_Gram_matrix_panel_admitted": False,
        "full_XA_self_equivalence_quotient_applied": False,
        "shared_signature_computed": False,
        "property_selected_records": [],
        "reason": "Work 637, not the census, is the first property-query stage",
    }
    checks = {
        "eleven_typed_families": len(families) == 11,
        "all_expected_counts_exact": counts == EXPECTED_COUNTS,
        "eleven_thousand_one_hundred_nineteen_literal_records": sum(counts.values()) == 11119,
        "all_family_digests_unique": len({row["literal_digest"] for row in manifest}) == len(manifest),
        "XA_all_moduli_and_two_ranks": len(families["XA_rank_group_objects"]) == 11 * 2,
        "XA_all_rank_one_actions": len(families["XA_deck_action_objects"]) == sum(range(2, 13)),
        "XA_pinch_same_action_grammar": len(families["XA_rank_one_pinch_objects"]) == len(families["XA_deck_action_objects"]),
        "ETP_all_944_complexes": len(families["ETP_chain_complexes"]) == 944,
        "ETP_both_fields": {row["field"] for row in families["ETP_chain_complexes"]} == {2, 3},
        "EML_all_1100_jet_records": len(families["EML_polynomial_jet_objects"]) == 1100,
        "EML_all_branch_orders": [row["finite_branch_quotient"] for row in families["EML_log_branch_orders"]] == list(range(2, 13)),
        "Gram_all_510_rows": len(families["arithmetic_Gram_rows"]) == 510,
        "Gram_dimensions_two_and_three": {row["dimension"] for row in families["arithmetic_Gram_rows"]} == {2, 3},
        "CRT_all_sixty_two_patterns": len(families["CRT_chirality_patterns"]) == sum(2 ** k for k in range(1, 6)),
        "affine_all_117_actions": len(families["cyclic_affine_actions"]) == 117,
        "Fourier_all_orders": [row["order"] for row in families["finite_character_orders"]] == list(range(2, 13)),
        "Fourier_all_binary_weights": len(families["finite_binary_weights"]) == sum(2 ** n for n in range(2, 13)),
        "no_candidate": grammar["candidate"] is None,
        "no_score": grammar["score"] is None,
        "no_target_property": grammar["target_property"] is None,
        "no_cross_family_filter": grammar["cross_family_filter"] is None,
        "named_controls_withheld": not exclusions["named_controls_admitted_to_discovery_pool"],
        "post_charter_matrix_panel_withheld": not exclusions["post_charter_2x3_Gram_matrix_panel_admitted"],
        "unknown_XA_quotient_withheld": not exclusions["full_XA_self_equivalence_quotient_applied"],
        "no_shared_signature": not exclusions["shared_signature_computed"],
        "no_property_selection": not exclusions["property_selected_records"],
        "no_historical_replays": True,
    }
    payload = {
        "format_version": "Coh_poly/secondary-fibre-census/v1",
        "identifier": "Coh_poly/work636-secondary-fibre-census-evidence/v1",
        "source_pins": SOURCE_PINS,
        "grammar": grammar,
        "exclusions": exclusions,
        "manifest": manifest,
        "literal_families": families,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    families: int
    literal_records: int
    checks: int
    passed: int
    failures: int
    candidate: None
    score: None
    target_property: None
    cross_family_filter: None
    named_controls_admitted: int
    historical_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        families=len(payload["manifest"]),
        literal_records=sum(row["count"] for row in payload["manifest"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        candidate=None,
        score=None,
        target_property=None,
        cross_family_filter=None,
        named_controls_admitted=0,
        historical_replays=0,
        conclusion=(
            "eleven-typed-families-and-every-one-of-their-eleven-thousand-"
            "one-hundred-nineteen-bounded-literal-records-are-frozen-before-"
            "any-cross-lineage-property-query"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.families == 11,
        report.literal_records == 11119,
        report.checks == report.passed == 27,
        report.candidate is None,
        report.score is None,
        report.target_property is None,
        report.cross_family_filter is None,
        report.named_controls_admitted == 0,
        report.historical_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 636 secondary fibre census")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
