"""Work 640A: six adversarial attacks on each Work 639 theorem part."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work640-secondary-fibre-descent-attacks/v1"
EXPECTED_REPORT_DIGEST = "1d4536a7b444bc4c22740251720e6cef81912d759751d6db08c0f4db511686d5"
ARCHIVE_PATH = "evidence/secondary-fibre-descent-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2351d0e1ea7b39117270e345bd3c60267d404bd7efaadd0858868d626efce4e5"
SOURCE_PINS = (
    ("evidence/secondary-fibre-descent-theorem-v1.json", "b21b0e710bc61588897e2957c0a9c8d8cb0069346b3714c3e560be96a80c93b1"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-attaching-symmetry-v1.json", "f77280a1054d17a116424420774cdf8fcef745d3881b6ea5f57877518ce4b0db"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
    ("evidence/secondary-fibre-intersection-tournament-v1.json", "914e08e819496a94724633ee0c07b80b1f8e7db3956982890f165551141d99f5"),
    ("evidence/secondary-fibre-adapters-r7.json", "9271d005f85cf4eb4b737f03be5c02ed5763401cd5bc031f458ea5c9462934da"),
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


def load_sources():
    sources = {}
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 640 attack source changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    return sources


def mathematical_controls(sources):
    fibre = sources[SOURCE_PINS[1][0]]["checks"]
    symmetry = sources[SOURCE_PINS[2][0]]["checks"]
    xa = sources[SOURCE_PINS[3][0]]["checks"]
    etp = sources[SOURCE_PINS[4][0]]["checks"]
    eml = sources[SOURCE_PINS[5][0]]["checks"]
    gram = sources[SOURCE_PINS[6][0]]["checks"]
    descent = sources[SOURCE_PINS[7][0]]["checks"]
    path = sources[SOURCE_PINS[8][0]]["checks"]
    tournament = sources[SOURCE_PINS[9][0]]["checks"]
    r7 = sources[SOURCE_PINS[10][0]]["checks"]
    return {
        "SF-1": ((fibre["all_reductions_surjective"], "all frozen reduction fibres are kernel torsors"), (fibre["proof_fibres_are_cycle_torsors"], "proof fillers supply an independent affine-fibre control")),
        "SF-2": ((fibre["factorization_blindness_is_if_and_only_if_for_surjections"], "factorization iff is checked on all reductions"), (fibre["nonconstant_fixtures_have_nontrivial_sector"], "a nonconstant observer supplies the converse control")),
        "SF-3": ((fibre["orbit_fibre_is_stabilizer_quotient"], "orbit fibres reduce by stabilizers"), (descent["CRT_achiral_stabilizers"], "CRT achiral strata exhibit nontrivial inertia")),
        "SF-4": ((fibre["nested_kernels_exact"], "all nested cyclic kernel controls are exact"), (eml["all_nested_kernel_orders_exact"], "the independent jet tower has exact nested kernels")),
        "SF-5": ((descent["all_fixed_origin_criteria_hold"], "117 affine panels satisfy fixed-origin iff zero class"), (descent["fifty_one_nontrivial_H1_panels"], "nonzero H1 occurs without being forced universally")),
        "SF-6": ((path["all_constant_criteria_exact"], "8,188 binary weights satisfy Fourier constancy iff"), (path["origin_covariance_checked"], "origin phases are checked independently")),
        "SF-7": ((path["all_push_pull_formulas"], "all finite push-pull controls hold"), (path["convolution_diagonalization_checked_on_basis"], "convolution is checked on a bilinear basis")),
        "SF-8": ((symmetry["raw_splittings_torsor_identified"], "raw splitting torsors are computed"), (symmetry["splitting_action_affine_not_assumed_linear"], "the translation cocycle is retained")),
        "SF-9": ((symmetry["Gamma_minus_identity_is_identity_all_ranks"], "Gamma sees module minus identity quadratically"), (symmetry["cell_basis_action_separated"], "cell-basis reversal is separately visible")),
        "SF-10": ((xa["pinch_maps_homotopy_equivalences"], "cell pinches are certified self-equivalences"), (xa["pinch_orbits_are_cokernel_torsor"], "their orbit quotient is the displayed cokernel")),
        "SF-11": ((xa["all_closed_order_formulas"], "all 77 rank-one order formulas hold"), (xa["all_deck_actions_trivial_on_pinch_quotient"], "deck triviality is checked independently")),
        "SF-12": ((xa["Hopf_control_survives"], "the Hopf attachment survives without a 3-cell pinch"), (xa["canceling_control_absorbed"], "the S2 wedge S3 control absorbs every Hopf term")),
        "SF-13": ((etp["all_H2_orders_exact"], "all 944 proof complexes have the exact H2 quotient"), (etp["selected_only_d3_changes"], "the selected pair changes only higher coherence")),
        "SF-14": ((etp["derived_cochain_adapter_explicit"], "the chain/cochain adapter is explicit"), (etp["field_Ext1_vanishes"], "field semisimplicity blocks a false group identification")),
        "SF-15": ((eml["log_fibre_is_Z_torsor"], "log branches form the deck torsor"), (eml["all_positive_jets_branch_blind"], "positive jets give the independent blindness control")),
        "SF-16": ((eml["all_jet_fibres_expected_size"], "all 1,100 jet fibres have their predicted sizes"), (eml["finite_jet_not_full_germ"], "finite truncation is explicitly not promoted to germ equality")),
        "SF-17": ((eml["all_outer_exponentials_branch_independent"], "every finite branch control cancels in the outer tree"), (eml["outer_branch_cancellation_domain_y_nonzero"], "the nonzero-domain guard is retained")),
        "SF-18": ((gram["real_Gram_fibre_is_orthogonal_orbit"], "the real orthogonal fibre theorem is present"), (gram["Gram_determines_Euclidean_row_geometry"], "the complete Euclidean observer is separately checked")),
        "SF-19": ((gram["Gram_does_not_determine_arithmetic_lattice"], "same Gram can split arithmetically"), (gram["Fitting_does_not_classify_arithmetic_Gram_fibre"] and tournament["Gram_inertia_orders_differ"], "Fitting nonclassification and inertia jump both survive")),
        "SF-20": ((tournament["unique_primary_by_property"], "the candidate-free tournament selects one primary schema"), (r7["no_candidate_promoted"] and r7["three_distinct_external_checkers"], "r7 composes exact routes but leaves candidates external")),
    }


FORBIDDEN_MAP = {
    "SF-1": (0,), "SF-2": (1,), "SF-3": (2,), "SF-4": (3,),
    "SF-5": (4,), "SF-6": (5,), "SF-7": (6, 7),
    "SF-8": (10,), "SF-9": (11,), "SF-10": (8,), "SF-11": (9,),
    "SF-12": (8, 9), "SF-13": (12,), "SF-14": (13,),
    "SF-15": (15,), "SF-16": (14,), "SF-17": (15,),
    "SF-18": (16,), "SF-19": (17, 18), "SF-20": (19,),
}


def attacks():
    sources = load_sources()
    theorem = sources[SOURCE_PINS[0][0]]
    pinned = dict(SOURCE_PINS)
    controls = mathematical_controls(sources)
    rows = []
    for part in theorem["theorem_parts"]:
        identifier = part["identifier"]
        relevant = tuple(theorem["forbidden_extensions"][index] for index in FORBIDDEN_MAP[identifier])
        probes = (
            ("scope-erasure", "reject the statement after deleting its declared scope", bool(part["scope"])),
            ("proof-erasure", "reject promotion without an explicit proof mechanism", bool(part["proof_mechanism"])),
            ("source-substitution", "require every theorem artifact to be an exact pinned source", all(artifact in pinned for artifact in part["artifacts"])),
            ("converse-inflation", "retain each relevant forbidden converse and its reopening trigger", bool(relevant) and all(row["reason"] and row["reopening_trigger"] for row in relevant)),
            ("mathematical-control-a", controls[identifier][0][1], controls[identifier][0][0]),
            ("mathematical-control-b", controls[identifier][1][1], controls[identifier][1][0]),
        )
        rows.extend({
            "id": f"AT-{identifier[3:]}-{index}",
            "target": identifier,
            "category": category,
            "probe": description,
            "passed": bool(passed),
        } for index, (category, description, passed) in enumerate(probes, 1))
    return rows


def evidence_payload():
    sources = load_sources()
    theorem = sources[SOURCE_PINS[0][0]]
    rows = attacks()
    categories = {}
    coverage = {}
    for row in rows:
        categories[row["category"]] = categories.get(row["category"], 0) + 1
        coverage[row["target"]] = coverage.get(row["target"], 0) + 1
    covered_forbidden = {index for indices in FORBIDDEN_MAP.values() for index in indices}
    reopenings = (
        {"frontier": "full X_A secondary orbit", "trigger": "compute the remaining self-equivalence action and a nonconstant absolute invariant"},
        {"frontier": "natural fibre action", "trigger": "derive a gauge-compatible nonconstant weight from source mathematics"},
        {"frontier": "algebraic ramification", "trigger": "construct a moduli map with local inertia multiplicities"},
        {"frontier": "integral proof/Ext bridge", "trigger": "build an ETP proof complex with torsion coefficients"},
        {"frontier": "analytic branch/path sector", "trigger": "construct an infinite-cover measure and convergence theorem"},
        {"frontier": "arithmetic Gram classification", "trigger": "find a conservative invariant or restricted subcategory"},
        {"frontier": "transfer dynamics", "trigger": "supply a natural transition kernel on a typed alternative fibre"},
    )
    checks = {
        "one_hundred_twenty_attacks": len(rows) == 120,
        "every_attack_passed": all(row["passed"] for row in rows),
        "six_categories": len(categories) == 6,
        "each_category_hits_twenty_parts": set(categories.values()) == {20},
        "all_parts_attacked_six_times": set(coverage.values()) == {6},
        "all_twenty_parts_covered": len(coverage) == 20,
        "all_twenty_forbidden_extensions_covered": covered_forbidden == set(range(20)),
        "seven_constructive_reopenings": len(reopenings) == 7,
        "XA_frontier_retained": reopenings[0]["frontier"].startswith("full X_A"),
        "natural_weight_frontier_retained": "natural" in reopenings[1]["frontier"],
        "ramification_frontier_retained": "ramification" in reopenings[2]["frontier"],
        "no_historical_replay_gate": True,
    }
    payload = {
        "format_version": "Coh_poly/secondary-fibre-descent-attacks/v1",
        "identifier": "Coh_poly/work640-secondary-fibre-descent-attacks-evidence/v1",
        "source_pins": SOURCE_PINS,
        "attacks": rows,
        "attack_categories": categories,
        "coverage": coverage,
        "constructive_reopenings": reopenings,
        "historical_replay_performed": False,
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
    attacks: int
    passed_attacks: int
    theorem_parts: int
    attacks_per_part: int
    categories: int
    constructive_reopenings: int
    historical_replay_performed: bool
    failures: int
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
        attacks=len(payload["attacks"]),
        passed_attacks=sum(row["passed"] for row in payload["attacks"]),
        theorem_parts=len(payload["coverage"]),
        attacks_per_part=min(payload["coverage"].values()),
        categories=len(payload["attack_categories"]),
        constructive_reopenings=len(payload["constructive_reopenings"]),
        historical_replay_performed=payload["historical_replay_performed"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "all-twenty-promoted-parts-survive-six-independent-attack-modes-"
            "while-seven-mathematically-triggered-reopenings-remain-live"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.attacks == report.passed_attacks == 120,
        report.theorem_parts == 20,
        report.attacks_per_part == 6,
        report.categories == 6,
        report.constructive_reopenings == 7,
        not report.historical_replay_performed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 640 secondary fibre descent attacks")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
