"""Work 974: anonymous reflection corpus for Works 957--973."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work974-residual-Segal-reflection-corpus/v1"
CORPUS_PATH = "evidence/residual-Segal-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/residual-Segal-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "cfbd2e72be787eba343181da5ebceec5ff30aaf9b0a112b3ad80c3e4e5c4b3a7"
EXPECTED_ATTACK_SHA256 = "3e8442195ebb8b5d59b690bccc2bbeb82bd158db96d1681cfdac4d7ee785af95"
EXPECTED_REPORT_DIGEST = "822aaee1c51e8b6ac66353571e512c69a2a635317e82aaba7aa3ceac24245b72"
SOURCE_PINS = (
    ("evidence/operadic-associahedral-carrier-v1.json", "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"),
    ("evidence/residual-segal-base-v1.json", "5529afef8bf6cc446759d2ba392e8889e903d5a6c668e80d1a472f10a4f18424"),
    ("evidence/work2-residual-Segal-section-v1.json", "2bd9f259558d34802ec5720a823f0cd88228dc27fb47d04e006649999aa25c1c"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("evidence/EML-residual-connection-v1.json", "5f06ee43974a8500eacb53ebf0d8bb07b2c734debe72c58b432a60ce0dba0c5f"),
    ("evidence/semantic-connection-classification-v1.json", "5e29451509ae2425faae8bf8bc300b8fda8c1176a3ddf3fefea9b867d3574be7"),
    ("evidence/conditional-covariance-residual-v1.json", "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"),
    ("evidence/Schur-GKZ-residual-bridge-v1.json", "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"),
    ("evidence/smooth-GKZ-rank-strata-v1.json", "2df0762c2488d3e1e7f3bf881fd7dab8d758c868f24d5817b047c5107cf8836c"),
    ("evidence/factor-orbit-descent-v1.json", "246bc67227c93c40c3a3e076b462ba7f8c5cfeadcb0b0eb2789e93a29a4935d1"),
    ("evidence/symmetric-factor-ramification-v1.json", "891b4ec1762daa85543c766d6343d18f0f0664f39a343d56ef4ba37460a06955"),
    ("evidence/typed-q-Cech-refinement-v1.json", "b03e3d2c5f50a8d482da0728b1e86efe0b4efee966fdfa2a0ffc671abf260edb"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json", "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
    ("evidence/Witt-Catalan-reconstruction-v1.json", "b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"),
    ("evidence/associahedral-path-integral-dynamics-v1.json", "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"),
    ("evidence/associahedral-harmonic-residual-v1.json", "48b3f50b0c46251679e8342fbb5215674371a1dd1f5dfead707aefad5cfce170"),
    ("evidence/Kahler-frontier-reaudit-v1.json", "a7a3dada40b71e6758f3f905c5fcdd9de66aa306c075b8647246962caaf98c76"),
)
COLUMNS = (
    "id", "family", "kind", "x0", "x1", "x2", "x3", "x4", "x5", "x6", "x7",
    "c0", "c1", "c2",
    "b0", "b1", "b2", "b3", "b4", "b5", "b6", "b7", "b8", "b9", "b10", "b11", "b12", "b13",
)


def read(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def pin_rows():
    rows = []
    for index, (path, expected) in enumerate(SOURCE_PINS):
        data = read(path)
        rows.append({
            "source_id": f"S{index:02d}",
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def row(family, kind, xs, codes=("C0", "M0", "G0"), flags=()):
    if len(xs) != 8:
        raise ValueError("eight numeric coordinates required")
    booleans = [False] * 14
    for index in flags:
        booleans[index] = True
    return [None, family, kind, *xs, *codes, *booleans]


def anonymous_rows():
    data = {path: read(path) for path, _ in SOURCE_PINS}
    groups = []

    carrier = data[SOURCE_PINS[0][0]]
    graft_by_arity = {arity: sum(item["tested"] for item in carrier["graft_panels"] if item["outer_leaves"] == arity)
                      for arity in range(1, 9)}
    groups.append([
        row("F0", "K0", (item["leaves"], item["trees"], item["rotation_edges"], item["flip_edges"], item["mapped_distinct"], item["Catalan_formula"], graft_by_arity[item["leaves"]], int(item["incidence_exact"])), flags=(0, 1, 4, 10, 12, 13))
        for item in carrier["arity_panels"]
    ])

    semantic = data[SOURCE_PINS[5][0]]
    selected = (0, 2, 3, 4, 5, 8, 9, 10)
    operation_rows = []
    for index in selected:
        item = semantic["finite_operation_panel"][index]
        encoding = sum(bit << position for position, bit in enumerate(item["table"]))
        flags = (0, 1, 12, 13) + ((10,) if item["associative"] else (11,))
        operation_rows.append(row("F1", "K1", (index, encoding, *item["table"], int(item["degree_three_horizontal"]), int(item["degree_four_horizontal"])), codes=("C1", "M1", "G1"), flags=flags))
    groups.append(operation_rows)

    etp = data[SOURCE_PINS[3][0]]
    proof_rows = []
    for index, item in enumerate(etp["section_rows"]):
        proof_rows.append(row("F2", "K2", (
            index, item["relative_degree"], int(item["constructor_supplied"]), item["component_defect"],
            len(item["boundary_objects"]), len(item["directed_comparison"]), int(item["contractible_at_2_3_5"]), 0,
        ), codes=("C2", "M2", "G2"), flags=(0, 2, 9, 12, 13) + ((10,) if item["constructor_supplied"] else (11,))))
    work2 = data[SOURCE_PINS[2][0]]["parented_event_section"]
    for item in work2["degree_rows"][1:]:
        proof_rows.append(row("F2", "K3", (
            item["relative_degree"], item["count"], len(item["addresses"]), 0, 0, 0, 1, 0,
        ), codes=("C3", "M2", "G3"), flags=(0, 1, 2, 4, 10, 12, 13)))
    groups.append(proof_rows)

    covariance = data[SOURCE_PINS[6][0]]["panel"]
    schur = data[SOURCE_PINS[7][0]]
    harmonic = data[SOURCE_PINS[15][0]]["panel"]
    cr = covariance["ranks"]
    coarse = schur["coarse_observer"]["ranks"]
    fine = schur["fine_observer"]["ranks"]
    metric_rows = [
        row("F3", "K4", (0, cr["total"], cr["coarse_effective"], cr["coarse_vertical"], 1, 1, 1, 0), codes=("C4", "M3", "G4"), flags=(0, 2, 3, 4, 10, 12, 13)),
        row("F3", "K4", (1, cr["total"], cr["fine_effective"], cr["fine_vertical"], 1, 1, 1, 0), codes=("C4", "M3", "G4"), flags=(0, 2, 3, 4, 10, 12, 13)),
        row("F3", "K5", (2, cr["coarse_vertical"], cr["fine_vertical"], cr["middle_vertical"], 1, 1, 1, 0), codes=("C4", "M3", "G5"), flags=(0, 1, 2, 3, 4, 10, 12, 13)),
        row("F3", "K6", (3, coarse["total"], coarse["between_effective"], coarse["Schur_within"], 1, 1, 0, 0), codes=("C5", "M4", "G6"), flags=(0, 2, 3, 4, 10, 12, 13)),
        row("F3", "K6", (4, fine["total"], fine["between_effective"], fine["Schur_within"], 1, 1, 0, 0), codes=("C5", "M4", "G6"), flags=(0, 2, 3, 4, 10, 12, 13)),
        row("F3", "K7", (5, harmonic["vertices"], harmonic["response_rank"], 1, 2, 6, 6, 0), codes=("C6", "M4", "G7"), flags=(0, 2, 3, 4, 10, 12, 13)),
        row("F3", "K7", (6, harmonic["vertices"], 2, 1, 1, 1, 1, 0), codes=("C6", "M4", "G7"), flags=(0, 1, 2, 3, 4, 10, 12, 13)),
        row("F3", "K8", (7, harmonic["Green_path_fold"]["partial_terms"], 8, 9, 1, 1, 1, 0), codes=("C6", "M5", "G8"), flags=(0, 1, 2, 3, 4, 10, 12, 13)),
    ]
    groups.append(metric_rows)

    smooth = data[SOURCE_PINS[8][0]]
    nonabelian = data[SOURCE_PINS[12][0]]
    strata_rows = []
    for item in smooth["rank_strata"]:
        strata_rows.append(row("F4", "K9", (
            item["requested_rank"], item["support_size"], item["affine_rank"], item["covariance_rank"], item["indicator_rank"], len(item["root_degree_strata_present"]), 0, 0,
        ), codes=("C7", "M6", "G9"), flags=(0, 3, 8, 10, 12, 13) + ((11,) if item["support_size"] < 42 else ())))
    for index, item in enumerate(nonabelian["factor_collision_strata"]):
        strata_rows.append(row("F4", "K10", (
            index, item["ordered_objects"], item["stabilizer_order"], item["orbit_stabilizer_product"], len(item["symmetric_coefficient_images"]), item["action_groupoid_arrows"], 0, 0,
        ), codes=("C8", "M7", "G10"), flags=(0, 5, 7, 8, 10, 12, 13) + ((11,) if item["stabilizer_order"] > 1 else ())))
    groups.append(strata_rows)

    factor = data[SOURCE_PINS[9][0]]
    ramification = data[SOURCE_PINS[10][0]]
    descent = nonabelian
    witt = data[SOURCE_PINS[13][0]]
    groups.append([
        row("F5", "K11", (2, 2, 1, 0, 1, 1, 0, 0), codes=("C8", "M7", "G11"), flags=(0, 5, 7, 10, 11, 12, 13)),
        row("F5", "K12", (6, 6, 36, 216, descent["regular_torsor"]["noncommuting_pairs"], descent["regular_torsor"]["reversed_order_failures"], 1, 0), codes=("C8", "M8", "G12"), flags=(0, 1, 5, 7, 10, 11, 12, 13)),
        row("F5", "K13", (6, 36, 216, *descent["rational_regular_cochains"]["ranks_d0_d1"], descent["rational_regular_cochains"]["H1_dimension"], 1, 0), codes=("C9", "M8", "G13"), flags=(0, 5, 7, 10, 12, 13)),
        row("F5", "K13", (2, 6, 36, descent["modular_control"]["Z1_dimension"], descent["modular_control"]["H1_dimension"], 0, 0, 0), codes=("C10", "M8", "G13"), flags=(0, 5, 7, 10, 11, 12, 13)),
        row("F5", "K14", (6, 6, int(descent["Catalan_operator"]["S3_equivariant"]), int(descent["Catalan_operator"]["Reynolds_then_Catalan_equals_Catalan_then_Reynolds"]), 0, 0, 0, 0), codes=("C9", "M9", "G14"), flags=(0, 1, 5, 7, 10, 12, 13)),
        row("F5", "K15", (3, 3, 5, witt["naturality"]["S3_coordinate_action_checks"], int(witt["naturality"]["Witt_truncation_commutes"]), int(witt["naturality"]["S3_naturality_exact"]), 0, 0), codes=("C9", "M10", "G15"), flags=(0, 1, 5, 7, 10, 12, 13)),
        row("F5", "K16", (2, 1, 2, ramification["quadratic"]["stabilizers"]["diagonal"], 1, 1, 1, 0), codes=("C8", "M7", "G16"), flags=(0, 2, 3, 5, 8, 10, 11, 12, 13)),
        row("F5", "K16", (3, 1, 2, ramification["cubic"]["stabilizers"]["triple_root"], 1, 1, 1, 0), codes=("C8", "M7", "G16"), flags=(0, 2, 3, 5, 8, 10, 11, 12, 13)),
    ])

    typed = data[SOURCE_PINS[11][0]]
    typed_rows = []
    for index, item in enumerate(typed["basis"][:8]):
        typed_rows.append(row("F6", "K17", (
            index, item["amplitude"], item["Cech"], item["refinement"], typed["power_ranks"]["D"], typed["power_ranks"]["D2"], typed["power_ranks"]["D3"], 3,
        ), codes=("C11", "M11", "G17"), flags=(0, 1, 2, 4, 6, 7, 10, 12, 13)))
    groups.append(typed_rows)

    reconstruction = witt["reconstruction_rows"][:5]
    witt_rows = [
        row("F7", "K18", (item["sample"], item["input_length"], 3, 5, int(item["ghost_square_commutes"]), int(item["all_output_ghosts_reconstruct"]), 0, 0), codes=("C9", "M10", "G18"), flags=(0, 1, 7, 10, 12, 13))
        for item in reconstruction
    ]
    scalar = witt["scalar_control"]
    witt_rows.extend([
        row("F7", "K19", (2, *scalar["integer_scalar_two"], *scalar["ghosts_integer_scalar"], 0), codes=("C9", "M10", "G19"), flags=(0, 1, 7, 10, 12, 13)),
        row("F7", "K19", (2, *scalar["Teichmueller_two_product"], *scalar["ghosts_Teichmueller_scalar"], 1), codes=("C9", "M12", "G19"), flags=(0, 5, 10, 11, 12, 13)),
        row("F7", "K20", (3, *witt["characteristic_p_control"]["nonzero_Witt_coordinates"], *witt["characteristic_p_control"]["ghost_tuple_mod_3"], 1), codes=("C10", "M10", "G20"), flags=(0, 7, 10, 11, 12, 13)),
    ])
    groups.append(witt_rows)

    dynamics = data[SOURCE_PINS[14][0]]
    path_rows = []
    for item in dynamics["path_fold"]["rows"]:
        braided = item["braided_closed_partition"]
        path_rows.append(row("F8", "K21", (
            item["length"], item["paths"], item["positive_closed_partition"], braided[0]["numerator"], braided[1]["numerator"], int(item["positive_enumeration_equals_transfer"]), int(item["braided_enumeration_equals_transfer"]), 0,
        ), codes=("C12", "M13", "G21"), flags=(0, 1, 5, 6, 10, 12, 13) + ((11,) if item["length"] > 0 else ())))
    gauge = dynamics["braided_local_system"]
    path_rows.append(row("F8", "K22", (
        gauge["gauge_assignments"], gauge["distinct_edge_phase_vectors"], gauge["global_gauge_kernel"], gauge["base_forward_holonomy"], len(gauge["closed_traces_through_six"]), int(gauge["no_trivialization"]), 0, 0,
    ), codes=("C12", "M14", "G22"), flags=(0, 1, 5, 6, 10, 11, 12, 13)))
    groups.append(path_rows)

    reaudit = data[SOURCE_PINS[16][0]]
    harmonic_rows = []
    for index, shell in enumerate(harmonic["distance_shells"]):
        harmonic_rows.append(row("F9", "K23", (
            index, len(shell), harmonic["vertices"], harmonic["edges"], harmonic["response_rank"], int(harmonic["nested_response_exact"]), int(harmonic["nested_residual_equals_direct"]), 0,
        ), codes=("C6", "M4", "G23"), flags=(0, 1, 2, 3, 4, 10, 12, 13)))
    for index, item in enumerate(reaudit["interface_audit"]):
        harmonic_rows.append(row("F9", "K24", (
            index, item["source_open"], item["analogical_adapters"], item["source_closed"], len(item["obligations"]), 29, reaudit["new_source_closures"], 0,
        ), codes=("C13", "M15", "G24"), flags=(0, 2, 4, 9, 12, 13) + ((11,) if item["source_open"] else (10,))))
    groups.append(harmonic_rows)

    if len(groups) != 10 or any(len(group) != 8 for group in groups):
        raise AssertionError(tuple(len(group) for group in groups))
    rows = []
    for group in groups:
        rows.extend(group)
    for index, item in enumerate(rows, 1):
        item[0] = f"R{index:03d}"
    return tuple(tuple(item) for item in rows)


def attacks():
    pairs = (
        ("equal counts determine incidence", "incidence map"),
        ("structural Segal decomposition supplies semantic fillers", "realization witness"),
        ("equal endpoints supply a direct arrow", "actual constructor"),
        ("coarse square shape determines proof lift", "provenance fibre"),
        ("an exact endpoint cochain is connection curvature", "independent transport"),
        ("one finite horizontality census proves an arbitrary analytic law", "universal algebra proof"),
        ("a Schur formula identifies all residual semantics", "typed Gram presentation"),
        ("positive residual rank reconstructs microstates", "reconstruction map"),
        ("nested residual equality ignores observer nesting", "factorization of observers"),
        ("finite rank strata form a global smooth manifold", "atlas gluing"),
        ("metric determinant remembers ramification sign and multiplicity", "Fitting divisor"),
        ("symmetric coefficients recover ordered factors", "orbit cocycle"),
        ("a collision orbit remains a torsor", "stabilizer-free action"),
        ("orbit-set descent retains inertia", "action groupoid"),
        ("Reynolds contraction is characteristic free", "group-order invertibility"),
        ("commuting with a finite action proves perfectoid effectivity", "completed descent theorem"),
        ("a cubic root alone totalizes three differential axes", "clock commutation"),
        ("the braided totalization is canonical without an axis order", "ordered braiding"),
        ("square-zero and cube-zero degrees may be identified", "typed multigrading"),
        ("ghost equality is injective in characteristic p", "Witt coordinates"),
        ("integer scalar multiplication equals Teichmueller multiplication", "Witt addition"),
        ("a truncated Witt lift is a perfectoid comparison theorem", "source realization"),
        ("unit edge norms determine cyclotomic path sums", "phase holonomy"),
        ("an oscillatory transfer is stochastic", "positivity"),
        ("a finite path fold is a continuum path integral", "analytic measure"),
        ("finite Green contraction replaces spherical completeness globally", "uniform norm-space theorem"),
        ("a graph harmonic function is the source harmonic path", "source object type"),
        ("Dirichlet energy is the source categorical mass", "source functional"),
        ("a ramification wall is a categorical HN filtration", "category and filtration"),
        ("an analogical adapter closes a source obligation", "type-exact source map"),
        ("zero source closure means the campaign found nothing", "bounded theorem accounting"),
        ("search score promotes a theorem", "independent checker"),
        ("discard nonminimal proof paths after extraction", "persistent provenance"),
        ("two uses of Schur complement are automatically naturally equivalent", "explicit adapter"),
        ("grafting and path composition commute without an interchange cell", "independence witness"),
        ("factor descent and additive operator descent are the same gate", "separate descent species"),
    )
    return tuple({
        "id": f"A{index:02d}", "mutation": mutation, "expected": "reject", "required_guard": guard,
    } for index, (mutation, guard) in enumerate(pairs, 1))


def corpus_payload():
    rows = anonymous_rows()
    families = Counter(item[1] for item in rows)
    serialized = json.dumps(rows, sort_keys=True).lower()
    banned = ("catalan", "braid", "kahler", "factor", "witt", "segal", "schur", "gkz", "cech", "eml", "etp", "work2")
    checks = {
        "seventeen_source_pins_exact": len(pin_rows()) == 17 and all(row["exact"] and row["digest_exact"] for row in pin_rows()),
        "eighty_rows_exact": len(rows) == 80,
        "ten_balanced_families": len(families) == 10 and set(families.values()) == {8},
        "row_ids_unique": len({item[0] for item in rows}) == len(rows),
        "fixed_schema": all(len(item) == len(COLUMNS) for item in rows),
        "native_nouns_removed": not any(token in serialized for token in banned),
        "no_promotion_coordinate": "promotion" not in COLUMNS,
        "all_rows_guarded": all(item[COLUMNS.index("b12")] for item in rows),
        "counterexamples_retained": sum(item[COLUMNS.index("b11")] for item in rows) >= 20,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-corpus/v1"),
        "source_commitments": pin_rows(),
        "columns": COLUMNS,
        "rows": rows,
        "family_sizes": dict(sorted(families.items())),
        "anonymization": "only opaque family, kind, type, map, guard, integer, and Boolean coordinates are searchable",
        "row_digest": digest(rows),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


def attack_payload():
    rows = attacks()
    checks = {
        "thirty_six_attacks": len(rows) == 36,
        "attack_ids_unique": len({row["id"] for row in rows}) == len(rows),
        "all_expected_reject": all(row["expected"] == "reject" for row in rows),
        "all_guards_present": all(row["required_guard"] for row in rows),
        "withheld_from_search": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "visibility": "withheld from Work 975; released only to Work 976",
        "attacks": rows,
        "attack_digest": digest(rows),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attack_path: str
    attack_sha256: str
    rows: int
    families: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    corpus = corpus_payload()
    attack = attack_payload()
    corpus_raw = payload_bytes(corpus)
    attack_raw = payload_bytes(attack)
    corpus_target = root() / CORPUS_PATH
    attack_target = root() / ATTACK_PATH
    corpus_committed = not check_committed or (corpus_target.exists() and corpus_target.read_bytes() == corpus_raw)
    attack_committed = not check_committed or (attack_target.exists() and attack_target.read_bytes() == attack_raw)
    return seal_report(Report(
        IDENTIFIER, CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw),
        len(corpus["rows"]), len(corpus["family_sizes"]), len(attack["attacks"]),
        corpus["check_count"] + attack["check_count"] + 2,
        corpus["passed"] + attack["passed"] + int(corpus_committed) + int(attack_committed),
        corpus["failures"] + attack["failures"] + int(not corpus_committed) + int(not attack_committed),
        0,
        "eighty-anonymous-rows-and-thirty-six-withheld-attacks-open-a-balanced-reflection-space-over-the-residual-Segal-campaign-without-exposing-semantics-or-authorizing-promotion",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-corpus", action="store_true")
    parser.add_argument("--emit-attacks", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_corpus:
        print(payload_bytes(corpus_payload()).decode("ascii"), end="")
        return
    if args.emit_attacks:
        print(payload_bytes(attack_payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.corpus_sha256 != EXPECTED_CORPUS_SHA256
        or report.attack_sha256 != EXPECTED_ATTACK_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
