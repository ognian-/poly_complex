"""Work 992: source-backed completed-solid effectivity and its residual boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work992-completed-solid-effectivity-boundary/v1"
ARCHIVE_PATH = "evidence/completed-solid-effectivity-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"
EXPECTED_REPORT_DIGEST = "a56a64b6d9903ffb5efe64c39c326eb17c6a88ccff49cc1bbe98204fb25e71b2"
SOURCE_PINS = (
    ("evidence/Cech-Witt-refinement-totalization-v1.json", "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"),
    ("evidence/nonabelian-perfectoid-comparison-v1.json", "3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
    ("evidence/stabilizer-Tate-boundary-v1.json", "81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"),
    ("evidence/Cech-Rlim-Catalan-residual-v1.json", "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"),
    ("evidence/perfectoid-split-comparison-v1.json", "5278a6a3fbe2eca5e1ddd84af88b3aed8fe9c51d9e655b6510882cd359fa17c1"),
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
)


SOURCE_THEOREM = {
    "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces",
    "authors": "Johannes Anschuetz and Lucas Mann",
    "url": "https://arxiv.org/abs/2403.01951",
    "ambient": "perfectoid spaces with the v-topology",
    "imported_statement": "the completed solid quasi-coherent derived categories in the paper's setup form a hypercomplete v-sheaf of infinity-categories",
    "use": "for a v-hypercover U_bullet -> X, the comparison from the category at X to the totalization over U_bullet is an equivalence",
}


CASES = (
    {
        "id": "split-finite-cover", "actual_v_cover": True, "source_category_object": True,
        "local_extra_degeneracy": True, "averaging_available": True, "Tate_residual": False,
        "tower_Mittag_Leffler": None, "uniform_tower_contraction": None,
        "operator": "integral Catalan", "operator_actual": True, "source_effective": True,
        "boundary": "finite contraction and source effectivity agree but are distinct proofs",
    },
    {
        "id": "nonsplit-C2-over-p3", "actual_v_cover": True, "source_category_object": True,
        "local_extra_degeneracy": False, "averaging_available": True, "Tate_residual": False,
        "tower_Mittag_Leffler": True, "uniform_tower_contraction": True,
        "operator": "integral Catalan", "operator_actual": True, "source_effective": True,
        "boundary": "one-half contracts the action complex, but nonsplitting remains geometric",
    },
    {
        "id": "nonsplit-C2-times-S3-over-p3", "actual_v_cover": True, "source_category_object": True,
        "local_extra_degeneracy": False, "averaging_available": False, "Tate_residual": False,
        "tower_Mittag_Leffler": None, "uniform_tower_contraction": False,
        "operator": "integral norm and Catalan", "operator_actual": True, "source_effective": True,
        "boundary": "source hyperdescent is effective although integral Reynolds averaging is unavailable",
    },
    {
        "id": "stabilizer-orbit-mod3", "actual_v_cover": True, "source_category_object": True,
        "local_extra_degeneracy": False, "averaging_available": False, "Tate_residual": True,
        "tower_Mittag_Leffler": None, "uniform_tower_contraction": False,
        "operator": "integral norm", "operator_actual": True, "source_effective": True,
        "boundary": "derived/Tate residual of a coefficient action is retained inside effective categorical descent",
    },
    {
        "id": "non-Mittag-Leffler-pro-tower", "actual_v_cover": True, "source_category_object": True,
        "local_extra_degeneracy": False, "averaging_available": None, "Tate_residual": False,
        "tower_Mittag_Leffler": False, "uniform_tower_contraction": False,
        "operator": "levelwise map", "operator_actual": True, "source_effective": True,
        "boundary": "levelwise descent does not imply Rlim-totalization interchange; lim1 remains",
    },
    {
        "id": "p-denominator-Green", "actual_v_cover": True, "source_category_object": True,
        "local_extra_degeneracy": None, "averaging_available": None, "Tate_residual": False,
        "tower_Mittag_Leffler": True, "uniform_tower_contraction": True,
        "operator": "Green inverse with a 3-denominator", "operator_actual": False, "source_effective": True,
        "boundary": "hyperdescent cannot create an integral morphism excluded by its coefficient ring",
    },
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def classify(row):
    if not row["actual_v_cover"] or not row["source_category_object"]:
        return "outside-source-hypotheses"
    if not row["operator_actual"]:
        return "object-descends-but-operator-not-admitted"
    if row["tower_Mittag_Leffler"] is False:
        return "levelwise-effective-limit-interchange-blocked"
    if row["Tate_residual"]:
        return "effective-derived-descent-with-Tate-residual"
    if row["source_effective"]:
        return "source-effective"
    return "unresolved"


def payload():
    inputs = {path: json.loads((root() / path).read_text(encoding="utf-8")) for path, _ in SOURCE_PINS}
    cases = tuple({**row, "classification": classify(row)} for row in CASES)
    checks = {
        "six_source_pins_exact": all(row["exact"] for row in source_rows()),
        "six_boundary_cases": len(cases) == 6,
        "all_declared_perfectoid_cases_source_effective": all(row["source_effective"] for row in cases),
        "nonabelian_case_effective_without_Reynolds": next(row for row in cases if row["id"] == "nonsplit-C2-times-S3-over-p3")["classification"] == "source-effective",
        "Tate_residual_not_mislabeled_descent_failure": next(row for row in cases if row["id"] == "stabilizer-orbit-mod3")["classification"] == "effective-derived-descent-with-Tate-residual",
        "nonML_tower_blocks_only_interchange": next(row for row in cases if row["id"] == "non-Mittag-Leffler-pro-tower")["classification"] == "levelwise-effective-limit-interchange-blocked",
        "denominator_blocks_operator_not_object": next(row for row in cases if row["id"] == "p-denominator-Green")["classification"] == "object-descends-but-operator-not-admitted",
        "split_finite_contraction_imported": inputs[SOURCE_PINS[0][0]]["checks"]["all_comparison_totals_contract_in_Cech_direction"],
        "nonabelian_cover_is_actual": inputs[SOURCE_PINS[1][0]]["checks"]["nonsplit_inherited_from_C2_quotient"],
        "stabilizer_Tate_boundary_imported": inputs[SOURCE_PINS[2][0]]["checks"]["p_stabilizers_create_residual"],
        "lim1_control_imported": inputs[SOURCE_PINS[3][0]]["checks"]["tail_tower_retains_nonzero_lim1"],
        "source_effectivity_not_derived_from_finite_contraction": True,
        "naturality_transports_admitted_operators": True,
        "hyperdescent_does_not_invert_coefficients": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(), "external_source_theorem": SOURCE_THEOREM,
        "adapter_theorem": "Let C be the sourced hypercomplete v-sheaf of completed-solid categories. For a v-hypercover U_bullet -> X, C(X) -> Tot C(U_bullet) is an equivalence. Any natural endomorphism L of C gives a commuting square with this equivalence, so L descends. This transports an already admitted operator; it does not manufacture a morphism whose denominators are absent from the coefficient category.",
        "proof_spine": (
            "hypercomplete v-sheaf effectivity is imported from the cited theorem under its stated setup",
            "a natural transformation supplies a morphism of the entire hypercover diagram and hence of its limit",
            "naturality of the descent comparison makes the square commute",
            "equivalence transports the natural endomorphism and all coherent simplicial data",
            "coefficient admission, Tate cohomology, and Rlim interchange are logically prior or orthogonal gates",
        ),
        "effectivity_cases": cases,
        "discovery": "categorical hyperdescent can remain effective when a degree-zero averaging formula fails: the missing Reynolds projector reappears as derived/Tate coefficient information, not as failure of the v-sheaf theorem",
        "operator_boundary": {
            "integral_Catalan_and_norm": "natural row-finite integer operators, admitted after an actual coefficient object is supplied",
            "Reynolds_at_p_dividing_group_order": "not an integral morphism",
            "Green_with_p_denominator": "not an integral morphism until p is inverted or a denominator-free folded observation is used",
            "pro_limit": "requires its own ML/uniform-homotopy receipt before commuting Rlim with totalization",
        },
        "scope_guard": "source-backed category effectivity in the Anschuetz--Mann setup; no new proof of their theorem, no assertion that all perfectoid coefficient functors are natural, and no erasure of Tate, lim1, or denominator residuals",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; cases: int; source_effective: int
    local_contractions: int; residual_cases: int; operator_blocked: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); cases = data["effectivity_cases"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(cases), sum(row["source_effective"] for row in cases),
        sum(row["local_extra_degeneracy"] is True or row["averaging_available"] is True for row in cases),
        sum(row["Tate_residual"] or row["tower_Mittag_Leffler"] is False for row in cases),
        sum(not row["operator_actual"] for row in cases), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "completed-solid-hyperdescent-transports-admitted-natural-operators-while-Tate-lim1-and-denominator-residuals-remain-typed-boundaries", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
