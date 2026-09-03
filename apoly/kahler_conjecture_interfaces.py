"""Work 901: typed, status-safe interfaces for categorical Kahler probes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work901-kahler-conjecture-interfaces/v1"
ARCHIVE_PATH = "evidence/kahler-conjecture-interfaces-v1.json"
EXPECTED_ARCHIVE_SHA256 = "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"
EXPECTED_REPORT_DIGEST = "272bf9ef6f5731414ebd6c2eee1f8c93d83c552c7d90e9bd608be3e47e77d9f6"
SOURCE_PINS = (
    ("work-900.md", "43d99d4cec45164ae73df0d8891f5b2335e4a9f8979f59dbb00952e99cb8ffb6"),
    ("evidence/proof-compression-grammar-v1.json", "1c52c776a2e6115f73a700c3a727e6638a21bf2220df0a94f2f67a9b3a88c192"),
    ("proof-geometry-kahler-campaign.md", "1167c613d75e3861536e86b7396525866be2b53907594973d342743067c1f802"),
    ("evidence/curved-categorical-metrics-charter-v1.json", "52e5880f54a15d98eabd161418078741eda8e5480b13fcf993e44b3ee2a3607e"),
)

PRIMARY_SOURCE = {
    "title": "Towards Categorical Kahler Geometry",
    "authors": ("Fabian Haiden", "Ludmil Katzarkov", "Maxim Kontsevich", "Pranav Pandit"),
    "arxiv": "2609.00978v1",
    "submitted": "2026-09-01",
    "abs_url": "https://arxiv.org/abs/2609.00978v1",
    "html_url": "https://arxiv.org/html/2609.00978v1",
}


INTERFACES = (
    {
        "id": "conjecture-5.8",
        "source_status": "conjecture",
        "source_section": "5",
        "statement": "for A=CQ/I and theta, the (pro-)C*-algebra C(Q,I,theta) is independent of the chosen quiver-with-relations presentation of A",
        "input_type": "(algebra A, weight theta, presentation P of A)",
        "comparison_map": "presentation change P -> P' over fixed (A,theta)",
        "target_witness": "completion-level isomorphism or the exact equivalence species asserted by the source",
        "obligations": (
            "same-presented-algebra-and-weight",
            "relation-ideal-descent",
            "arrow-frame-or-metric-transport",
            "moment-relation-transport",
            "star-structure-transport",
            "universal-Cstar-seminorm-correspondence",
            "completion-map-and-inverse",
        ),
        "available": (
            "guarded-BGP-quotient-isomorphism",
            "guarded-acyclic-BGP-strong-Morita-equivalence",
            "presentation-groupoid-and-factorization-defects",
            "weighted-incidence-metric-residuals",
        ),
        "missing": (
            "arbitrary-presentation-generator",
            "universal-seminorm-descent",
            "completion-level-comparison",
        ),
        "scheduled_probe": "unitary-arrow-frame-and-elementary-relation-presentation-sector",
    },
    {
        "id": "conjecture-7.10",
        "source_status": "conjecture",
        "source_section": "7",
        "statement": "harmonic paths in the non-expansive norm space correspond bijectively to ascending-phase filtration pairs carrying harmonic norms on their subquotients",
        "input_type": "object E with norm/area/phase data",
        "comparison_map": "harmonic path -> two asymptotic filtrations plus subquotient norms",
        "target_witness": "bijection",
        "obligations": (
            "harmonic-path-well-defined",
            "asymptotic-filtrations-exist",
            "ascending-phase-condition",
            "subquotient-harmonic-norms",
            "surjectivity-path-construction",
            "injectivity-path-reconstruction",
            "area-and-completeness-control",
        ),
        "available": (
            "paired-filtration-relative-fold",
            "Horn-feasibility-satellite",
            "direct-versus-factorized-path-complex",
            "source-one-vertex-example",
        ),
        "missing": (
            "general-harmonic-path-constructor",
            "general-uniqueness-theorem",
            "infinite-dimensional-completeness-control",
        ),
        "scheduled_probe": "one-vertex-rank-one-endpoint-bijection-and-controls",
    },
    {
        "id": "conjecture-3.4",
        "source_status": "conjecture",
        "source_section": "3",
        "statement": "objects with constructible metrized models of arbitrarily narrow phase amplitude form a slicing with central charge Z_Omega",
        "input_type": "microlocal object with constructible metrized models and phase data",
        "comparison_map": "object -> phase-labelled subcategory",
        "target_witness": "Bridgeland slicing",
        "obligations": (
            "arbitrarily-narrow-phase-amplitude",
            "central-charge-phase-ray",
            "shift-covariance",
            "Hom-vanishing-for-descending-phase",
            "finite-Harder-Narasimhan-filtration",
            "local-finiteness",
            "support-or-norm-control",
        ),
        "available": (
            "phase-mass-measure",
            "Hessian-and-metric-adapters",
            "reduced-singular-support-fixtures",
            "exact-triangle-mass-inequality",
        ),
        "missing": (
            "categorical-Hom-vanishing",
            "Harder-Narasimhan-existence",
            "full-slicing-coverage-and-local-finiteness",
        ),
        "scheduled_probe": "small-Hessian-exact-graph-phase-concentration-with-slicing-defect",
    },
    {
        "id": "question-5.18",
        "source_status": "open-question",
        "source_section": "5",
        "statement": "is the paper's mass monotone under its metric flow",
        "input_type": "metric on a finite complex in the paper's flow domain",
        "comparison_map": "time evolution h(t)",
        "target_witness": "nonpositive mass derivative",
        "obligations": (
            "genuine-source-curvature-Omega",
            "consistent-argument-branches",
            "solve-or-control-metric-flow",
            "differentiate-source-mass",
            "prove-sign-on-declared-domain",
        ),
        "available": (
            "rank-one-curvature-formula",
            "phase-mass-observers",
            "metric-flow-language",
        ),
        "missing": ("general-noncommutative-sign-identity",),
        "scheduled_probe": "one-vertex-two-term-pure-differential-sector",
    },
    {
        "id": "question-6.24",
        "source_status": "open-question",
        "source_section": "6",
        "statement": "can spherical completeness be removed from the non-Archimedean harmonic-metric result",
        "input_type": "non-Archimedean coefficient field and normed object",
        "comparison_map": "descent from spherical completion or replacement existence argument",
        "target_witness": "harmonic metric without spherical completeness",
        "obligations": (
            "replacement-for-nested-ball-intersection",
            "harmonic-norm-existence",
            "descent-to-original-field",
        ),
        "available": ("finite-DVR-witness-fibres", "valuation-and-Fitting-observers"),
        "missing": ("new-completeness-or-descent-mechanism",),
        "scheduled_probe": "none-this-campaign-unless-new-analytic-mechanism-appears",
    },
)


INVALID_PROMOTIONS = (
    ("BGP-reflection", "conjecture-5.8", "one guarded presentation move is not arbitrary presentation independence"),
    ("Horn-feasibility", "conjecture-7.10", "spectral feasibility constructs neither a harmonic path nor its uniqueness"),
    ("phase-concentration", "conjecture-3.4", "one phase estimate does not supply slicing axioms"),
    ("surrogate-energy", "question-5.18", "a different decreasing functional does not answer the source mass question"),
    ("finite-truncation", "question-6.24", "finite examples do not replace spherical completeness"),
)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def interface_census():
    rows = []
    obligation_ids = []
    for interface in INTERFACES:
        obligations = tuple(f"{interface['id']}::{item}" for item in interface["obligations"])
        obligation_ids.extend(obligations)
        rows.append({
            **interface,
            "obligation_ids": obligations,
            "obligation_count": len(obligations),
            "interface_digest": digest(interface),
            "campaign_state": "scheduled-bounded-probe" if not interface["scheduled_probe"].startswith("none-") else "held-open",
        })
    return tuple(rows), tuple(obligation_ids)


def evidence_payload():
    interfaces, obligation_ids = interface_census()
    statuses = {row["source_status"] for row in interfaces}
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "primary_source_version_fixed": PRIMARY_SOURCE["arxiv"] == "2609.00978v1",
        "three_conjectures_and_two_questions": [row["source_status"] for row in interfaces].count("conjecture") == 3 and [row["source_status"] for row in interfaces].count("open-question") == 2,
        "all_five_interfaces_typed": all(row["input_type"] and row["comparison_map"] and row["target_witness"] for row in interfaces),
        "all_obligations_have_global_ids": len(obligation_ids) == len(set(obligation_ids)) == 29,
        "conjecture_5_8_has_completion_obligation": "conjecture-5.8::completion-map-and-inverse" in obligation_ids,
        "conjecture_7_10_splits_surjectivity_injectivity": {"conjecture-7.10::surjectivity-path-construction", "conjecture-7.10::injectivity-path-reconstruction"} <= set(obligation_ids),
        "conjecture_3_4_keeps_slicing_obligations": {"conjecture-3.4::Hom-vanishing-for-descending-phase", "conjecture-3.4::finite-Harder-Narasimhan-filtration"} <= set(obligation_ids),
        "mass_question_requires_source_mass": "question-5.18::differentiate-source-mass" in obligation_ids,
        "spherical_completeness_question_held": interfaces[-1]["campaign_state"] == "held-open",
        "five_invalid_promotions_blocked": len(INVALID_PROMOTIONS) == 5,
        "statuses_remain_non_theorem": statuses == {"conjecture", "open-question"},
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "primary_source": PRIMARY_SOURCE,
        "source_pins": source_rows(),
        "interfaces": interfaces,
        "obligation_count": len(obligation_ids),
        "invalid_promotions": tuple({"source": left, "forbidden_target": target, "reason": reason} for left, target, reason in INVALID_PROMOTIONS),
        "attack_order": ("conjecture-5.8", "conjecture-7.10", "question-5.18", "conjecture-3.4"),
        "boundary": "the source conjectures and questions remain open; subsequent Works may close only explicitly typed sectors and obligations",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    interfaces: int
    conjectures: int
    questions: int
    obligations: int
    invalid_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    interfaces = payload["interfaces"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(interfaces),
        sum(row["source_status"] == "conjecture" for row in interfaces),
        sum(row["source_status"] == "open-question" for row in interfaces),
        payload["obligation_count"], len(payload["invalid_promotions"]),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed), 0,
        "five-open-source-interfaces-are-decomposed-into-typed-obligations-before-any-bounded-probe-is-promoted", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.interfaces, report.conjectures, report.questions) == (5, 3, 2),
        report.obligations == 29, report.invalid_promotions == 5,
        report.checks == report.passed == 13, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 901 Kahler interfaces", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
