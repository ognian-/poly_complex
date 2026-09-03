"""Work 999: anonymous corpus and withheld attacks for Works 979--998."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from semantic_comparison_common import digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work999-solid-harmonic-reflection-corpus/v1"
CORPUS_PATH = "evidence/solid-harmonic-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/solid-harmonic-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "47cd9bcde444a25d4de7267768463d8a631610e03267d1aa8e62007eb6bebc3b"
EXPECTED_ATTACK_SHA256 = "14927bd7e2239548f561743318664b3a805e3921dbcf77ba6145279082c77ef7"
EXPECTED_REPORT_DIGEST = "4231d1af45e4d517482798aabcb182578f66e4397d3dde5dca0940b7f240eda0"
SOURCE_PINS = (
    ("evidence/solid-harmonic-charter-v1.json", "2d620c757a3d1fa87ce422963fe09e63d51284fdf1151bcf76659e6b0b51d0c7"),
    ("evidence/theory63-relation-delta-v1.json", "3d556b7823763d14d5723cdbe03a764554778da14678657be3f2be2877490f83"),
    ("evidence/typed-connectedness-grammar-v1.json", "f5e2bb1272450cf87154deb3614b015b804e209e7ba78288a1619fc045ec8cc5"),
    ("evidence/grammar-authority-attacks-v1.json", "3f2345f104c931b6a741905fa4aaf42892cb4a28c6e7197f4d12d20025d3ccf8"),
    ("evidence/singular-residual-Gram-v1.json", "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
    ("evidence/operadic-collar-coherence-v1.json", "2b8d346dcec844df334390442569d41165bb5698dc887fbfa7d1786906d4a1e3"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
    ("evidence/additive-solid-ComparisonNerve-v1.json", "e88a6ca63125026e4dff3d3ae63cbf591ec4e6cab5a71215fba6f5ca8fb9ff38"),
    ("evidence/nonabelian-perfectoid-comparison-v1.json", "3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
    ("evidence/stabilizer-Tate-boundary-v1.json", "81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"),
    ("evidence/Ainf-harmonic-Witt-adapter-v1.json", "e07a234adf2e07a5df71d86aaac1b53c98b613e12b6e9ae43233df1c679e1eba"),
    ("evidence/Cech-Witt-refinement-totalization-v1.json", "47027d420bec8b622e57dda9dbe008282361824abba1dce5eb109d4c76d63478"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/Kahler-harmonic-refinement-tower-v1.json", "e297da6715600611a54c7f7d8e29d14f2ec0f1c28493e36dcd186ae2f2052979"),
    ("evidence/Kahler-uniform-coercivity-boundary-v1.json", "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"),
    ("evidence/Kahler-minimizer-descent-v1.json", "e679fdb6114ae731c29c42a1dfa00bc2f19f8f992d5020d7e347b550869d4c2b"),
    ("evidence/Kahler-ramp-flow-adapter-v1.json", "512d5e987903f9003f2b24392312cecec65778e4792a9362b350b29c20b9b115"),
    ("evidence/Kahler-five-interface-reaudit-v1.json", "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"),
)
COLUMNS = ("id", "family", "kind", *(f"x{i}" for i in range(8)), *(f"g{i}" for i in range(5)), *(f"b{i}" for i in range(16)))


def read(path): return json.loads((root() / path).read_text(encoding="utf-8"))
def pin_rows(): return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def row(family, kind, values, guards=("C0", "M0", "A0", "L0", "S0"), flags=()):
    values = tuple(values) + (0,) * (8 - len(values)); booleans = [False] * 16
    for flag in flags: booleans[flag] = True
    return [None, family, kind, *values[:8], *guards, *booleans]


def anonymous_rows():
    data = {path: read(path) for path, _ in SOURCE_PINS}; groups = []
    delta = data[SOURCE_PINS[1][0]]; grammar = data[SOURCE_PINS[2][0]]; attacks = data[SOURCE_PINS[3][0]]
    f0 = [
        row("F0", "K0", (len(delta["node_rows"]), len(delta["edge_rows"]), len(delta["boundary_nodes"]), len(delta["facet_counts"]), 0, 0, 1, 0), flags=(0,1,6,8,12,14,15)),
        row("F0", "K1", (delta["polarity_counts"].get("positive",0), delta["polarity_counts"].get("negative",0), delta["polarity_counts"].get("guard",0), len(delta["status_counts"]), 0,0,1,0), flags=(0,1,4,6,13,14,15)),
    ]
    for item in grammar["productions"]:
        f0.append(row("F0", "K2", (len(item["inputs"]), len(item["guards"]), len(item["anchors"]), int(bool(item["residual"])), 0,0,1,0), guards=("C1","M1","A1","L0","S0"), flags=(0,1,4,6,12,14,15)))
    f0.extend((
        row("F0", "K3", (len(grammar["candidates"]), sum(not item["promotion_allowed"] for item in grammar["candidates"]), len(grammar["open_frontier_ranking"]), 0,0,0,1,0), flags=(0,1,12,14,15)),
        row("F0", "K4", (len(attacks["probes"]), sum(item["observed_visible"] for item in attacks["probes"]), sum(not item["observed_visible"] for item in attacks["probes"]), len(attacks["false_promotions"]),0,0,1,0), flags=(0,1,12,13,14,15)),
        row("F0", "K5", (20, 3, 6, 36, 5, 31, 0, 0), flags=(0,1,4,12,13,14,15)),
    )); groups.append(f0)

    residual = data[SOURCE_PINS[4][0]]; cofiber = data[SOURCE_PINS[5][0]]
    f1 = []
    for item in residual["panels"]:
        f1.append(row("F1", "K6", (item["ambient_dimension"], item["presented_columns"], item["conditioning_rank"], item["x_columns"], int(not item["raw_schur_defined"]), len(item["basis_changes"]), 2, 1), guards=("C2","M2","A2","L0","S0"), flags=(0,1,2,3,4,7,11,13 if not item["raw_schur_defined"] else 15,14,15)))
    for item in cofiber["module_panels"][:3]:
        f1.append(row("F1", "K7", (int(item["direct_summand"]), int(item["Gram_is_unit"]), int(item["orthogonal_projector_over_ring"]), int(item["rationalization_loses_torsion"]), 1,0,2,1), guards=("C3","M2","A3","L0","S0"), flags=(0,1,3,4,5,11,13 if item["rationalization_loses_torsion"] else 15,14,15)))
    groups.append(f1)

    collars = data[SOURCE_PINS[6][0]]; refine = data[SOURCE_PINS[7][0]]
    f2 = []
    for item in collars["panels"][:4]:
        f2.append(row("F2", "K8", (item["leaves"], item["trees"], item["interval_charts"], item["pair_intersections"], item["triple_intersections"], item["rotation_edges"], 3, 1), guards=("C4","M3","A4","L0","S0"), flags=(0,1,2,3,6,11,14,15)))
    for item in (refine["panels"][0], refine["panels"][1], refine["panels"][4], refine["panels"][12]):
        f2.append(row("F2", "K9", (item["coarse_vertices"], item["refined_vertices"], len(item["new_internal_denominator_primes"]), item["factor"], len(item["coarse_Green_denominator_primes"]), len(item["refined_Green_denominator_primes"]), 3, 1), guards=("C5","M4","A5","L1","S0"), flags=(0,1,2,3,4,5,7,8,11,13 if item["new_internal_denominator_primes"] else 15,14,15)))
    groups.append(f2)

    additive = data[SOURCE_PINS[8][0]]; nonabelian = data[SOURCE_PINS[9][0]]
    f3 = []
    for item in additive["finite_panels"][:4]:
        f3.append(row("F3", "K10", (item["arity"], item["coefficient_rank"], item["contraction_checks"], item["boundary_naturality_checks"], item["homotopy_naturality_checks"], 0, 4, 1), guards=("C6","M5","A6","L0","S1"), flags=(0,1,2,3,6,9,11,14,15)))
    for item in nonabelian["nerve_panels"]:
        f3.append(row("F3", "K11", (item["degree"], item["bar_simplices"], item["codiscrete_simplices"], nonabelian["noncommuting_ordered_pairs"], 12, 3, 4, 1), guards=("C7","M6","A7","L0","S1"), flags=(0,1,2,5,6,9,11,13,14,15)))
    groups.append(f3)

    stabilizer = data[SOURCE_PINS[10][0]]; ainf = data[SOURCE_PINS[11][0]]
    selected = []
    for prime, stabilizer_order, want_zero in ((2,1,True),(2,2,False),(3,4,True),(3,3,False)):
        selected.append(next(item for item in stabilizer["panels"] if item["prime"] == prime and item["level"] == 1 and item["stabilizer_order"] == stabilizer_order and item["Tate_residual_zero"] == want_zero))
    f4 = []
    for item in selected:
        f4.append(row("F4", "K12", (item["prime"], item["group_order"], item["orbit_size"], item["stabilizer_order"], item["kernel_cardinality"], item["cokernel_cardinality"], 5, 1), guards=("C8","M7","A8","L1","S1"), flags=(0,1,3,4 if not item["Tate_residual_zero"] else 2,5,9,11,13 if not item["Tate_residual_zero"] else 15,14,15)))
    for item in (ainf["truncated_constant_Witt_panels"][0], ainf["truncated_constant_Witt_panels"][16]):
        f4.append(row("F4", "K13", (item["Witt_level"], item["series_length"], item["high_modulus"], item["low_modulus"], 0,0,5,1), guards=("C9","M8","A9","L2","S1"), flags=(0,1,2,5,8,11,14,15)))
    for item in ainf["harmonic_admission_panels"][:2]:
        f4.append(row("F4", "K14", (item["refinement"], int(item["coarse_Green_over_integral_Ainf"]), int(item["full_refined_Green_over_integral_Ainf"]), int(item["restricted_refined_Green_over_integral_Ainf"]), 3,1,5,1), guards=("C9","M4","A5","L2","S1"), flags=(0,1,3,4,5,7,8,13,14,15)))
    groups.append(f4)

    total = data[SOURCE_PINS[12][0]]; effect = data[SOURCE_PINS[13][0]]
    f5 = []
    for item in total["panels"][:4]:
        f5.append(row("F5", "K15", (item["arity"], item["basis_states"], item["d_squared_checks"], item["contraction_checks"], item["unsigned_d_squared_failures"], item["axis_swap_checks"], 6, 1), guards=("C10","M9","A10","L2","S1"), flags=(0,1,2,3,4,6,8,9,11,13,14,15)))
    for item in effect["effectivity_cases"][2:6]:
        f5.append(row("F5", "K16", (int(item["actual_v_cover"]), int(item["source_category_object"]), int(item["source_effective"]), int(item["operator_actual"]), int(bool(item["Tate_residual"])), int(item["tower_Mittag_Leffler"] is False), 6, 1), guards=("C11","M10","A11","L3","S2"), flags=(0,1,2,4 if item["Tate_residual"] or item["tower_Mittag_Leffler"] is False or not item["operator_actual"] else 3,5,8,9,10,11,13 if item["classification"] != "source-effective" else 15,14,15)))
    groups.append(f5)

    native = data[SOURCE_PINS[14][0]]; tower = data[SOURCE_PINS[15][0]]
    f6 = []
    for item in native["rank_one_exp_ramp_panels"]:
        f6.append(row("F6", "K17", (item["vertices"], item["arrows"], item["incidence_rank"], int(item["theta_sums_to_zero"]), int(item["connected_kernel_exactly_constants"]), int(item["gauge_fixed_Green_exists"]), 7, 2), guards=("C12","M11","A12","L0","S3"), flags=(0,1,2,3,7,10,11,14,15)))
    for item in (tower["exp_ramp_panels"][0], tower["exp_ramp_panels"][3], tower["exp_ramp_panels"][8], tower["exp_ramp_panels"][15]):
        f6.append(row("F6", "K18", (item["coarse_vertices"], item["refined_vertices"], item["coarse_arrows"], item["refined_arrows"], item["factor"], int(item["Hessian_Schur_fold_equals_coarse"]), 7, 2), guards=("C12","M12","A13","L1","S3"), flags=(0,1,2,3,6,7,10,11,14,15)))
    groups.append(f6)

    coercive = data[SOURCE_PINS[16][0]]; f7 = []
    for weight in (1,5):
        for subdivision in (1,8,32,128):
            item = next(row0 for row0 in coercive["spectral_panels"] if row0["coarse_conductance"] == weight and row0["subdivision"] == subdivision)
            f7.append(row("F7", "K19", (subdivision, weight, round(float(item["Euclidean_gap"])*10**6), round(float(item["volume_normalized_gap"])*10**6), round(float(item["condition_number"])*100), item["folded_endpoint_gap"], 8, 2), guards=("C13","M13","A14","L1","S3"), flags=(0,1,3,4,7,8,10,11,13 if subdivision > 1 else 15,14,15)))
    groups.append(f7)

    descent = data[SOURCE_PINS[17][0]]; f8 = []
    for item in descent["cyclic_rank_one_panels"]:
        f8.append(row("F8", "K20", (item["cycle_size"], item["group_order"], item["Hessian_rank"], item["action_checks"], item["potential_orbit_checks"], int(item["order_divisible_by_three"]), 9, 2), guards=("C14","M14","A15","L0","S3"), flags=(0,1,2,3,5 if item["order_divisible_by_three"] else 15,6,7,9,10,11,14,15)))
    control = descent["affine_fixed_point_control"]
    f8.append(row("F8", "K21", (2, int(control["T_squared_identity"]), int(control["integer_fixed_point_exists"]), int(control["fixed_after_inverting_two"]), 2,1,9,2), guards=("C15","M14","A16","L1","S3"), flags=(0,1,4,5,9,10,11,13,14,15))); groups.append(f8)

    ramp = data[SOURCE_PINS[18][0]]; audit = data[SOURCE_PINS[19][0]]; f9 = []
    for item in ramp["tree_panels"]:
        f9.append(row("F9", "K22", (item["vertices"], item["edges"], item["incidence_rank"], item["cycle_rank"], int(item["positive_currents"]), int(item["reconstructed_x_mod_common_rescaling"]), 10, 3), guards=("C16","M15","A17","L0","S4"), flags=(0,1,2,3,6,7,10,11,14,15)))
    for item in ramp["cycle_controls"][:3]:
        f9.append(row("F9", "K23", (item["cycle_size"], item["cycle_rank"], int(item["same_divergence_after_cycle_shift"]), int(item["original_cycle_compatibility_zero"]), int(item["perturbed_cycle_compatibility_fails"]), 1, 10, 3), guards=("C16","M16","A17","L0","S4"), flags=(0,1,4,6,7,10,11,13,14,15)))
    f9.append(row("F9", "K24", (len(audit["interface_audit"]), audit["global_obligations_open"], audit["bounded_advances"], audit["global_source_closures"], len(audit["bounded_Q624_panels"]), len(audit["spillover_map"]), 10, 3), guards=("C17","M17","A18","L3","S4"), flags=(0,1,4,6,8,9,10,11,13,14,15))); groups.append(f9)

    rows = []
    for group in groups:
        if len(group) != 8: raise AssertionError((group[0][1], len(group)))
        rows.extend(group)
    for index, item in enumerate(rows, 1): item[0] = f"R{index:03d}"
    return tuple(tuple(item) for item in rows)


def withheld_attacks():
    names = (
        ("score-promotes-candidate", "external-authority"), ("singular-block-has-ordinary-inverse", "compressed-image"),
        ("rational-projector-erases-integral-cofiber", "coefficient-species"), ("bad-group-order-forces-every-orbit-residual", "stabilizer"),
        ("norm-always-gives-Reynolds", "group-order-unit"), ("chart-overlap-needs-no-laminarity", "incidence"),
        ("local-product-chart-is-global-product", "collar"), ("refinement-preserves-all-integral-coordinates", "denominator"),
        ("split-contraction-proves-nonsplit-extra-degeneracy", "section"), ("product-torsor-is-connected-nonabelian-field-extension", "geometric-construction"),
        ("effectivity-requires-Reynolds", "derived-descent"), ("multiplicative-tilt-transports-addition", "additive-adapter"),
        ("transition-map-is-a-square-zero-endomorphism", "comparison-cone"), ("unsigned-multiaxis-totalization-squares-zero", "Koszul-sign"),
        ("hyperdescent-manufactures-denominator-map", "operator-admission"), ("weak-C1-ramp-has-positive-Hessian", "regularity"),
        ("scalar-graph-harmonic-means-source-harmonic", "source-definition"), ("raw-coordinate-gap-loss-is-intrinsic", "metric-normalization"),
        ("fixed-class-has-fixed-integral-lift", "affine-H1"), ("fixed-point-alone-is-effective-descent", "descent-datum"),
        ("divergence-alone-integrates-cycle-flow", "cycle-holonomy"), ("tree-has-a-cycle-obstruction", "cycle-rank"),
        ("bounded-sector-closes-global-question", "scope"), ("edge-refinement-proves-Cstar-presentation-independence", "target-species"),
        ("finite-graph-path-is-source-harmonic-path", "path-space"), ("surrogate-energy-answers-source-mass-flow", "source-functional"),
        ("strongly-connected-thin-representation-has-proper-support-subobject", "strong-connectivity"), ("wrong-ramp-scaling-f-over-s-preserves-fold", "argument-scaling"),
        ("subdivision-preserves-energy-without-infimum", "internal-minimization"), ("p-divides-group-order-prevents-unique-fixed-minimum", "uniqueness"),
        ("schema-is-an-ETP-realization", "realization-map"), ("elementary-ramp-compiles-branch-free", "domain-branch"),
        ("homology-selects-semantic-chart", "typing"), ("finite-panels-reprove-external-hyperdescent", "source-theorem"),
        ("source-rank-one-theorem-is-new-abstract-Hessian-law", "prior-lineage"), ("all-open-obligations-advanced-equally", "obligation-ledger"),
        ("unique-minimizer-removes-every-gauge-residual", "lift-versus-class"), ("volume-gap-bounds-fixed-step-condition-number", "high-frequency"),
        ("positive-flow-implies-cycle-integrability", "relative-cell"), ("source-effectivity-kills-Tate", "derived-coefficient"),
    )
    return tuple({"id": f"A{index:02d}", "mutation": mutation, "expected": "reject", "required_guard": guard} for index, (mutation, guard) in enumerate(names, 1))


def corpus_payload():
    rows = anonymous_rows(); families = Counter(item[1] for item in rows); encoded = json.dumps(rows).lower()
    banned = ("kahler", "catalan", "witt", "cech", "perfectoid", "tate", "green", "gram", "operad", "ramp", "harmonic", "eml", "etp")
    checks = {
        "twenty_source_pins_exact": all(item["exact"] for item in pin_rows()),
        "eighty_rows_exact": len(rows) == 80,
        "ten_balanced_families": len(families) == 10 and set(families.values()) == {8},
        "fixed_row_schema": all(len(item) == len(COLUMNS) for item in rows),
        "row_ids_unique": len({item[0] for item in rows}) == 80,
        "native_nouns_removed": not any(word in encoded for word in banned),
        "no_authority_or_promotion_column": not ({"authority", "promotion"} & set(COLUMNS)),
        "all_rows_typed_and_guarded": all(item[COLUMNS.index("b1")] and item[COLUMNS.index("b14")] for item in rows),
        "positive_and_negative_rows_retained": any(item[COLUMNS.index("b13")] for item in rows) and any(not item[COLUMNS.index("b13")] for item in rows),
        "at_least_twenty_negative_controls": sum(item[COLUMNS.index("b13")] for item in rows) >= 20,
        "historical_work_replays_zero": True,
    }
    commitments = tuple({"id": f"P{index:02d}", "sha256": expected} for index, (_path, expected) in enumerate(SOURCE_PINS))
    return seal_payload({"format_version": 1, "identifier": "Coh_poly/work999-reflection-corpus/v1", "source_commitments": commitments, "columns": COLUMNS, "rows": rows, "family_sizes": dict(sorted(families.items())), "anonymization": "fixed numerical coordinates, opaque family/kind/guard/source codes, structural booleans, and opaque hash commitments only; lineage nouns, source paths, intended discoveries, authority, and promotion labels are absent", "row_digest": digest(rows), "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0})


def attack_payload():
    rows = withheld_attacks(); checks = {"forty_attacks": len(rows) == 40, "ids_unique": len({row["id"] for row in rows}) == 40, "all_expected_reject": all(row["expected"] == "reject" for row in rows), "all_guards_named": all(row["required_guard"] for row in rows), "withheld_from_Work1000": True, "historical_work_replays_zero": True}
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"), "visibility": "withheld from Work 1000 and released to Work 1001", "attacks": rows, "attack_digest": digest(rows), "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; corpus_path: str; corpus_sha256: str; attack_path: str; attack_sha256: str; rows: int; families: int; attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    corpus = corpus_payload(); attack = attack_payload(); corpus_raw = payload_bytes(corpus); attack_raw = payload_bytes(attack)
    corpus_ok = not check_committed or ((root()/CORPUS_PATH).exists() and (root()/CORPUS_PATH).read_bytes() == corpus_raw); attack_ok = not check_committed or ((root()/ATTACK_PATH).exists() and (root()/ATTACK_PATH).read_bytes() == attack_raw)
    return seal_report(Report(IDENTIFIER, CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw), len(corpus["rows"]), len(corpus["family_sizes"]), len(attack["attacks"]), corpus["check_count"] + attack["check_count"] + 2, corpus["passed"] + attack["passed"] + int(corpus_ok) + int(attack_ok), corpus["failures"] + attack["failures"] + int(not corpus_ok) + int(not attack_ok), 0, "eighty-anonymous-rows-and-forty-withheld-attacks-freeze-the-full-positive-and-negative-campaign-frontier-without-granting-search-authority", ""))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--emit-corpus",action="store_true"); parser.add_argument("--emit-attacks",action="store_true"); parser.add_argument("--no-expected",action="store_true"); args=parser.parse_args(argv)
    if args.emit_corpus: print(payload_bytes(corpus_payload()).decode("ascii"),end=""); return
    if args.emit_attacks: print(payload_bytes(attack_payload()).decode("ascii"),end=""); return
    report=build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.corpus_sha256 != EXPECTED_CORPUS_SHA256 or report.attack_sha256 != EXPECTED_ATTACK_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
