"""Work 932: blinded obstruction corpus and withheld attacks.

This builder reads frozen evidence only.  It converts semantic records into
opaque typed coordinates; lineage names and desired conclusions never enter
the corpus consumed by the blind search.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work932-semantic-comparison-reflection-corpus/v1"
CORPUS_PATH = "evidence/semantic-comparison-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/semantic-comparison-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "910feb3be74ad3fd0054ac4986a587ee59bb029ef9dd3339fb0f6688de7b6f99"
EXPECTED_ATTACK_SHA256 = "4a5182a8a83d7bb8f14327908502409bade50896822a4c4c15d3f8b6cf51e80f"
EXPECTED_REPORT_DIGEST = "f7934d4cbb4e5654a6cb98c769f7eada6455581982fce893dbb46b07373554c0"
SOURCE_PINS = (
    ("evidence/codiscrete-comparison-nerve-v1.json", "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"),
    ("evidence/realized-comparison-homology-v1.json", "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
    ("evidence/factorization-comparison-groupoid-v1.json", "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"),
    ("evidence/eml-branch-comparison-realization-v1.json", "2a597767a5d259945b8f619c9fbbb25a283ac012d568b9e027a6910846a7460c"),
    ("evidence/comparison-refinement-bisimplicial-v1.json", "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
    ("evidence/perfectoid-split-comparison-v1.json", "5278a6a3fbe2eca5e1ddd84af88b3aed8fe9c51d9e655b6510882cd359fa17c1"),
)

GRAMMAR = (
    "MapToFormalEnvelope",
    "TakeCofibre",
    "FindFirstResidualDegree",
    "AdjoinRelativeCell",
    "RetainLoop",
    "ChangeCoefficientProbe",
    "SelectDirectedChart",
    "SelectInvertibleChart",
    "RequestHigherMappingCell",
    "PullBackWitnessMap",
    "RefinePresentation",
    "TotalizeWithKoszulSign",
    "PassToTower",
    "RetainDerivedLimit",
    "RestrictCommonDomain",
    "QuotientObserver",
    "RequestNativeRealization",
    "PreserveAllDerivations",
)


def read(path):
    return json.loads((root() / path).read_text())


def source_receipts():
    rows = []
    for index, (path, expected) in enumerate(SOURCE_PINS, start=1):
        actual = sha256_path(path)
        rows.append(
            {
                "source_id": f"S{index:02d}",
                "expected_sha256": expected,
                "actual_sha256": actual,
                "exact": expected == actual,
                "archive_digest_present": bool(read(path).get("archive_digest")),
            }
        )
    return tuple(rows)


def first_nonzero(signature):
    degrees = (-1, 0, 1, 2)
    return next((degree for degree, value in zip(degrees, signature) if value), None)


def rows():
    result = []
    serial = 0

    def add(family, sort, guard, values):
        nonlocal serial
        serial += 1
        result.append(
            {
                "id": f"Q{serial:03d}",
                "family": family,
                "sort": sort,
                "guard": guard,
                "values": values,
            }
        )

    # A: augmented homology signatures of eight actual comparison categories.
    homology = read(SOURCE_PINS[1][0])
    for category in homology["categories"]:
        panel = next(row for row in category["coefficient_panels"] if row["prime"] == 2)
        signature = (panel["h_minus_one"], *panel["homology_0_through_2"])
        add("A", "augmented-four-degree-signature", "finite-category-prime-two", {
            "objects": category["objects"],
            "arrows": category["morphisms"],
            "signature": signature,
            "first_nonzero": first_nonzero(signature),
            "chain": panel["chain_complex"],
        })

    # B: the three residual terms and their first obstruction degree.
    residual = read(SOURCE_PINS[2][0])
    for panel in tuple(row for row in residual["panels"] if row["prime"] == 3)[:8]:
        add("B", "three-term-residual-packet", "composable-chain-maps", {
            "semantic": panel["semantic_cone_h0_h2"],
            "total": panel["total_cone_h0_h2"],
            "coverage": panel["coverage_cone_h0_h2"],
            "triangle_match": panel["cone_alpha_matches_coverage"],
            "first_nonzero": panel["first_obstruction_degree"],
        })

    # C: horn/ontology coordinates, plus one explicit independent-filler case.
    ontology = read(SOURCE_PINS[3][0])
    for panel in ontology["category_panels"]:
        add("C", "horn-and-homology-packet", "finite-composition-table", {
            "invertible": panel["groupoid"],
            "inner_unique": panel["horns"]["inner_all_unique"],
            "outer_unique": panel["horns"]["outer_all_unique"],
            "homology": panel["mod_two_homology"],
            "chart_code": {"strict-groupoid": 0, "strict-category": 1}.get(panel["selected_chart"], 2),
        })
    patch = ontology["higher_patches"][0]
    add("C", "horn-and-homology-packet", "independent-two-fillers", {
        "invertible": False,
        "inner_unique": False,
        "outer_unique": False,
        "homology": (0, 0, 0),
        "chart_code": 2,
        "parallel_fillers": len(patch["supplied_two_cells"]),
    })

    # D: supplied versus merely equal-endpoint semantic comparison data.
    native = read(SOURCE_PINS[4][0])
    for panel in native["etp_fibres"]:
        hp = panel["homology"][0]
        add("D", "native-realization-packet", "declared-constructor-only", {
            "objects": len(panel["objects"]),
            "supplied": panel["supplied"],
            "positive_arrows": len(panel["nonidentity_arrows"]),
            "homology": hp["homology_0_through_2"],
            "parent_guard": True,
        })
    for panel in native["work2_hdag_panels"]:
        add("D", "native-realization-packet", "common-parent-required", {
            "objects": panel["dimensions"][0],
            "supplied": panel["source_three_event_supplied"],
            "positive_arrows": panel["dimensions"][1],
            "homology": panel["reduced_homology_0_through_3"][:3],
            "parent_guard": not panel["same_formal_shell_without_common_parent_admitted"],
        })

    # E: coefficient-sensitive stabilizer/isotropy packets.
    factors = read(SOURCE_PINS[5][0])
    for panel in factors["action_groupoid_panels"]:
        add("E", "action-comparison-packet", "declared-finite-action", {
            "objects": panel["objects"],
            "stabilizer_order": panel["stabilizer_order"],
            "prime": panel["prime"],
            "homology": panel["homology"]["homology_0_through_2"],
            "invariant_constant": panel["product_invariant"],
            "invertible": panel["valid_action_groupoid"],
        })
    refinement = factors["refinement_category"]
    for prime_panel in refinement["coefficient_panels"][:2]:
        add("E", "action-comparison-packet", "directed-refinement", {
            "objects": len(refinement["objects"]),
            "stabilizer_order": 1,
            "prime": prime_panel["prime"],
            "homology": prime_panel["homology_0_through_2"],
            "invariant_constant": True,
            "invertible": False,
        })

    # F: one witness set under different observers and coefficient probes.
    analytic = read(SOURCE_PINS[6][0])
    for panel in analytic["categorical_panels"]:
        hp = panel["homology"][0]
        add("F", "observer-relative-comparison", "common-domain", {
            "objects": panel["objects"],
            "arrows": panel["arrows"],
            "prime": hp["prime"],
            "homology": hp["homology_0_through_2"],
            "invertible": panel["groupoid"],
        })
    for panel in analytic["categorical_panels"][2:5]:
        hp = next(row for row in panel["homology"] if row["prime"] == 3)
        add("F", "observer-relative-comparison", "changed-coefficient", {
            "objects": panel["objects"],
            "arrows": panel["arrows"],
            "prime": hp["prime"],
            "homology": hp["homology_0_through_2"],
            "invertible": panel["groupoid"],
        })

    # G: naturality, signed totalization, and a deliberately visible sign test.
    refinement_data = read(SOURCE_PINS[7][0])
    nested = refinement_data["nested_totalization"]
    for prime, homology_signature in nested["homology"]:
        add("G", "bifiltered-totalization", "koszul-sign", {
            "prime": prime,
            "dimensions": nested["total_dimensions"],
            "homology": homology_signature,
            "base_change_panels": refinement_data["base_change"]["panels"],
            "all_base_change_commute": refinement_data["base_change"]["all_degrees_commute"],
            "wrong_sign_detected": nested["wrong_sign_detected"],
        })
    for prime in (2, 3, 5, 7, 11):
        add("G", "bifiltered-totalization", "sign-counterfactual", {
            "prime": prime,
            "dimensions": nested["total_dimensions"],
            "homology": (1, 0, 0, 0),
            "base_change_panels": refinement_data["base_change"]["panels"],
            "all_base_change_commute": True,
            "wrong_sign_detected": prime != 2,
        })

    # H: finite-horizon solvability versus a tower residual, and split descent.
    tower = read(SOURCE_PINS[8][0])
    for horizon in (0, 1, 2, 4):
        panel = tower["tail_tower"]["finite_horizon_panels"][horizon]
        add("H", "limit-or-descent-packet", "finite-horizon", {
            "stage": horizon,
            "finite_solved": panel["all_equations_solved"],
            "support": panel["a0_support_size"],
            "limit_residual": 1,
            "source_backed": False,
        })
    split = read(SOURCE_PINS[9][0])
    for panel in split["finite_index_panels"]:
        add("H", "limit-or-descent-packet", "split-cover", {
            "stage": panel["arity"],
            "finite_solved": panel["integral_extra_degeneracy_exact"],
            "support": panel["cech_level_components"][2],
            "limit_residual": panel["total_residual"],
            "source_backed": True,
        })

    return tuple(result)


def attacks():
    names = (
        "acyclic-linearization-called-equivalence-of-categories",
        "coefficient-vanishing-called-absence-of-isotropy",
        "missing-degree-one-repaired-by-adjoining-an-arrow",
        "formal-comparison-address-called-semantic-arrow",
        "split-cover-realization-promoted-to-arbitrary-cover",
        "source-backed-theorem-called-local-proof",
        "finite-stage-solvability-called-zero-derived-limit",
        "wrong-total-sign-accepted-because-characteristic-two",
        "categorical-product-called-semantic-common-refinement",
        "quotient-equality-called-erasure-of-retained-paths",
        "constant-invariant-called-trivial-action-groupoid",
        "homology-signature-alone-selects-directed-or-invertible-chart",
        "formal-shell-admitted-without-common-source-parent",
        "hyperdescent-called-unconditional-Rlim-Tot-commutation",
        "finite-free-solid-object-called-profinite-measure-object",
        "affinoid-identification-used-without-its-source-guard",
        "heuristic-review-request-self-promoted",
        "shortest-derivation-deletes-alternative-proof-paths",
        "zero-coverage-residual-called-zero-semantic-residual-in-general",
        "parallel-two-fillers-forced-into-a-strict-category-nerve",
    )
    return tuple(
        {"id": f"Z{index:03d}", "failure_class": name, "withheld_from_blind_search": True}
        for index, name in enumerate(names, start=1)
    )


def corpus_payload():
    data_rows = rows()
    counts = {family: sum(row["family"] == family for row in data_rows) for family in "ABCDEFGH"}
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-corpus/v1"),
            "anonymous_source_receipts": source_receipts(),
            "blinding": {
                "removed": ("work numbers", "lineage names", "paper nouns", "category names", "desired conclusions", "promotion labels"),
                "retained": ("sorts", "guards", "degrees", "ranks", "maps", "coefficients", "residuals", "exact booleans"),
            },
            "grammar": GRAMMAR,
            "rows": data_rows,
            "family_counts": counts,
            "promotion_policy": "search may emit review requests only",
            "path_policy": "ranking is a view; all candidate derivations remain addressable",
            "historical_work_replays": 0,
        },
        key="corpus_digest",
    )


def attack_payload():
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
            "rows": attacks(),
            "visible_to_blind_search": False,
            "release_stage": "Work 933 independent clean-room reconstruction",
            "historical_work_replays": 0,
        },
        key="attack_digest",
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attack_path: str
    attack_sha256: str
    rows: int
    families: int
    grammar_productions: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    corpus = corpus_payload()
    attack = attack_payload()
    corpus_raw = payload_bytes(corpus)
    attack_raw = payload_bytes(attack)
    committed = not check_committed or (
        (root() / CORPUS_PATH).exists()
        and (root() / CORPUS_PATH).read_bytes() == corpus_raw
        and (root() / ATTACK_PATH).exists()
        and (root() / ATTACK_PATH).read_bytes() == attack_raw
    )
    checks = (
        len(corpus["anonymous_source_receipts"]) == 10,
        all(row["exact"] and row["archive_digest_present"] for row in corpus["anonymous_source_receipts"]),
        len(corpus["rows"]) == 64,
        corpus["family_counts"] == {family: 8 for family in "ABCDEFGH"},
        len(corpus["grammar"]) == 18,
        len({row["id"] for row in corpus["rows"]}) == 64,
        all(row["sort"] and row["guard"] for row in corpus["rows"]),
        all("work" not in json.dumps(row).lower() for row in corpus["rows"]),
        len(attack["rows"]) == 20,
        all(row["withheld_from_blind_search"] for row in attack["rows"]),
        not attack["visible_to_blind_search"],
        corpus["historical_work_replays"] == attack["historical_work_replays"] == 0,
        committed,
    )
    return seal_report(
        Report(
            IDENTIFIER,
            CORPUS_PATH,
            sha256_bytes(corpus_raw),
            ATTACK_PATH,
            sha256_bytes(attack_raw),
            len(corpus["rows"]),
            len(corpus["family_counts"]),
            len(corpus["grammar"]),
            len(attack["rows"]),
            len(checks),
            sum(checks),
            sum(not value for value in checks),
            0,
            "an-anonymous-eight-family-obstruction-corpus-retains-relative-degree-coefficient-and-limit-data-with-twenty-withheld-attacks",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    corpus_raw = payload_bytes(corpus_payload())
    attack_raw = payload_bytes(attack_payload())
    if args.write:
        (root() / CORPUS_PATH).write_bytes(corpus_raw)
        (root() / ATTACK_PATH).write_bytes(attack_raw)
    report = build_report()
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
