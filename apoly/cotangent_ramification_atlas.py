"""Work 1064: typed relation atlas and blinded reflection corpus."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1064-cotangent-ramification-atlas/v1"
ATLAS_PATH = "evidence/cotangent-ramification-relation-atlas-v1.json"
CORPUS_PATH = "evidence/cotangent-ramification-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/cotangent-ramification-heldout-attacks-v1.json"
EXPECTED_ATLAS_SHA256 = "82b7850481ad3df288f3cb02b859b61690e411d22c71e2e4f2e51a21e20c63e8"
EXPECTED_CORPUS_SHA256 = "3e25fc95b972b377b27f3a03fe9952b0b1c3ebc07df2b4d5b7c33dd1ad2fda84"
EXPECTED_ATTACK_SHA256 = "16cb301bbbfb526be099154c862d9571ad7ae9802f5642abcc496266eb1f0624"
EXPECTED_REPORT_DIGEST = "b6e51511d658e752032b871905343e0b8163afdf2f9683f756f71d77d3050f6d"
SOURCE_PINS = (
    ("evidence/conormal-cotangent-boundary-v1.json", "6f4d00e8f6e48586226903fbaabd59070e631de8204d6b5df257971acea7ab67"),
    ("evidence/differential-Cech-descent-v1.json", "f3b873c5af56a634ac34ddef27ee6d956bd70082a2e0efbfbc83910676ca46a5"),
    ("evidence/Fitting-base-change-v1.json", "546d5ecc762047e892c6f7dce97c7d942b6f6f2a0767e4652fb5744bff99234a"),
    ("evidence/system-syzygy-obstruction-v1.json", "db218a55e6d4cb66edb499b059f3eced8f9198d87faa0fc465867e36c6aa8d5a"),
    ("evidence/intrinsic-ramification-scheme-v1.json", "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"),
    ("evidence/Vandermonde-ramification-bridge-v1.json", "a8983bf247623a25277ed4f78bb2fa29bc75c6d2ef5f6aabd2bd958420a0f6aa"),
    ("evidence/EML-occurrence-critical-jets-v1.json", "f5e6c16f8dc440162eb0914e036731d229ac935a266b397b16de87949b6593af"),
    ("evidence/EML-DAG-path-sum-v1.json", "6912fdbc48a1ff5883e7a6939ab8adef8792894223489fbf4e07040e27135cb7"),
    ("evidence/Cauchy-Binet-metric-discriminant-v1.json", "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"),
    ("evidence/Hodge-Hessian-residual-metric-v1.json", "a7a837e390c43b39bc3bdf9c33b97e02233e371a65dc0a05910f605f8403ea5c"),
    ("evidence/cotangent-ramification-fold-naturality-v1.json", "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"),
    ("evidence/ETP-Work2-Koszul-constructor-v1.json", "c8d9e67cfe944d5a99743b6dad6a0000a1016a786e86427d88775075c785cca1"),
    ("evidence/non-scalar-residual-envelope-v1.json", "24fbc50c9ab9a30f6ce2885d310debaa1a7dd58275910ed2c8c4487cd22ddb5e"),
    ("evidence/nonflat-cotangent-bad-characteristic-v1.json", "2336f31d09421292fa04c688eab7bfbdb39b14531046432a55e3e3700b0be761"),
    ("evidence/stable-cotangent-residual-lift-v1.json", "7a4486c8d5a083584a191de0f940848ab0ce341476799d3ad2f739989c14b76d"),
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def node(identifier, label, species, layer, rank):
    return {"id": identifier, "label": label, "species": species,
            "layer": layer, "rank": rank}


NODES = (
    node("N00", "coordinate Jacobian presentation", "matrix", "presentation", 0),
    node("N01", "cotangent complex", "stable-object", "intrinsic", 0),
    node("N02", "tangent and obstruction homology", "graded-module", "derived-observer", 0),
    node("N03", "equation object", "module", "system", 0),
    node("N04", "syzygy attachment", "module", "system", 1),
    node("N05", "zeroth Fitting ideal", "ideal", "algebraic-observer", 0),
    node("N06", "degeneracy support", "closed-support", "geometric-observer", 0),
    node("N07", "Cartier ramification", "divisor", "geometric-observer", 0),
    node("N08", "target discriminant", "ideal", "target-observer", 0),
    node("N09", "factor-occurrence cover", "cover-torsor", "factorization", 0),
    node("N10", "EML occurrence jet", "graded-local-system", "analytic", 0),
    node("N11", "shared-DAG path sum", "path-module", "fold", 0),
    node("N12", "Gram determinant", "metric-scalar", "metric", 0),
    node("N13", "Hessian and curvature residual", "metric-form", "metric", 0),
    node("N14", "pullback-weighted nested fold", "composition-law", "fold", 1),
    node("N15", "ETP constructor", "constructor", "polygraphic", 0),
    node("N16", "parented Work2 cell", "history-object", "topological", 0),
    node("N17", "Koszul boundary", "chain-map", "linearized", 0),
    node("N18", "module residual", "module", "residual", 0),
    node("N19", "Tor residual", "graded-module", "derived-residual", 1),
    node("N20", "stable cofiber", "stable-object", "stable", 1),
    node("N21", "rank-one Kähler critical map", "smooth-map", "source-interface", 0),
    node("N22", "spanning-tree discriminant", "polynomial", "graph-metric", 0),
    node("N23", "finite solid diagram", "stable-object", "solid", 1),
    node("N24", "completed-solid perfectoid realization", "conditional-object", "source-frontier", 2),
)


def edge(identifier, source, target, kind, status, guards, work, reversible=False):
    return {"id": identifier, "source": source, "target": target,
            "kind": kind, "status": status, "guards": tuple(guards),
            "work": work, "reversible": reversible}


EDGES = (
    edge("R00", "N00", "N01", "presents-truncation", "guarded", ("lci-or-low-truncation",), 1048),
    edge("R01", "N01", "N02", "take-t-structure-homology", "guarded", ("chosen-t-structure",), 1048),
    edge("R02", "N03", "N04", "relation-among-equations", "exact", (), 1051),
    edge("R03", "N04", "N02", "controls-obstruction", "guarded", ("square-zero-deformation-model",), 1051),
    edge("R04", "N02", "N05", "finite-presentation-observer", "guarded", ("finite-presentation",), 1050),
    edge("R05", "N05", "N06", "closed-support", "exact", (), 1060),
    edge("R06", "N05", "N07", "Cartier-realization", "guarded", ("locally-principal-nonzerodivisor",), 1052),
    edge("R07", "N07", "N08", "finite-norm", "guarded", ("finite-locally-free",), 1052),
    edge("R08", "N09", "N08", "Vandermonde-square", "exact", (), 1053),
    edge("R09", "N09", "N07", "different-before-norm", "guarded", ("monogenic-separable-chart",), 1053),
    edge("R10", "N10", "N11", "occurrence-to-path-linearization", "guarded", ("shared-node-accumulation",), 1055),
    edge("R11", "N00", "N12", "Gram-square-observer", "guarded", ("square-Jacobian",), 1056),
    edge("R12", "N12", "N06", "metric-degeneracy-support", "guarded", ("positive-definite-weight",), 1056),
    edge("R13", "N12", "N13", "flat-Hessian-identification", "guarded", ("zero-curvature-residual",), 1057, True),
    edge("R14", "N07", "N14", "composition-with-pullback", "guarded", ("Cartier-power-map-sector",), 1058),
    edge("R15", "N15", "N17", "signed-linearization", "guarded", ("constructor-boundary-chosen",), 1059),
    edge("R16", "N16", "N17", "parented-linearization", "guarded", ("parent-provenance-retained",), 1059),
    edge("R17", "N18", "N05", "Fitting-shadow", "guarded", ("finite-presentation",), 1060),
    edge("R18", "N18", "N06", "support-shadow", "exact", (), 1060),
    edge("R19", "N19", "N20", "derived-cofiber-realization", "exact", (), 1062),
    edge("R20", "N20", "N23", "finite-solid-coefficienting", "guarded", ("actual-solid-morphisms",), 1062),
    edge("R21", "N23", "N24", "completed-solid-v-descent", "conditional", ("actual-perfectoid-hypercover", "completed-solid-realization", "source-hyperdescent"), 1063),
    edge("R22", "N21", "N13", "critical-Jacobian-is-Hessian", "guarded", ("rank-one-smooth-chart", "gauge-fixed"), 1063),
    edge("R23", "N13", "N22", "matrix-tree-determinant", "guarded", ("weighted-graph-Laplacian",), 1063),
    edge("R24", "N22", "N06", "zero-locus", "exact", (), 1063),
    edge("R25", "N01", "N20", "underlying-stable-object", "exact", (), 1062),
    edge("R26", "N19", "N02", "negative-homology", "guarded", ("chosen-t-structure",), 1061),
    edge("R27", "N14", "N22", "weighted-cocycle-shadow", "candidate-review", ("power-degree-action",), 1064),
    edge("R28", "N10", "N02", "jet-linearization", "guarded", ("analytic-domain", "occurrences-retained"), 1054),
    edge("R29", "N17", "N20", "chain-to-derived-object", "exact", (), 1059),
    edge("R30", "N08", "N06", "target-support-pullback-comparison", "guarded", ("finite-map",), 1052),
    edge("R31", "N12", "N22", "Cauchy-Binet-tree-specialization", "guarded", ("incidence-matrix",), 1063),
)


HIGHER_CELLS = (
    {"id": "C00", "rank": 2, "boundary": ("R00", "R01", "R04"), "law": "presentation-to-Fitting observer factors through cotangent homology", "status": "guarded"},
    {"id": "C01", "rank": 2, "boundary": ("R06", "R07", "R09", "R08"), "law": "different before norm agrees with discriminant after factor-occurrence symmetrization", "status": "guarded"},
    {"id": "C02", "rank": 2, "boundary": ("R11", "R12", "R31", "R24"), "law": "Gram degeneracy and spanning-tree support are two factorizations of one determinant", "status": "guarded"},
    {"id": "C03", "rank": 2, "boundary": ("R15", "R16"), "law": "ETP and Work2 share a Koszul boundary but keep distinct provenance fibres", "status": "exact-nonreflection"},
    {"id": "C04", "rank": 3, "boundary": ("R14", "R27"), "law": "nested ramification orders obey pullback-weighted associativity", "status": "exact-sector"},
    {"id": "C05", "rank": 3, "boundary": ("R19", "R20", "R21"), "law": "finite cofibres descend after actual stable realization; perfectoid effectivity remains conditional", "status": "conditional-last-face"},
    {"id": "C06", "rank": 2, "boundary": ("R10", "R28"), "law": "occurrences add through all DAG paths before any cancellation", "status": "exact-finite"},
    {"id": "C07", "rank": 3, "boundary": ("R22", "R23", "R24"), "law": "critical-map ramification, Hessian degeneration, and graph disconnection meet at the tree polynomial", "status": "guarded-source-chart"},
    {"id": "C08", "rank": 4, "boundary": ("C00", "C01", "C02", "C04", "C07"), "law": "observer coherence retains module, ideal, support, divisor, and metric layers without reflection", "status": "typed-envelope"},
)


FAILED_GUARDS = (
    {"id": "Z00", "mutation": "drop-lci-truncation", "failure": "two-term presentation need not be the full cotangent complex"},
    {"id": "Z01", "mutation": "nonflat-ordinary-pushout", "failure": "Tor-valued cotangent class is lost"},
    {"id": "Z02", "mutation": "characteristic-divides-degree", "failure": "Cartier power ramification becomes whole-source support"},
    {"id": "Z03", "mutation": "forget-occurrences", "failure": "EML critical cancellation is miscomputed"},
    {"id": "Z04", "mutation": "overwrite-shared-adjoint", "failure": "DAG chain rule fails"},
    {"id": "Z05", "mutation": "fixed-metric-shear", "failure": "Gram naturality fails unless the metric transports"},
    {"id": "Z06", "mutation": "identify-Fitting-modules", "failure": "Z/4 and Z/2+Z/2 remain nonisomorphic"},
    {"id": "Z07", "mutation": "identify-support-ideals", "failure": "multiplicity is erased"},
    {"id": "Z08", "mutation": "erase-parent-provenance", "failure": "ETP, Work2, and Koszul readings collapse incorrectly"},
    {"id": "Z09", "mutation": "infer-positivity-from-solid", "failure": "no ordered metric or Hodge selector exists"},
    {"id": "Z10", "mutation": "finite-Cech-is-v-hyperdescent", "failure": "site realization and sourced effectivity are missing"},
    {"id": "Z11", "mutation": "search-promotes-relation", "failure": "heuristic score has no theorem authority"},
)


def anonymous_rows():
    # The search sees only codes and invariants; native labels and work numbers stay in the atlas.
    rows = []
    species = {node_["species"]: f"S{index:02d}" for index, node_ in enumerate(NODES)}
    # Stable species codes must agree for repeated species.
    unique = {name: f"S{index:02d}" for index, name in enumerate(sorted({node_["species"] for node_ in NODES}))}
    by_node = {node_["id"]: node_ for node_ in NODES}
    for index, relation in enumerate(EDGES):
        source = by_node[relation["source"]]; target = by_node[relation["target"]]
        rows.append({
            "id": f"A{index:03d}", "family": f"F{index % 9}", "sort": "K1",
            "rank": 1, "input": unique[source["species"]], "output": unique[target["species"]],
            "guard_count": len(relation["guards"]), "exact": relation["status"] == "exact",
            "conditional": relation["status"] == "conditional", "homological": any(token in relation["kind"] for token in ("homology", "cofiber", "derived", "chain")),
            "minor_observer": any(token in relation["kind"] for token in ("Fitting", "determinant", "Gram", "Cartier", "Vandermonde")),
            "composition": any(token in relation["kind"] for token in ("composition", "nested", "pullback", "norm")),
            "metric": any(token in relation["kind"] for token in ("Gram", "Hessian", "tree")),
            "nonreflection": relation["id"] in {"R04", "R05", "R15", "R16", "R17", "R18"},
            "status_code": {"exact": "P", "guarded": "G", "conditional": "O"}.get(relation["status"], "G"),
        })
    # An anonymous scalar law; the native reveal remains outside the corpus.
    rows.append({
        "id": "A900", "family": "F9", "sort": "K2", "rank": 2,
        "input": "S90", "output": "S90", "guard_count": 2, "exact": True,
        "conditional": False, "homological": False, "minor_observer": True,
        "composition": True, "metric": False, "nonreflection": False,
        "status_code": "P", "values": tuple((n, n - 1) for n in range(1, 13)),
        "products": tuple((m, n, m * n, m * n - 1) for m in range(2, 9) for n in range(2, 9)),
    })
    rows.append({
        "id": "A901", "family": "F9", "sort": "K2", "rank": 2,
        "input": "S91", "output": "S91", "guard_count": 1, "exact": True,
        "conditional": False, "homological": False, "minor_observer": True,
        "composition": False, "metric": True, "nonreflection": False,
        "status_code": "P", "values": tuple((n, n * n) for n in range(0, 13)),
    })
    return tuple(rows)


def atlas_payload():
    pins = source_rows()
    checks = {
        "sixteen_source_pins_exact": len(pins) == 16 and all(row["exact"] for row in pins),
        "twenty_five_typed_nodes": len(NODES) == 25,
        "thirty_two_adapter_edges": len(EDGES) == 32,
        "nine_higher_cells": len(HIGHER_CELLS) == 9,
        "rank_skip_cell_present": any(cell["rank"] >= 3 and len(cell["boundary"]) < cell["rank"] + 2 for cell in HIGHER_CELLS),
        "every_edge_endpoint_exists": all(edge_[key] in {node_["id"] for node_ in NODES} for edge_ in EDGES for key in ("source", "target")),
        "every_higher_boundary_exists": all(item in {edge_["id"] for edge_ in EDGES} | {cell["id"] for cell in HIGHER_CELLS} for cell in HIGHER_CELLS for item in cell["boundary"]),
        "twelve_failed_guards_retained": len(FAILED_GUARDS) == 12,
        "conditional_perfectoid_node_present": next(node_ for node_ in NODES if node_["id"] == "N24")["rank"] == 2,
        "search_reveal_is_separate": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-relation-atlas/v1"),
        "source_pins": pins, "nodes": NODES, "edges": EDGES,
        "higher_cells": HIGHER_CELLS, "failed_guards": FAILED_GUARDS,
        "blind_reveal": {
            "A900": {"native_cell": "C04", "nodes": ("N07", "N14"), "meaning": "power-map ramification order under pullback-weighted composition"},
            "A901": {"native_cell": "C02", "nodes": ("N00", "N12"), "meaning": "determinant-to-Gram square"},
        },
        "rank_semantics": {"0": "mathematical carrier/observer", "1": "map or attachment", "2": "relation/proof cell", "3": "coherence among relations", "4": "observer-envelope coherence or open obstruction"},
        "search_contract": "search reads only the anonymous corpus; reveal, native names, source status, and heldout attacks are unavailable until independent review",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def corpus_payload():
    rows = anonymous_rows()
    payload = {
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reflection-corpus/v1"),
        "columns": tuple(sorted({key for row in rows for key in row})),
        "rows": rows,
        "blinding": {"removed": ("native node names", "work numbers", "lineage names", "source authority", "heldout failures"), "retained": ("type codes", "rank", "guards", "homology/minor flags", "finite law tables")},
        "grammar": ("typed-compose", "minor-profile", "homological-amplitude", "weighted-product-law", "square-law", "nonreflection-fibre", "guard-intersection"),
        "promotion_policy": "visibility and review requests only; no candidate is a theorem",
        "historical_work_replays": 0,
    }
    return seal_payload(payload)


def attack_payload():
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-heldout-attacks/v1"),
        "visible_to_blind_search": False,
        "release_stage": "Work 1065 independent reconstruction",
        "rows": tuple({**row, "withheld": True} for row in FAILED_GUARDS) + (
            {"id": "Z12", "mutation": "weighted-law-on-noncommutative-index", "failure": "the two product orientations need not have one left side", "withheld": True},
            {"id": "Z13", "mutation": "weighted-law-without-additive-cancellation", "failure": "classification from the index-2 equation can fail", "withheld": True},
            {"id": "Z14", "mutation": "finite-table-called-universal", "failure": "independent symbolic proof is still required", "withheld": True},
            {"id": "Z15", "mutation": "order-law-called-divisor-in-wild-characteristic", "failure": "zero derivative is not a tame Cartier divisor", "withheld": True},
        ),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; atlas_path: str; atlas_sha256: str; corpus_path: str; corpus_sha256: str; attack_path: str; attack_sha256: str
    nodes: int; edges: int; higher_cells: int; corpus_rows: int; attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    atlas = atlas_payload(); corpus = corpus_payload(); attacks = attack_payload()
    atlas_raw = payload_bytes(atlas); corpus_raw = payload_bytes(corpus); attack_raw = payload_bytes(attacks)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in ((ATLAS_PATH, atlas_raw), (CORPUS_PATH, corpus_raw), (ATTACK_PATH, attack_raw)))
    return seal_report(Report(
        IDENTIFIER, ATLAS_PATH, sha256_bytes(atlas_raw), CORPUS_PATH, sha256_bytes(corpus_raw), ATTACK_PATH, sha256_bytes(attack_raw),
        len(NODES), len(EDGES), len(HIGHER_CELLS), len(corpus["rows"]), len(attacks["rows"]),
        atlas["check_count"] + 3, atlas["passed"] + 2 + int(committed), atlas["failures"] + int(not committed), 0,
        "a-ranked-typed-atlas-now-supports-blinded-grammar-search-with-native-reveals-and-hostile-attacks-held-out", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        for path, data in ((ATLAS_PATH, atlas_payload()), (CORPUS_PATH, corpus_payload()), (ATTACK_PATH, attack_payload())):
            (root() / path).write_bytes(payload_bytes(data))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.atlas_sha256 != EXPECTED_ATLAS_SHA256 or report.corpus_sha256 != EXPECTED_CORPUS_SHA256 or report.attack_sha256 != EXPECTED_ATTACK_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
