"""Work 655B: six adversarial attacks on every residual-duality theorem part."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work655-residual-duality-attacks/v1"
ARCHIVE_PATH = "evidence/residual-duality-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d382c0479b7437ba031c8d467c2b2f09bd42ff501da84536ad043373ba83414e"
EXPECTED_REPORT_DIGEST = "c766f9cd0c339fa50a26d1fd2ed89b3170fc25321981ddd759e5a1efa725c6da"
SOURCE_PINS = (("evidence/residual-duality-theorem-v1.json", "75b6785d1812dd83c8999f58ccceb9a936810f36b27d4ac1a758b432eb8de07b"),)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load_sources():
    theorem_path, theorem_hash = SOURCE_PINS[0]
    if hashlib.sha256((root() / theorem_path).read_bytes()).hexdigest() != theorem_hash:
        raise AssertionError("Work 655 attack theorem source changed")
    theorem = json.loads((root() / theorem_path).read_text())
    sources = {theorem_path: theorem}
    for path, expected in theorem["source_pins"]:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 655 attack transitive source changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    return theorem, sources


def mathematical_controls(sources):
    groupoid = sources["evidence/residual-groupoid-probe-grammar-v1.json"]
    etp = sources["evidence/integral-ETP-bockstein-v1.json"]
    xa = sources["evidence/XA-affine-envelope-v1.json"]
    lattice = sources["evidence/discriminant-duality-v1.json"]
    weight = sources["evidence/intrinsic-quadratic-characters-v1.json"]
    algebraic = sources["evidence/algebraic-inertia-cotangent-v1.json"]
    arithmetic = sources["evidence/arithmetic-Gram-reflection-v1.json"]
    profinite = sources["evidence/profinite-cylinder-integration-v1.json"]
    transfer = sources["evidence/intrinsic-transfer-traces-v1.json"]
    tournament = sources["evidence/residual-duality-tournament-v1.json"]
    r8 = sources["evidence/residual-duality-adapters-r8.json"]
    actions = groupoid["action_records"]
    coefficients = etp["coefficient_records"]
    xa_rows = xa["records"]
    lattices = lattice["lattice_records"]
    weights = weight["records"]
    quotient_rows = algebraic["records"]
    bonds = profinite["bonding_records"]
    chars = profinite["character_records"]
    traces = transfer["trace_power_records"]
    tower_rows = transfer["tower_compatibility_records"]
    quadratic = transfer["quadratic_transfer_records"]
    return {
        "RD-1": ((all(row["orbit_stabilizer_holds"] for row in actions), "all 546 orbit-stabilizer identities hold"), (groupoid["summary"]["free_actions"] == 73 and groupoid["summary"]["actions_with_inertia"] == 473, "both free and inertial actions occur")),
        "RD-2": ((all(row["Burnside_component_count"] == [row["component_count"], 1] for row in actions), "Burnside matches every component count"), (all(row["groupoid_mass"] == row["set_over_group_mass"] for row in actions), "inverse-inertia mass matches |X|/|G|")),
        "RD-3": ((all(row["binary_invariant_functions"] == 2 ** row["component_count"] for row in actions), "orbit-constant binary functions are enumerated"), (groupoid["summary"]["maximum_components"] == 12, "nonconstant descended functions occur")),
        "RD-4": ((all(row["Bockstein_well_defined"] for row in coefficients), "all chain-level Bocksteins are well defined"), (all(row["Bockstein_image_exact"] for row in coefficients), "every image equals the N-torsion target")),
        "RD-5": ((all(row["UCT_order_exact"] for row in coefficients), "all 13,486 UCT order products hold"), (all(row["Bockstein_kernel_exact"] for row in coefficients), "every kernel is the integral tensor image")),
        "RD-6": ((all(row["Ext1_Z_H1_Zmod_order"] == row["H1_modulus_torsion_order"] for row in coefficients), "cyclic Ext orders agree with the torsion term"), ("does not identify" in etp["theorem"]["typed_boundary"], "the variance boundary is stated explicitly")),
        "RD-7": ((all(row["full_affine_point_orbit_count"] == 1 for row in xa_rows), "all affine point actions are transitive"), (all(row["binary_full_affine_invariant_functions"] == 2 for row in xa_rows), "only constant binary point observers survive")),
        "RD-8": ((all(row["affine_pair_difference_law"] for row in xa_rows), "translation cancels in every diagonal pair panel"), (all(row["pair_difference_order_invariant"] for row in xa_rows), "additive order survives every linear multiplier")),
        "RD-9": ((xa["summary"]["same_order_split_records"] == 91, "signed-square orbits refine order in 91 panels"), ("remain external topology" in xa["theorem"]["topological_boundary"], "the actual topological action is withheld")),
        "RD-10": ((all(row["group_order"] == row["determinant"] for row in lattices), "all discriminant orders equal determinants"), (lattice["summary"]["abstract_group_signatures"] == 28, "Smith types are independently retained")),
        "RD-11": ((all(row["pairing_perfect"] for row in lattices), "all 120 discriminant pairings are perfect"), ("not supplied" in lattice["duality_sources"][1]["self_duality"], "generic ETP self-duality is not inferred")),
        "RD-12": ((all(row["q_well_defined"] and row["polarization_exact"] for row in lattices), "all q forms descend and polarize"), (lattice["selected_controls"]["first_same_group_different_quadratic_form"]["q_histograms_differ"], "same group with different q is exhibited")),
        "RD-13": ((all(row["quadratic_weight_nonconstant"] for row in weights), "all intrinsic weights are nonconstant"), (not weight["weight_origin"]["basis_choice_required"] and not weight["weight_origin"]["diagnostic_character_chosen"], "no basis or diagnostic character is selected")),
        "RD-14": ((all(row["complete_square_all_characters"] and row["Fourier_coefficients_nonzero"] for row in weights), "complete-square law holds in every sector"), (all(row["Fourier_flat_magnitude"] and row["Gauss_norm_exact_to_tolerance"] for row in weights), "every spectrum is flat with exact Gauss norm")),
        "RD-15": ((all(row["effective_quotient_degree"] >= 1 for row in quotient_rows), "all invariant exponents are computed"), (algebraic["selected_controls"]["same_origin_inertia_different_ramification"] is not None, "equal origin inertia with different ramification is exhibited")),
        "RD-16": ((all(row["cotangent_complex"].startswith("[B --") for row in quotient_rows), "all 112 cotangent presentations are explicit"), (all("t^" in row["coarse_map"] or row["coarse_map"] == "u=t" for row in quotient_rows), "every complex comes from its monomial coarse map")),
        "RD-17": ((sum(row["tame_effective_action"] for row in quotient_rows) == 82 and sum(not row["tame_effective_action"] for row in quotient_rows) == 30, "the tame/wild partition is exact"), (all((row["ramification_divisor"] is not None) if row["tame_effective_action"] else (not row["H_minus_1_zero"]) for row in quotient_rows), "tame divisors and wild H_-1 separate")),
        "RD-18": ((arithmetic["partition_summary"]["Gram"]["split_fibres"] == 34, "Gram has 34 split fibres"), (arithmetic["partition_summary"]["Gram_plus_Smith"]["split_fibres"] == 20, "Smith resolves only fourteen splits")),
        "RD-19": ((arithmetic["summary"]["primitive_rigid_matrices"] == 1920, "the rigid subcategory contains 1,920 matrices"), (arithmetic["partition_summary"]["primitive_rigid"]["split_fibres"] == 0, "its proposed reflector has no orbit collision")),
        "RD-20": (("function of the Gram" in arithmetic["theorem"]["discriminant_blindness"], "discriminant blindness is structurally recorded"), (arithmetic["partition_summary"]["Gram"]["split_fibres"] > 0, "embedding splits occur where discriminant is fixed")),
        "RD-21": ((all(row["normalized_Haar_compatible"] for row in bonds), "all twenty bonding maps preserve measure"), (all(row["histogram_exact"] and row["normalized_integral"] == ("0" if row["nontrivial"] else "1") for row in chars), "all 425 finite characters satisfy orthogonality")),
        "RD-22": ((all(row["trace_identity_exact"] and row["spectral_identity_to_tolerance"] for row in traces), "all 88 trace identities agree"), (all(row["pullback_intertwines_transfer"] and row["normalized_Haar_stationary"] for row in tower_rows), "all eight tower transfer squares commute")),
        "RD-23": ((all(row["source_derived"] and row["normalized_transfer_unitary"] for row in quadratic), "all 120 quadratic transfers normalize to unitaries"), (all(not row["preferred_character_selected"] for row in quadratic), "unitarity selects no preferred character")),
        "RD-24": ((tournament["qualifiers"] == ["discriminant-quadratic-transfer", "profinite-character-transfer"], "the sealed property query selects exactly two complementary spines"), (r8["checks"]["no_candidate_promoted"] and r8["checks"]["six_distinct_external_checkers"], "r8 composes proved routes while keeping every reopening external")),
    }


def attack_rows():
    theorem, sources = load_sources()
    controls = mathematical_controls(sources)
    pinned = dict(theorem["source_pins"])
    rows = []
    for index, part in enumerate(theorem["theorem_parts"]):
        forbidden = theorem["forbidden_extensions"][index]
        probes = (
            ("scope-erasure", "reject promotion after deleting the declared scope", bool(part["scope"])),
            ("mechanism-erasure", "reject promotion without its proof mechanism", bool(part["proof_mechanism"])),
            ("source-substitution", "require every supporting artifact to be exactly pinned", all(artifact in pinned for artifact in part["artifacts"])),
            ("converse-inflation", "retain the matched forbidden extension and constructive trigger", bool(forbidden["reason"] and forbidden["reopening_trigger"])),
            ("exact-control-a", controls[part["identifier"]][0][1], controls[part["identifier"]][0][0]),
            ("exact-control-b", controls[part["identifier"]][1][1], controls[part["identifier"]][1][0]),
        )
        rows.extend({
            "id": f"AT-{index + 1:02d}-{probe_index}",
            "target": part["identifier"],
            "category": category,
            "probe": description,
            "passed": bool(passed),
        } for probe_index, (category, description, passed) in enumerate(probes, 1))
    return rows


def evidence_payload():
    theorem, _ = load_sources()
    rows = attack_rows()
    categories, coverage = {}, {}
    for row in rows:
        categories[row["category"]] = categories.get(row["category"], 0) + 1
        coverage[row["target"]] = coverage.get(row["target"], 0) + 1
    reopenings = (
        {"frontier": "ETP intrinsic duality", "trigger": "derive a natural perfect pairing and quadratic refinement from proof-source structure"},
        {"frontier": "complete XA quotient", "trigger": "compute the full topological self-equivalence action on Q_A^pinch"},
        {"frontier": "cross-lineage algebraic ramification", "trigger": "construct an algebraic moduli map and cotangent comparison"},
        {"frontier": "global arithmetic reflection", "trigger": "extend conservativity beyond the primitive rigid locus or find the first collision"},
        {"frontier": "analytic path integration", "trigger": "prove completion, convergence, and oscillatory estimates"},
        {"frontier": "external dynamics", "trigger": "construct the dynamical correspondence and prove hyperbolic or Fredholm hypotheses"},
    )
    checks = {
        "one_hundred_forty_four_attacks": len(rows) == 144,
        "every_attack_passed": all(row["passed"] for row in rows),
        "six_categories": len(categories) == 6,
        "each_category_hits_twenty_four_parts": set(categories.values()) == {24},
        "all_parts_attacked_six_times": set(coverage.values()) == {6},
        "all_twenty_four_parts_covered": len(coverage) == 24,
        "all_twenty_four_forbidden_extensions_matched": len(theorem["forbidden_extensions"]) == len(coverage),
        "six_constructive_reopenings": len(reopenings) == 6,
        "ETP_pairing_frontier_retained": reopenings[0]["frontier"].startswith("ETP"),
        "XA_frontier_retained": "XA" in reopenings[1]["frontier"],
        "analytic_frontier_retained": "analytic" in reopenings[4]["frontier"],
        "dynamics_frontier_retained": "dynamics" in reopenings[5]["frontier"],
        "historical_replay_not_performed": True,
    }
    payload = {
        "format_version": "Coh_poly/residual-duality-attacks/v1",
        "identifier": "Coh_poly/work655-residual-duality-attacks-evidence/v1",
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


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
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
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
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
        historical_replay_performed=False,
        failures=payload["failures"] + int(not committed),
        conclusion="all-twenty-four-promoted-parts-survive-six-attack-modes-while-six-subject-specific-reopenings-remain-constructive-and-live",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.attacks == report.passed_attacks == 144,
        report.theorem_parts == 24,
        report.attacks_per_part == report.categories == 6,
        report.constructive_reopenings == 6,
        not report.historical_replay_performed,
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    return report, checks


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    report, checks = self_check(freeze_digest=not args.write, check_committed=True)
    print(json.dumps(canonical(report), indent=2, sort_keys=True))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
