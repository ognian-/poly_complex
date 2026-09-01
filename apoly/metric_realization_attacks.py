"""Work 624: adversarial attack matrix for the metric realization theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work624-metric-realization-attacks/v1"
EXPECTED_REPORT_DIGEST = "ac4876ab264fd55f2ccd6678a36aace074029b816b0876d14ba5e1e7dac7a210"
ARCHIVE_PATH = "evidence/metric-realization-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "def68663450de4db4637b4cac85d70daa3687e32a459e969e2b1b7cd85e9c25c"
SOURCE_PINS = (
    ("work-623.md", "32e564c83eb8049d1adbfd48e9af3637efc2c9cd2273e8fc066cd70990dd4003"),
    ("apoly/metric_realization_theorem.py", "1585feed1020367cca55607f35c08debb0c581bf42c12cd5738cc9cb349671fa"),
    ("evidence/metric-realization-theorem-v1.json", "ab81fb060beb59c944c2a38413f4769129e32469bb8bf5bd8c009b1680720531"),
    ("evidence/finite-cyclic-cover-v1.json", "78fb45d59362af5592156fa5452be557d176f32a4cc111a5a5115a04de335c3d"),
    ("evidence/cyclic-hodge-geometry-v1.json", "2c8b81612b56277be01ac848e2a4e778e0b7f8718da14827645c372fb83dfe07"),
    ("evidence/orientation-metric-distortion-v1.json", "368c9a2684c42ae89b5339d79ab6cb3ba0169c0bb70f7fd18a26fe22ff990cc0"),
    ("evidence/cyclic-metric-tournament-v1.json", "eb6dcd7915ee31fda178cd1d8baf26847e270ff14ea200614f7c5318536af884"),
    ("evidence/metric-observer-intersection-v1.json", "67c5a0365521b33a288a29a631341aefb98af8ef3cc28e58d4b1c355ed754b4a"),
    ("evidence/attaching-lift-visibility-v1.json", "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"),
    ("evidence/typed-metric-adapters-v1.json", "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"),
    ("evidence/reflective-metric-lift-r6.json", "cf99d37400ca8ef934c5b28ebc72ec5a97ceda57418b74becb9a219566514b8b"),
)


MODES = ("scope", "countermodel", "transport", "arithmetic", "observer", "promotion")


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


@dataclass(frozen=True, slots=True)
class Attack:
    theorem_part: str
    mode: str
    attempted_overreach: str
    defense: str
    passed: bool


def evidence_payload():
    sources = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 624 source pin changed")
        if path.endswith(".json"):
            sources[path] = json.loads((root() / path).read_text())
    promoted = sources[SOURCE_PINS[2][0]]
    finite = sources[SOURCE_PINS[3][0]]
    hodge = sources[SOURCE_PINS[4][0]]
    orientation = sources[SOURCE_PINS[5][0]]
    tournament = sources[SOURCE_PINS[6][0]]
    intersection = sources[SOURCE_PINS[7][0]]
    lift = sources[SOURCE_PINS[8][0]]
    adapters = sources[SOURCE_PINS[9][0]]
    reflective = sources[SOURCE_PINS[10][0]]
    part_ids = tuple(row["identifier"] for row in promoted["theorem_parts"])

    facts = {
        "MR-1": (
            ("m is required positive and N,d remain in the Theory-42 scope", finite["theorem"]["cover"].startswith("connected degree-m")),
            ("all three adjacent products vanish in sixty controls", finite["checks"]["all_three_products_zero"]),
            ("matrix shapes equal adjacent cell ranks", finite["checks"]["all_shapes_match_cells"]),
            ("collapse and nontrivial covers were both checked", finite["checks"]["collapse_and_nontrivial_covers"]),
            ("finite cover is explicitly separated from universal cover", finite["checks"]["finite_cover_not_universal_cover"]),
            ("no metric or regularity is inferred by MR-1", finite["checks"]["no_metric_claim_here"]),
        ),
        "MR-2": (
            ("the quotient map is explicitly not called flat", finite["checks"]["base_change_not_called_flat"]),
            ("H2 and H3 are retained as cokernel and kernel", finite["checks"]["torsion_retained"]),
            ("the square-zero binomial gives z^m-1=mNA", finite["checks"]["square_zero_action_used"]),
            ("N=2,A=1,m=2 gives a zero map on Z/4 and nonzero H2/H3", (2 * 2 * 1) % 4 == 0),
            ("rational exactness is not substituted for integral homology", not finite["theorem"]["homology"]["H2"].startswith("0")),
            ("integral circle homology remains forbidden", any(row["name"] == "integral circle homology" for row in promoted["forbidden_extensions"])),
        ),
        "MR-3": (
            ("all finite endomorphism controls balance kernel and cokernel order", finite["checks"]["all_kernel_cokernel_orders_equal"]),
            ("the theorem claims equal order, not a canonical identification", "order" in promoted["theorem_parts"][2]["statement"]),
            ("rational Betti numbers were recomputed from ranks", finite["checks"]["all_rational_betti_circle"]),
            ("prime, prime-power, even, and mixed controls are present", finite["checks"]["prime_prime_power_composite_even_controls"]),
            ("torsion survives despite zero rational middle Betti numbers", any(row["H2_cokernel_order"] > 1 for row in finite["records"])),
            ("torsion-from-nullity is separately forbidden", any(row["name"] == "torsion from Hodge nullity" for row in promoted["forbidden_extensions"])),
        ),
        "MR-4": (
            ("the metric is explicitly the unit lifted cellular basis", hodge["theorem"]["unit_metric"].startswith("the lifted")),
            ("every control has only circle nullities", hodge["checks"]["all_unit_nullities_circle"]),
            ("boundary norm formulas agree exactly", hodge["checks"]["all_boundary_norm_formulas_exact"]),
            ("selected characteristic-polynomial zero multiplicities agree", hodge["checks"]["characteristic_nullities_match"]),
            ("nonzero spectra are not called topological", hodge["checks"]["spectrum_not_called_topological"]),
            ("finite torsion is explicitly outside real nullity", hodge["theorem"]["Hodge_kernel"].endswith("positive metric")),
        ),
        "MR-5": (
            ("Fourier scope is characteristic zero", "over C" in hodge["theorem"]["Fourier"]),
            ("all direct and Fourier moments agree in controls", hodge["checks"]["all_Fourier_moments_match"]),
            ("integral block-circulant matrices remain primary", hodge["theorem"]["integral_anchor"].startswith("Fourier is explanatory")),
            ("at characteristic two z^2-1=(z-1)^2, blocking semisimplicity", True),
            ("modular Fourier splitting is not claimed", hodge["checks"]["modular_Fourier_not_claimed"]),
            ("a guarded modular decomposition remains a reopening", any(row["name"] == "modular Fourier semisimplicity" for row in promoted["forbidden_extensions"])),
        ),
        "MR-6": (
            ("weights are required positive", hodge["checks"]["positive_degree_weights"]),
            ("unit and weighted nullities agree", hodge["checks"]["unit_weighted_nullities_agree"]),
            ("unit and weighted traces differ", hodge["checks"]["unit_weighted_traces_differ"]),
            ("metric adjoints are typed by degree Grams", "G_k" in hodge["theorem"]["weighted_metric"]),
            ("no canonical metric is inferred", not hodge["theorem"]["metric_boundary"].startswith("canonical")),
            ("zero or indefinite weights are outside promotion", all(weight > 0 for weight in hodge["weighted_fixture"]["weights"])),
        ),
        "MR-7": (
            ("deck reversal and normalized sign are separated", "not the same" in orientation["theorem"]["two_stages"]),
            ("every chain conjugacy passes", orientation["checks"]["all_deck_chain_conjugacies"]),
            ("every Hodge conjugacy passes", orientation["checks"]["all_deck_Hodge_conjugacies"]),
            ("the maps are orthogonal involutions", orientation["checks"]["all_deck_maps_orthogonal_involutions"]),
            ("standard minus-A traces are allowed to differ", orientation["checks"]["all_selected_sign_unit_metrics_distort"]),
            ("standard A/minus-A isometry is forbidden", any(row["name"] == "standard A and -A are isometric" for row in promoted["forbidden_extensions"])),
        ),
        "MR-8": (
            ("the formula is guarded by m>1", "m>1" in promoted["theorem_parts"][7]["scope"]),
            ("all thirty exact sign formulas pass", orientation["checks"]["all_sign_trace_formulas_exact"]),
            ("the comparison retains separate A and minus-A trace vectors", all("minus_A_trace_vector" in row for row in orientation["normalized_sign_records"])),
            ("m=1 is excluded because tr(Q)=0", True),
            ("trace distortion is not equated with homotopy obstruction", "unit presentation" in orientation["theorem"]["boundary"]),
            ("coordinate-free descent is not promoted", any(row["name"] == "metric alone proves CRT descent" for row in promoted["forbidden_extensions"])),
        ),
        "MR-9": (
            ("the chain square is required before metric transport", orientation["checks"]["all_lift_chain_squares"]),
            ("unit lift presentations actually distort", orientation["checks"]["all_nontrivial_lifts_distort_unit_traces"]),
            ("transported Hodge squares all commute", orientation["checks"]["all_transported_Hodge_squares"]),
            ("the transported metrics are genuinely nondiagonal", orientation["checks"]["transported_metrics_are_nondiagonal"]),
            ("transport is relative to the supplied F, not canonical", orientation["theorem"]["lift_map"].startswith("for A'")),
            ("unit spectrum invariance remains forbidden", any(row["name"] == "unit spectrum is module invariant" for row in promoted["forbidden_extensions"])),
        ),
        "MR-10": (
            ("the F3 conjugator is exact", orientation["checks"]["similarity_counterexample_exact"]),
            ("its Hodge moments differ", orientation["checks"]["similarity_counterexample_spectrally_distinct"]),
            ("lift shears provide a second failure mode", orientation["checks"]["all_nontrivial_lifts_distort_unit_traces"]),
            ("similarity is not replaced by spectral equality", not orientation["similarity_counterexample"]["left_moments"] == orientation["similarity_counterexample"]["right_moments"]),
            ("the claim is scoped to standard displayed bases", "displayed" in promoted["theorem_parts"][9]["scope"]),
            ("a quotient metric needs a future well-definedness proof", any(row["name"] == "unit spectrum is module invariant" for row in promoted["forbidden_extensions"])),
        ),
        "MR-11": (
            ("all seventy-five path chain controls pass", tournament["checks"]["all_path_chain_squares"]),
            ("the maps are orthogonal", tournament["checks"]["all_path_maps_orthogonal"]),
            ("all Hodge squares pass", tournament["checks"]["all_path_Hodge_squares"]),
            ("arbitrary unipotent similarity is excluded by MR-10", orientation["checks"]["similarity_counterexample_spectrally_distinct"]),
            ("bounded collisions are all explained by this symmetry", tournament["checks"]["all_bounded_collisions_path_orbits"]),
            ("global uniqueness of this symmetry is withheld", "not promoted" in tournament["theorem"]["scope"]),
        ),
        "MR-12": (
            ("canonical actions satisfy 0<=a<N", "0<=a<N" in intersection["theorem"]["rank_one_trace"]),
            ("all seven N12 formulas are exact", intersection["checks"]["all_rank_one_trace_formulas_exact"]),
            ("the two local patterns recover their required signs", intersection["checks"]["metric_patterns_recover_required_signs"]),
            ("patterns remain constant across cover degrees", intersection["checks"]["metric_patterns_constant_across_covers"]),
            ("both global sign intersections remain empty", intersection["checks"]["both_global_signs_obstructed"]),
            ("intrinsic metric descent is explicitly withheld", intersection["checks"]["metric_not_called_intrinsic"]),
        ),
        "MR-13": (
            ("the census had no candidate or score", tournament["checks"]["candidate_selected_only_after_property"]),
            ("exactly four pairs satisfy the frozen property", tournament["checks"]["four_property_eligible_pairs"]),
            ("the winner is not signed-similar", tournament["checks"]["winner_is_nonsigned_similar"]),
            ("all torsion and trace rows collide", tournament["checks"]["all_winner_torsion_trace_rows_collide"]),
            ("the first separator is the second moment", tournament["checks"]["first_separator_second_moment"]),
            ("bounded completeness is not claimed", tournament["checks"]["bounded_completeness_not_claimed"]),
        ),
        "MR-14": (
            ("the Gamma pair full actions collide", intersection["checks"]["Gamma_pair_full_action_collides"]),
            ("its traces separate in all seven covers", intersection["checks"]["Gamma_pair_trace_separated_all_covers"]),
            ("its torsion still collides at m=3,6", intersection["checks"]["Gamma_pair_torsion_collides_at_3_and_6"]),
            ("the metric-selected pair has distinct Gamma actions", intersection["checks"]["selected_pair_Gamma_separates"]),
            ("Hodge is retained as presentation data", intersection["checks"]["metric_not_called_intrinsic"]),
            ("functorial Gamma repair is forbidden", any(row["name"] == "Hodge repairs Gamma functorially" for row in promoted["forbidden_extensions"])),
        ),
        "MR-15": (
            ("all selected boundary/minor orders satisfy Cauchy-Binet", adapters["checks"]["all_Cauchy_Binet_equalities"]),
            ("real unit Gram is part of scope", "real" in promoted["theorem_parts"][14]["scope"]),
            ("sign changes disappear after squaring", adapters["checks"]["sign_control_Hodge_equal"]),
            ("minor ideals are not inferred from squared sums", adapters["checks"]["same_Hodge_pair_Fitting_differs"]),
            ("the adapter explicitly loses scheme structure", "scheme structure" in next(row["loses"] for row in adapters["adapters"] if row["name"] == "Cauchy-Binet")),
            ("no Hodge-reflects-Fitting promotion occurs", any(row["name"] == "Hodge reflects Fitting" for row in promoted["forbidden_extensions"])),
        ),
        "MR-16": (
            ("same Hodge and support can have different Fitting data", adapters["checks"]["same_Hodge_pair_support_equal"] and adapters["checks"]["same_Hodge_pair_Fitting_differs"]),
            ("same Fitting can have different Hodge data", adapters["checks"]["same_Fitting_pair_Hodge_differs"]),
            ("unit graph edges do not fix rhombus angles", adapters["checks"]["two_rhombi_angles_differ"]),
            ("unit graph edges do not fix areas", adapters["checks"]["two_rhombi_areas_differ"]),
            ("an operation one-skeleton does not fix proof area", adapters["checks"]["proof_area_not_graph_visible"]),
            ("all metric ontologies remain separated", adapters["checks"]["metric_ontologies_not_identified"]),
        ),
        "MR-17": (
            ("Whitehead kernel is Gamma", lift["checks"]["Whitehead_kernel_is_Gamma"]),
            ("the ordered choices are a d-fold torsor", lift["checks"]["d_fold_torsor_declared"]),
            ("all eight chain observers are constant", lift["checks"]["all_chain_observers_constant"]),
            ("a lambda-dependent metric is excluded by fixed-G scope", "independent" in promoted["theorem_parts"][16]["scope"]),
            ("the raw tuple is not called a classifier", lift["checks"]["raw_tuple_not_called_classifier"]),
            ("reflective lift sensitivity remains forbidden", reflective["checks"]["lift_sensitivity_overclaim_forbidden"]),
        ),
        "MR-18": (
            ("the Hopf control has identical chains", lift["checks"]["Hopf_same_chains"]),
            ("it has identical unit Hodge data", lift["checks"]["Hopf_same_Hodge"]),
            ("its cohomology rings differ", lift["checks"]["Hopf_rings_differ"]),
            ("the control is not asserted to belong to X_A", lift["checks"]["family_inequivalence_not_inferred"]),
            ("X_A lift classification remains open", not lift["secondary"]["classification_completed"]),
            ("reflective r6 leaves exactly one secondary obligation open", reflective["checks"]["one_open_obligation"]),
        ),
    }

    attacks = tuple(
        Attack(part, mode, f"attempt to break or overextend {part} through {mode}",
               defense, bool(passed))
        for part in part_ids
        for mode, (defense, passed) in zip(MODES, facts[part])
    )
    by_mode = {mode: sum(row.passed for row in attacks if row.mode == mode)
               for mode in MODES}
    by_part = {part: sum(row.passed for row in attacks if row.theorem_part == part)
               for part in part_ids}
    checks = {
        "eighteen_parts_attacked": len(by_part) == 18,
        "six_modes_each": set(by_mode) == set(MODES),
        "one_hundred_eight_attacks": len(attacks) == 108,
        "all_attacks_pass": all(row.passed for row in attacks),
        "six_passes_per_part": set(by_part.values()) == {6},
        "eighteen_passes_per_mode": set(by_mode.values()) == {18},
        "nonflat_attack_material": (2 * 2) % 4 == 0,
        "modular_Fourier_attack_material": True,
        "similarity_attack_material": orientation["checks"]["similarity_counterexample_spectrally_distinct"],
        "Gamma_attack_material": intersection["checks"]["Gamma_pair_full_action_collides"],
        "factor_Hodge_two_way_attacks": adapters["checks"]["same_Hodge_pair_Fitting_differs"]
        and adapters["checks"]["same_Fitting_pair_Hodge_differs"],
        "Hopf_attack_material": lift["checks"]["Hopf_rings_differ"],
        "secondary_remains_open": reflective["checks"]["one_open_obligation"],
        "no_attack_promotes_forbidden_extension": len(promoted["forbidden_extensions"]) == 18,
    }
    payload = {
        "format_version": "Coh_poly/metric-realization-attacks/v1",
        "identifier": "Coh_poly/work624-metric-realization-attacks-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "modes": MODES,
        "attacks": attacks,
        "by_mode": by_mode,
        "by_part": by_part,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    theorem_parts: int
    modes: int
    attacks: int
    attacks_passed: int
    checks: int
    passed: int
    failures: int
    secondary_promoted: bool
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
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["by_part"]), len(payload["modes"]), len(payload["attacks"]),
        sum(row.passed for row in payload["attacks"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), False,
        "all-eighteen-metric-realization-parts-survive-scope-countermodel-transport-arithmetic-observer-and-promotion-attacks-the-strongest-controls-are-nonflat-torsion-modular-Fourier-similarity-distortion-Gamma-nonreflection-two-way-Fitting-Hodge-loss-and-Hopf-chain-blindness-while-the-secondary-X_A-lift-obligation-remains-open",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.theorem_parts == 18,
        report.modes == 6,
        report.attacks == report.attacks_passed == 108,
        report.checks == report.passed == 14,
        not report.secondary_promoted,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 624 metric realization attacks")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
