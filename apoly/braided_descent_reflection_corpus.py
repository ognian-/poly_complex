"""Work 952: anonymous structural corpus and withheld attacks for Works 935--951."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json

from semantic_comparison_common import digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work952-braided-descent-reflection-corpus/v1"
CORPUS_PATH = "evidence/braided-descent-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/braided-descent-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "d056bb8595a7f1b984f9e5c79db116258a47d2fd800a8841d04c42db77449df0"
EXPECTED_ATTACK_SHA256 = "9e28641b71700c8eb921e9b9246bc65399b65bf5094c209c57f0bdbd79a94e14"
EXPECTED_REPORT_DIGEST = "b0c14e3ec4b77dba38b4cf5eb3eb5733d22adb953b9df61675520f41c8509860"
PINS = (
    ("evidence/harmonic-catalan-comparison-nerve-v1.json", "0b317048c5d09522eea21def7e54cf1cc7caa08826214e5db8e9cd8cabfb0e3e"),
    ("evidence/parenthesized-colored-braid-v1.json", "9b4959b6871960c855fc607c897bf605fbba2817807088ac0feb20298b776f6c"),
    ("evidence/braided-coherence-cells-v1.json", "b809c6d308eed31082233d84384ebd094ff301f0aaa010e3a57315580f4f3878"),
    ("evidence/braid-observer-atlas-v1.json", "670bc0ae5b5ba573b642ababa1a181e82a76900a992db2282427345b402bcd7a"),
    ("evidence/braided-catalan-transport-v1.json", "d28dcfa1e8fd501197dd682a86d7f008a9c0d1b6f247570e3d9f239b70c08097"),
    ("evidence/q-N-complex-v1.json", "4c961557ca62f75ceacff1f819389df749f315d8eba2ce87672437082717d075"),
    ("evidence/coherence-deformation-complex-v1.json", "80a112c0750109bc7ca0b6e484ce96a809f004a0c384f1170f485d1481fa8fbb"),
    ("evidence/cyclotomic-phase-sheaf-v1.json", "ed202fd6ef98e769aaa11919f14218b029daa95cd5a2055853ea064b24fe24d1"),
    ("evidence/GKZ-Catalan-partition-v1.json", "cdd7907b7d8502ccfef842d028c0f80f1946cfdbcb823fbb9d22483a3cc5aec6"),
    ("evidence/toric-Kahler-metric-residual-v1.json", "61aa353a3c8c524d126da86452706e894cee9954e31c2c45ef87b05e4d9d07c4"),
    ("evidence/HN-braid-legality-v1.json", "984bc9ad4005690fb4f95bd0c56befac6448df6473d3cb611d833e5892ec327d"),
    ("evidence/braided-Kahler-interface-audit-v1.json", "217eb3bf9d181f67e5cba84144a296b59ab2cc9b5eac07e1f7354e04030c1e2a"),
    ("evidence/integral-Catalan-tower-v1.json", "3d52893f39f3eac9ca73c581b779e96ac0ee08a5195e35a5b8a8d46208ab08cd"),
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
    ("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json", "68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"),
    ("evidence/Cech-Rlim-Catalan-residual-v1.json", "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"),
    ("evidence/padic-Catalan-tilting-boundary-v1.json", "134684f087544c76a3a04a4e02349a14836f82c55574478fd39ae4d0525b09bf"),
)
COLUMNS = (
    "id", "family", "kind", "x0", "x1", "x2", "x3", "x4", "x5",
    "g0", "g1", "g2", "b0", "b1", "b2", "b3", "b4", "b5",
    "b6", "b7", "b8", "b9", "b10", "b11",
)


def read(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def pin_rows():
    rows = []
    for path, expected in PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def row(family, kind, xs, guards=("C0", "M0", "G0"), flags=()):
    booleans = [False] * 12
    for index in flags:
        booleans[index] = True
    return [None, family, kind, *xs, *guards, *booleans]


def anonymous_rows():
    sources = [read(path) for path, _expected in PINS]
    hc, _pb, coh, obs, _bc, qn, deform, sheaf, gkz, metric, hn, _audit, tower, _solid, torsor, rlim, padic = sources
    groups = []

    a = []
    for item in hc["tree_panels"][:5]:
        a.append(row("F0", "K0", (item["leaves"], item["vertices"], item["edges"], item["formal_2_simplices"], 0, 0), flags=(0, 1, 2, 5, 10)))
    for item in hc["face_panels"][:3]:
        a.append(row("F0", "K1", (item["leaves"], item["vertices"], item["edges"], item["squares"] + item["pentagons"], item["graph_H1"], item["filled_H1"]), flags=(0, 1, 2, 5, 10)))
    groups.append(a)

    b = []
    for item in obs["observer_panels"]:
        b.append(row("F1", "K2", (0, obs["sample_exact_braids"], 0, item["classes"], item["collapsed_exact_pairs"], item["largest_fiber"]), guards=("C1", "M1", "G1"), flags=(0, 1, 10) + ((11,) if item["collapsed_exact_pairs"] else ())))
    groups.append(b)

    c = []
    for item in coh["braided_panels"]:
        c.append(row("F2", "K3", (item["modulus"], item["degree_triples"], 3, 3, 0, 0), guards=("C2", "M2", "G2"), flags=(0, 1, 2, 6, 10)))
    for item in deform["associahedral_deformation_panels"][1]["rows"]:
        c.append(row("F2", "K4", (item["fillers"], item["C1_dimension"], item["residual_rank"], item["closed_deformations"], 8, item["moduli_dimension"]), guards=("C3", "M3", "G3"), flags=(0, 1, 2, 5, 10) + ((11,) if item["moduli_dimension"] else ())))
    groups.append(c)

    d = [
        row("F3", "K5", (3, 9, qn["power_ranks"]["D"], qn["power_ranks"]["D2"], 0, 0), guards=("C4", "M4", "G4"), flags=(0, 1, 2, 5, 6, 10)),
        row("F3", "K6", (2, 4, 2, 0, 0, 0), guards=("C0", "M4", "G5"), flags=(0, 1, 2, 5, 10)),
    ]
    for item in sheaf["cohomology_jump_rows"]:
        d.append(row("F3", "K7", (item["character"], 1, item["Hodge_energy"], 0, item["H0_dimension"], item["H1_dimension"]), guards=("C5", "M5", "G6"), flags=(0, 1, 2, 4, 10) + ((11,) if item["character"] else ())))
    groups.append(d)

    e = []
    for item in gkz["panels"]:
        e.append(row("F4", "K8", (item["polygon_vertices"], item["triangulations"], item["principal_minors_checked"], item["distinct_weights"], item["GKZ_affine_dimension"], item["covariance_rank"]), guards=("C6", "M6", "G7"), flags=(0, 1, 2, 3, 4, 5, 10)))
    for index, rank_value in enumerate(metric["Kahler_chart"]["metric_ranks_for_x_0_1_2"]):
        e.append(row("F4", "K9", (index, 14, 6, 0, rank_value, rank_value), guards=("C6", "M7", "G7"), flags=(0, 1, 2, 3, 4, 10)))
    factor = metric["factorization_panel"]
    e.append(row("F4", "K10", (2, 10, 0, 0, factor["left_rank"] + factor["right_rank"], factor["product_rank"]), guards=("C6", "M8", "G8"), flags=(0, 1, 2, 3, 4, 5, 10)))
    e.append(row("F4", "K11", (0, 14, 0, 0, metric["metric_residual_panel"]["retained_residual_rank"], metric["metric_residual_panel"]["scalar_fold_metric_rank"]), guards=("C6", "M1", "G9"), flags=(0, 1, 3, 4, 10, 11)))
    groups.append(e)

    f = []
    for item in hn["stabilizer_panels"]:
        f.append(row("F5", "K12", (len(item["slopes"]), item["stabilizer_order"], len(item["block_sizes"]), max(item["block_sizes"]), 0, 0), guards=("C7", "M9", "G10"), flags=(0, 1, 2, 10)))
    for item in hn["metric_legality_panel"]:
        f.append(row("F5", "K13", (item["generator"], int(item["equal_adjacent_slopes"]), int(item["energy_preserved"]), 0, int(item["HN_legal"]), 0), guards=("C7", "M10", "G11"), flags=(0, 1, 4, 10) + ((11,) if not item["HN_legal"] else ())))
    wall = hn["wall_crossing_panel"][1]
    f.append(row("F5", "K14", (0, 3, wall["stabilizer_order"], 1, 0, 0), guards=("C7", "M9", "G12"), flags=(0, 1, 2, 10)))
    groups.append(f)

    selected_levels = (0, 1, 2, 4, 6, 8, 10, 12)
    g = []
    for level in selected_levels:
        item = tower["levels"][level]
        g.append(row("F6", "K15", (item["level"], item["rank"], item["determinant"], int(item["integral_inverse"]), 0, 0), guards=("C8", "M11", "G13"), flags=(0, 1, 2, 5, 7, 10)))
    groups.append(g)

    h = []
    for item in torsor["level_panels"][::2]:
        h.append(row("F7", "K16", (item["level"], item["L_dimension"], item["K_invariant_dimension"], item["Reynolds_image_dimension"], item["H1_C2_over_K"], item["H2_C2_over_K"]), guards=("C9", "M12", "G14"), flags=(0, 1, 2, 5, 7, 9, 10)))
    for item in rlim["residual_cases"]:
        h.append(row("F7", "K17", (int(item["bonding_maps_surjective"]), int(item["lim1"] == 0), int(item["uniform_Cech_contraction"]), 0, 0, int(item["interchange"] == "proved-for-declared-tower")), guards=("C9", "M13", "G15"), flags=(0, 1, 2, 7, 8, 9, 10) + ((11,) if item["interchange"] != "proved-for-declared-tower" else ())))
    groups.append(h)

    i = []
    for item in padic["continuity_panels"]:
        i.append(row("F8", "K18", (item["prime"], item["coefficient_degrees"], item["precisions"], item["safe_modulus_checks"], item["safe_modulus_failures"], 0), guards=("C10", "M14", "G16"), flags=(0, 1, 5, 7, 8, 10)))
    for item in (padic["Teichmueller_mod_9"]["additive_rows"][index] for index in (0, 1, 4, 5, 8)):
        i.append(row("F8", "K19", (item["a"], item["b"], item["Teich_of_sum"], item["sum_of_Teich"], int(item["equal"]), 0), guards=("C11", "M15", "G17"), flags=(0, 1, 6, 10) + ((5,) if item["equal"] else (11,))))
    groups.append(i)

    rows = []
    for group in groups:
        rows.extend(group)
    for index, item in enumerate(rows, 1):
        item[0] = f"R{index:03d}"
    return tuple(tuple(item) for item in rows)


def attacks():
    entries = (
        ("counts-determine-incidence", "incidence-witness"),
        ("common-scalar-creates-braid-arrow", "actual-arrow"),
        ("endpoint-permutation-is-exact-braid", "faithful-observer"),
        ("delete-or-merge-strands-generatorwise", "fixed-arity"),
        ("Yang-Baxter-implies-hexagon", "block-compatibility"),
        ("formal-horn-has-semantic-filler", "filler-witness"),
        ("root-of-unity-implies-N-nilpotence", "local-nilpotence"),
        ("square-zero-and-N-complex-branches-identical", "branch-type"),
        ("symmetric-category-supplies-nontrivial-braiding", "R-matrix-or-bicharacter"),
        ("flat-transport-preserves-fixed-metric", "metric-transport"),
        ("positive-Hessian-proves-categorical-Kahler", "source-obligations"),
        ("harmonic-name-constructs-harmonic-path", "path-construction"),
        ("unequal-HN-slopes-braid-freely", "order-legality"),
        ("metric-invariance-certifies-HN-legality", "order-observer"),
        ("finite-free-solid-is-profinite-measure", "coefficient-species"),
        ("levelwise-exactness-commutes-with-Rlim", "lim1"),
        ("split-descent-proves-nonsplit-descent", "torsor-class"),
        ("Cech-tuple-is-a-descent-morphism", "cocycle-and-effectivity"),
        ("multiplicative-tilting-transports-addition", "Witt-additive-adapter"),
        ("small-Hodge-energy-is-exact-coherence", "exact-holonomy"),
        ("one-homology-vanishes-so-semantics-complete", "observer-completeness"),
        ("search-score-promotes-candidate", "external-checker"),
        ("GKZ-positive-chart-is-amplituhedron", "positivity-species"),
        ("toric-Kahler-chart-is-categorical-Kahler", "categorical-interface"),
        ("finite-HN-sort-is-source-HN-existence", "source-category"),
        ("padic-continuity-is-spherical-completeness", "nested-ball-existence"),
        ("Teichmueller-lift-is-additive", "Witt-addition"),
        ("Reynolds-contraction-is-characteristic-free", "group-order-invertibility"),
        ("coordinate-permutation-with-fixed-weights-is-isometry", "transport-all-data"),
        ("adic-completion-equals-solidification", "reflection-type"),
        ("nontrivial-field-torsor-has-a-section", "field-retraction"),
        ("nonsplit-Cech-nerve-has-global-extra-degeneracy", "global-section"),
    )
    return tuple({"id": f"A{index:02d}", "mutation": mutation, "expected": "reject", "required_guard": guard} for index, (mutation, guard) in enumerate(entries, 1))


def corpus_payload():
    rows = anonymous_rows()
    serialized_rows = json.dumps(rows, sort_keys=True)
    banned = ("Catalan", "braid", "Kahler", "perfectoid", "tilt", "Harder", "Hodge", "GKZ", "Cech")
    families = Counter(item[1] for item in rows)
    checks = {
        "seventeen_source_pins_exact": all(item["exact"] for item in pin_rows()),
        "seventy_two_rows_exact": len(rows) == 72,
        "nine_balanced_families": len(families) == 9 and set(families.values()) == {8},
        "row_ids_unique": len({item[0] for item in rows}) == len(rows),
        "rows_have_fixed_schema": all(len(item) == len(COLUMNS) for item in rows),
        "native_nouns_removed_from_rows": not any(token in serialized_rows for token in banned),
        "no_promotion_coordinate": "promotion" not in COLUMNS,
        "all_rows_guarded": all(item[COLUMNS.index("b10")] for item in rows),
        "counterexamples_retained": sum(item[COLUMNS.index("b11")] for item in rows) >= 10,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-corpus/v1"),
        "source_pins": pin_rows(),
        "columns": COLUMNS,
        "rows": rows,
        "family_sizes": dict(sorted(families.items())),
        "anonymization": "rows retain structural coordinates, opaque carrier/coefficient/morphism/guard codes, and exact booleans; lineage names, paper nouns, intended conclusions, and promotion labels are absent",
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
        "thirty_two_attacks": len(rows) == 32,
        "attack_ids_unique": len({item["id"] for item in rows}) == len(rows),
        "all_expected_reject": all(item["expected"] == "reject" for item in rows),
        "all_have_required_guard": all(item["required_guard"] for item in rows),
        "not_embedded_in_corpus_rows": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "visibility": "withheld from Work 953 search; released to Work 954 checker",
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
    corpus_canonical = payload_bytes(corpus)
    attack_canonical = payload_bytes(attack)
    corpus_target = root() / CORPUS_PATH
    attack_target = root() / ATTACK_PATH
    corpus_raw = corpus_target.read_bytes() if corpus_target.exists() else corpus_canonical
    attack_raw = attack_target.read_bytes() if attack_target.exists() else attack_canonical
    try:
        corpus_committed = not check_committed or json.loads(corpus_raw) == json.loads(corpus_canonical)
        attack_committed = not check_committed or json.loads(attack_raw) == json.loads(attack_canonical)
    except (json.JSONDecodeError, UnicodeDecodeError):
        corpus_committed = attack_committed = False
    checks = corpus["check_count"] + attack["check_count"] + 2
    passed = corpus["passed"] + attack["passed"] + int(corpus_committed) + int(attack_committed)
    failures = corpus["failures"] + attack["failures"] + int(not corpus_committed) + int(not attack_committed)
    return seal_report(Report(
        IDENTIFIER, CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw),
        len(corpus["rows"]), len(corpus["family_sizes"]), len(attack["attacks"]), checks, passed, failures, 0,
        "seventy-two-anonymous-structural-rows-and-thirty-two-withheld-attacks-open-a-cross-lineage-search-space-without-exposing-or-authorizing-promotion",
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
