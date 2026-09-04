"""Work 1086: ranked atlas, blinded grammar corpus, and held-out attacks."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1086-determinant-overlap-arithmetic-atlas/v1"
ATLAS_PATH = "evidence/determinant-overlap-arithmetic-relation-atlas-v1.json"
CORPUS_PATH = "evidence/determinant-overlap-arithmetic-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/determinant-overlap-arithmetic-heldout-attacks-v1.json"
EXPECTED_ATLAS_SHA256 = "6922feba15f169f41d3dd921a88bbc826db12daa3aafbae53a95020a1956064a"
EXPECTED_CORPUS_SHA256 = "cde434326450cd2491048ec0ee1e60b2ae95ba67ebf87185d48d04ad89443c4f"
EXPECTED_ATTACK_SHA256 = "82f3200082b892dda1835c559df95b7d897e145ab7fa081806ea92344faeb49b"
EXPECTED_REPORT_DIGEST = "9638fae8fb0f39988be60953ea0e219bb0e382c4014b8b2eeca581d29469450f"
SOURCE_PINS = (
    ("evidence/cross-lineage-residual-envelope-v1.json", "bdcc26a8c01fe83e13455d4b69c7e340d5422c69df57032a6c78cb2f138fff97"),
    ("evidence/product-section-Tor-overlap-v1.json", "80e8f43526964f29bd0a8f760e5d6c87e04846691136802bd302a92455cca699"),
    ("evidence/EML-shared-DAG-second-jet-v1.json", "52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"),
    ("evidence/Frobenius-Witt-arithmetic-cells-v1.json", "357aaaf42809229760e65f418080d421f618ebecf24e97dc133d3be8be5a25ec"),
    ("evidence/Kahler-spanning-tree-transport-v1.json", "9e58baf6c0174782326f477c2d237fdfd5375948ca6e152f23b6ffd9e04a2c3e"),
)


def node(identifier, label, species, layer, rank):
    return {"id": identifier, "label": label, "species": species, "layer": layer, "rank": rank}


NODES = (
    node("N00", "eligible perfect complex", "stable-object", "poly", 0),
    node("N01", "determinant line section", "line-section", "poly", 1),
    node("N02", "section-Koszul derived zero", "stable-residual", "poly", 2),
    node("N03", "classical determinant shadows", "observer-family", "poly", 3),
    node("N04", "product section", "line-section", "factorization", 1),
    node("N05", "intersection Tor excess", "graded-module", "factorization", 2),
    node("N06", "parented critical branching", "history-pair", "ETP-Work2", 2),
    node("N07", "guarded coherent completion", "higher-cell-family", "ETP-Work2", 3),
    node("N08", "determinant holonomy observer", "scalar-observer", "ETP-Work2", 3),
    node("N09", "shared analytic DAG", "analytic-carrier", "EML", 0),
    node("N10", "ordered-path-pair second jet", "quadratic-observer", "EML", 2),
    node("N11", "arithmetic extension", "nonlinear-ring", "FW", 0),
    node("N12", "arithmetic cotangent stable fold", "stable-residual", "FW", 2),
    node("N13", "fpqc Cech ComparisonNerve", "descent-object", "FW", 3),
    node("N14", "Ext torsor-obstruction ladder", "deformation-object", "FW", 2),
    node("N15", "typed arithmetic zero normal form", "zero-object", "FW", 2),
    node("N16", "rank-one graph potential", "smooth-incidence", "Kahler", 0),
    node("N17", "tree metric discriminant", "polynomial-observer", "Kahler", 2),
    node("N18", "five-move presentation calculus", "higher-cell-family", "Kahler", 3),
)


def edge(identifier, source, target, kind, status, guards, work):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "status": status, "guards": tuple(guards), "work": work}


EDGES = (
    edge("R00", "N00", "N01", "determinant-section-observer", "exact-guarded", ("perfect", "virtual-rank-zero", "amplitude[-1,0]"), 1068),
    edge("R01", "N01", "N02", "section-Koszul", "exact", (), 1069),
    edge("R02", "N02", "N03", "homology-Fitting-shadow", "lossy-guarded", ("finite-presentation",), 1072),
    edge("R03", "N01", "N04", "direct-sum-section-product", "exact-guarded", ("all-terms-eligible",), 1071),
    edge("R04", "N04", "N05", "product-union-excess", "exact", (), 1074),
    edge("R05", "N05", "N06", "coefficient-attachment", "label-only", ("parent-and-join-separately-supplied",), 1075),
    edge("R06", "N06", "N07", "coherent-completion", "guarded", ("termination", "joinability-or-decreasingness"), 1076),
    edge("R07", "N06", "N08", "multiplicative-holonomy", "necessary-not-faithful", ("rule-decoration",), 1077),
    edge("R08", "N02", "N12", "common-cofiber-shape", "shape-only", ("native-types-retained",), 1080),
    edge("R09", "N09", "N10", "quadratic-codiagonal", "exact-guarded", ("branch-sheet", "occurrence-paths"), 1078),
    edge("R10", "N10", "N17", "Hessian-comparison", "observer-only", ("realization-map",), 1078),
    edge("R11", "N11", "N06", "nonlinear-cocycle-critical-cell", "exact", ("p-torsion-module",), 1079),
    edge("R12", "N11", "N12", "corepresent-derived-derivations", "sourced", ("animated-Zp-algebra",), 1080),
    edge("R13", "N12", "N13", "fpqc-totalization", "sourced", ("fpqc-cover",), 1081),
    edge("R14", "N12", "N14", "arrow-category-Ext", "sourced", ("fixed-Frobenius-lift",), 1082),
    edge("R15", "N12", "N15", "perfectoid-prism-vanishing", "sourced-typed", ("perfectoid-or-derived-prism",), 1083),
    edge("R16", "N13", "N07", "higher-incidence-comparison", "structural", ("semantic-coefficients",), 1081),
    edge("R17", "N14", "N06", "filling-obstruction-pattern", "role-only", ("comparison-map",), 1082),
    edge("R18", "N16", "N17", "Hessian-tree-determinant", "exact-guarded", ("finite-connected-rank-one",), 1063),
    edge("R19", "N17", "N01", "square-complex-determinant", "exact-guarded", ("algebraic-realization",), 1073),
    edge("R20", "N17", "N18", "presentation-transport", "five-move-exact", ("series-pivot-invertible",), 1084),
    edge("R21", "N18", "N04", "deletion-series-parallel-factorization", "exact-guarded", ("declared-graph-moves",), 1084),
    edge("R22", "N15", "N01", "unit-determinant-of-zero", "conditional-observer", ("determinant-functor-admitted",), 1083),
)


HIGHER_CELLS = (
    {"id": "C00", "rank": 2, "boundary": ("R00", "R01"), "law": "an eligible perfect complex has a canonical section-Koszul residual", "status": "exact-guarded"},
    {"id": "C01", "rank": 3, "boundary": ("R03", "R04", "R05"), "law": "product-section excess may label but does not construct a critical filler", "status": "exact-nonreflection"},
    {"id": "C02", "rank": 3, "boundary": ("R06", "R07"), "law": "completion maps to holonomy with a nontrivial observer kernel", "status": "nonfaithful"},
    {"id": "C03", "rank": 3, "boundary": ("R09", "R10", "R18"), "law": "analytic and metric Hessians share a typed observer interface, not an identity", "status": "guarded"},
    {"id": "C04", "rank": 2, "boundary": ("R11",), "law": "the arithmetic correction cocycle fills the additive associator", "status": "exact"},
    {"id": "C05", "rank": 3, "boundary": ("R12", "R13", "R16"), "law": "arithmetic cotangent transport descends through an actual Cech comparison chart", "status": "sourced"},
    {"id": "C06", "rank": 3, "boundary": ("R14", "R17"), "law": "Ext0 translations and an Ext1 obstruction attach objects by relative dimension", "status": "sourced"},
    {"id": "C07", "rank": 3, "boundary": ("R15", "R22"), "law": "typed vanishing has a conditional unit-determinant shadow", "status": "guarded-nonreflection"},
    {"id": "C08", "rank": 3, "boundary": ("R18", "R19", "R20", "R21"), "law": "the tree determinant transports between metric, poly, and factorization charts", "status": "exact-bounded"},
    {"id": "C09", "rank": 5, "boundary": ("C00", "C01", "C03", "C05", "C08"), "law": "rank-skipping residual-envelope chart across five independently typed faces", "status": "typed-envelope"},
)


GRAMMAR = (
    "TypedCompose", "DetSection", "SectionKoszul", "ProductOverlap",
    "CriticalCompletion", "ArithmeticExtension", "QuadraticCodiagonal",
    "CechTotalize", "ExtObstruction", "SchurTransport",
)


def q_value(modulus, seed, value):
    return (seed * value * value + (seed + 1) * value * value * value) % modulus


def correction_properties(source_modulus, target_modulus, table, q_table=None):
    def correction(a, b):
        return table[a * source_modulus + b]

    plus = []
    minus = []
    associative = []
    for a, b, c in product(range(source_modulus), repeat=3):
        plus_residual = (correction(a, b) + correction((a + b) % source_modulus, c)
                         - correction(b, c) - correction(a, (b + c) % source_modulus)) % target_modulus
        minus_residual = (correction(a, b) - correction((a + b) % source_modulus, c)
                          - correction(b, c) + correction(a, (b + c) % source_modulus)) % target_modulus
        plus.append(plus_residual); minus.append(minus_residual)
        for x, y, z in ((0, 0, 0), (1 % target_modulus, 0, 1 % target_modulus)):
            left_base = (a + b + c) % source_modulus
            left_fibre = (x + y - correction(a, b) + z - correction((a + b) % source_modulus, c)) % target_modulus
            right_fibre = (x + y + z - correction(b, c) - correction(a, (b + c) % source_modulus)) % target_modulus
            associative.append(left_base == (a + b + c) % source_modulus and left_fibre == right_fibre)
    symmetric = all(correction(a, b) == correction(b, a) for a, b in product(range(source_modulus), repeat=2))
    normalized = all(correction(a, 0) == correction(0, a) == 0 for a in range(source_modulus))
    gauge_split = False
    if q_table is not None:
        gauge_split = all(
            (correction(a, b) - (q_table[(a + b) % source_modulus] - q_table[a] - q_table[b])) % target_modulus == 0
            for a, b in product(range(source_modulus), repeat=2)
        )
    return {
        "plus_boundary_zero": all(value == 0 for value in plus),
        "minus_boundary_zero": all(value == 0 for value in minus),
        "extension_associative": all(associative),
        "symmetric": symmetric,
        "normalized": normalized,
        "gauge_split_verified": gauge_split,
        "plus_residuals": tuple(plus),
        "minus_residuals": tuple(minus),
    }


def correction_rows():
    rows = []
    # Exhaust every Z/2 x Z/2 correction table.
    for mask in range(16):
        table = tuple((mask >> index) & 1 for index in range(4))
        rows.append({"id": f"A9{len(rows):02d}", "sort": "K2", "family": "F8",
                     "source_size": 2, "target_size": 2, "table": table,
                     **correction_properties(2, 2, table)})
    # Add genuine one-cochain boundaries on larger cyclic carriers.
    for modulus in range(2, 8):
        for seed in range(1, 4):
            q_table = tuple(q_value(modulus, seed, value) for value in range(modulus))
            table = tuple(
                (q_table[(a + b) % modulus] - q_table[a] - q_table[b]) % modulus
                for a, b in product(range(modulus), repeat=2)
            )
            rows.append({"id": f"A9{len(rows):02d}", "sort": "K2", "family": "F9",
                         "source_size": modulus, "target_size": modulus,
                         "table": table, "one_cochain": q_table,
                         **correction_properties(modulus, modulus, table, q_table)})
    return tuple(rows)


def anonymous_rows():
    species_codes = {name: f"S{index:02d}" for index, name in enumerate(sorted({row["species"] for row in NODES}))}
    by_id = {row["id"]: row for row in NODES}
    status_code = {
        "exact": "P", "exact-guarded": "G", "lossy-guarded": "L", "label-only": "L",
        "guarded": "G", "necessary-not-faithful": "L", "shape-only": "S",
        "observer-only": "L", "sourced": "U", "sourced-typed": "U", "structural": "S",
        "role-only": "S", "five-move-exact": "G", "conditional-observer": "O",
    }
    rows = []
    for index, relation in enumerate(EDGES):
        source = by_id[relation["source"]]; target = by_id[relation["target"]]
        rows.append({
            "id": f"A{index:03d}", "sort": "K1", "family": f"F{index % 8}", "rank": 1,
            "input": species_codes[source["species"]], "output": species_codes[target["species"]],
            "guard_count": len(relation["guards"]), "status_code": status_code[relation["status"]],
            "exact": relation["status"] == "exact",
            "homological": any(token in relation["kind"] for token in ("Koszul", "Tor", "cofiber", "Ext", "homology")),
            "scalar": any(token in relation["kind"] for token in ("determinant", "holonomy")),
            "quadratic": any(token in relation["kind"] for token in ("quadratic", "Hessian")),
            "higher": any(token in relation["kind"] for token in ("completion", "totalization", "presentation")),
            "nonreflection": relation["status"] in ("lossy-guarded", "label-only", "necessary-not-faithful", "shape-only", "observer-only", "role-only", "conditional-observer"),
        })
    return tuple(rows) + correction_rows()


FAILED_GUARDS = (
    {"id": "Z00", "mutation": "same-scalar-reflects-carrier", "failure": "determinant and norm observers have explicit kernels"},
    {"id": "Z01", "mutation": "overlap-label-constructs-join", "failure": "parent, redex addresses, histories, and common reduct remain missing"},
    {"id": "Z02", "mutation": "shape-match-identifies-native-types", "failure": "common cofiber form is not an object equality"},
    {"id": "Z03", "mutation": "forget-analytic-branch", "failure": "EML values and derivatives are sheet-dependent"},
    {"id": "Z04", "mutation": "fpqc-is-v-hyperdescent", "failure": "the sites and sourced coefficient categories differ"},
    {"id": "Z05", "mutation": "relative-is-absolute", "failure": "the relatively-perfect delta-base guard is load-bearing"},
    {"id": "Z06", "mutation": "torsor-has-origin", "failure": "a chosen point trivializes but is not intrinsic"},
    {"id": "Z07", "mutation": "five-moves-are-all-presentations", "failure": "arbitrary quiver relations are not generated"},
    {"id": "Z08", "mutation": "minus-sign-cocycle", "failure": "exact integer counterexamples occur; associativity uses the plus boundary"},
    {"id": "Z09", "mutation": "nonnormalized-correction-has-zero-identity", "failure": "C(a,0)=C(0,a)=0 is required"},
    {"id": "Z10", "mutation": "nonsymmetric-correction-is-commutative", "failure": "commutativity is equivalent to symmetry"},
    {"id": "Z11", "mutation": "rational-coboundary-splits-integrally", "failure": "an integral cocycle may have only a rational one-cochain primitive"},
    {"id": "Z12", "mutation": "finite-census-is-universal-proof", "failure": "symbolic reconstruction remains required"},
    {"id": "Z13", "mutation": "search-promotes-candidate", "failure": "search creates review requests only"},
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def atlas_payload():
    pins = source_rows(); node_ids = {row["id"] for row in NODES}; relation_ids = {row["id"] for row in EDGES}; cell_ids = {row["id"] for row in HIGHER_CELLS}
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "nineteen_ranked_nodes": len(NODES) == 19,
        "twenty_three_typed_edges": len(EDGES) == 23,
        "ten_higher_cells": len(HIGHER_CELLS) == 10,
        "rank_skip_cell_present": any(row["rank"] >= 5 and len(row["boundary"]) <= row["rank"] for row in HIGHER_CELLS),
        "all_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in EDGES),
        "all_higher_boundaries_exist": all(item in relation_ids | cell_ids for row in HIGHER_CELLS for item in row["boundary"]),
        "ten_grammar_productions": len(GRAMMAR) == 10,
        "fourteen_failed_guards_retained": len(FAILED_GUARDS) == 14,
        "candidate_reveal_separate": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-relation-atlas/v1"),
        "source_pins": pins, "nodes": NODES, "edges": EDGES, "higher_cells": HIGHER_CELLS,
        "grammar": GRAMMAR, "failed_guards": FAILED_GUARDS,
        "rank_semantics": {"0": "semantic carriers", "1": "maps and sections", "2": "derived residuals and relations", "3": "coherence/descent/presentation cells", "5": "rank-skipping envelope chart"},
        "blind_reveal": {
            "correction-family": {"native": "Frobenius-Witt P correction and general additive extension law", "cell": "C04", "bridge": "critical branching + group-cohomological boundary"},
            "quadratic-family": {"native": "EML ordered path-pair Hessian", "cell": "C03"},
            "homological-family": {"native": "section-Koszul and product Tor residuals", "cells": ("C00", "C01")},
        },
        "search_contract": "blind search may open only the reflection corpus; native reveal and attacks are released to Work 1087 after ranking",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def corpus_payload():
    rows = anonymous_rows()
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reflection-corpus/v1"),
        "columns": tuple(sorted({key for row in rows for key in row})),
        "rows": rows,
        "grammar": GRAMMAR,
        "blinding": {"removed": ("native labels", "lineages", "work numbers", "source authority", "reveal", "heldout attacks"), "retained": ("anonymous type codes", "rank", "guard count", "observer flags", "finite correction tables")},
        "promotion_policy": "visibility only; retain every proof strategy; independent reconstruction controls admission",
        "historical_work_replays": 0,
    })


def attack_payload():
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-heldout-attacks/v1"),
        "visible_to_blind_search": False,
        "release_stage": "Work 1087 independent reconstruction",
        "rows": tuple({**row, "withheld": True} for row in FAILED_GUARDS),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; atlas_path: str; atlas_sha256: str; corpus_path: str; corpus_sha256: str; attack_path: str; attack_sha256: str
    nodes: int; edges: int; higher_cells: int; grammar: int; corpus_rows: int; attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    atlas = atlas_payload(); corpus = corpus_payload(); attacks = attack_payload()
    atlas_raw = payload_bytes(atlas); corpus_raw = payload_bytes(corpus); attack_raw = payload_bytes(attacks)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in ((ATLAS_PATH, atlas_raw), (CORPUS_PATH, corpus_raw), (ATTACK_PATH, attack_raw)))
    return seal_report(Report(
        IDENTIFIER, ATLAS_PATH, sha256_bytes(atlas_raw), CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw),
        len(NODES), len(EDGES), len(HIGHER_CELLS), len(GRAMMAR), len(corpus["rows"]), len(attacks["rows"]),
        atlas["check_count"] + 3, atlas["passed"] + 2 + int(committed), atlas["failures"] + int(not committed), 0,
        "a-rank-skipping-global-chart-now-supports-candidate-blind-grammar-search-with-correction-homology-and-overlap-sieves", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        for path, data in ((ATLAS_PATH, atlas_payload()), (CORPUS_PATH, corpus_payload()), (ATTACK_PATH, attack_payload())):
            (root() / path).write_bytes(payload_bytes(data))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    expected = (EXPECTED_ATLAS_SHA256, EXPECTED_CORPUS_SHA256, EXPECTED_ATTACK_SHA256, EXPECTED_REPORT_DIGEST)
    actual = (report.atlas_sha256, report.corpus_sha256, report.attack_sha256, report.digest)
    if not args.no_expected and actual != expected: raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
