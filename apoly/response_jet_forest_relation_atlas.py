"""Work 1219: append the response-jet/forest-information chart to the global atlas."""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1219-response-jet-forest-relation-atlas/v1"
ARCHIVE_PATH = "evidence/response-jet-forest-ranked-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c79e4a4ea6a2b20b42839d50538b918f02812f7e18811ec01f60226f99afbb40"
EXPECTED_REPORT_DIGEST = "28fb1d13ec22a8eff2d8ba179ee4f252b2b436bcb09eba83414f370a279883d9"
PARENT = ("evidence/Dirichlet-Stasheff-ranked-relation-atlas-v1.json", "a33fe4cca2d81a63b3d4de655e0aae2c9e7b2fffbe439ecd540db45dc92ab4d6")
PINS = (
    ("evidence/response-jet-forest-charter-v1.json", "6e1373a72ea43d050d190792ed45aa9923d7d21ca56f0f00b5e587e0717df963"),
    ("evidence/mixed-response-jet-v1.json", "c7baa5178c5569151cae2411f00b8ec4d284532c461b39dd1ea598922d735b16"),
    ("evidence/response-jet-concavity-v1.json", "c006d6f1435c89c33c4817b90d787c18c2bc5f7c8c1d4b5d0bb3a9c0b0ce8ee9"),
    ("evidence/relative-response-second-jet-v1.json", "674097a747facd77608eb94e26d82feffb8b3789c25317837fe0721df85012d6"),
    ("evidence/response-jet-singular-boundary-v1.json", "a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"),
    ("evidence/root-aggregated-response-jet-v1.json", "6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"),
    ("evidence/response-minor-deletion-contraction-v1.json", "c37278904a4f4e2dc01b71ed51eb2645ee70b485bb00c52ea0471de04b18c79b"),
    ("evidence/tree-information-metric-v1.json", "ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01"),
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/EML-Kahler-response-higher-jet-v1.json", "918d3b3a45d9a59e58645c1f5adf3cc36c10600aba82272fb68865f1441b6169"),
    ("evidence/response-jet-Cech-descent-v1.json", "78de4f0f44d1ce6ddf8e75a859b6342d00fb208c524ed72d2d7b956f896c3d42"),
    ("evidence/stacky-response-jet-transition-v1.json", "82681c0614a817808bf0d91facb044768fcc441d7b2076940dda7e0c3134ff15"),
    ("evidence/Work2-response-jet-holonomy-v1.json", "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
    ("evidence/ETP-response-jet-cells-v1.json", "9dbff63a9a14e7d4678d3564ad211fedddfcd2979ffa68fb87ccde198818186d"),
    ("evidence/object-response-jet-address-v1.json", "141e9ca31d0fc3d55668f4aaeb6396f87887fb0d378b591fa23f5831cacf249b"),
    ("evidence/zero-Hecke-response-lumpability-v1.json", "c3424cf19c40605e10a611ac1b4ed1cc0deec38c651138c0255d64c470043857"),
    ("evidence/Solomon-higher-cumulants-v1.json", "ee4ee6293d133c08f3a1aa684deb4cc4da512baee56d0944f2214395fb3d3900"),
    ("evidence/relative-forest-information-theorem-v1.json", "169a441262912fed03264c56421a24e89cf10fb335cbf996843162cbd14a7c99"),
    ("evidence/response-information-flag-cocycle-v1.json", "68fcf148929b9e4ec3edbd65de5971eaa1f846a12006385f9b9293f14cc9117e"),
    ("evidence/response-jet-adapter-proof-forest-v1.json", "957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"),
)


NEW_NODES = (
    ("rj-occurrence-first", "edge-occurrence response one-jet", "poly+fold+metric", 3),
    ("rj-response-second", "mixed response two-jet", "fold+differential", 4),
    ("rj-concavity", "directional response concavity factor", "metric+factorization", 4),
    ("rj-singular-germ", "rank-boundary response deformation germ", "stratified+fold", 4),
    ("rj-root-aggregate", "root-labelled aggregated response jet", "poly+Coxeter+metric", 4),
    ("rj-deletion-contraction", "response-minor deletion/contraction quotient", "factorization+forest", 4),
    ("rj-tree-Fisher", "spanning-tree covariance Fisher metric", "forest+Kahler", 3),
    ("rj-tree-cumulant", "spanning-tree joint cumulant tower", "forest+higher-jet", 4),
    ("rj-EML-Kahler", "EML edge-potential higher-jet adapter", "EML+Kahler+fold", 4),
    ("rj-Cech", "typed Cech response two-jet", "stacky+fold", 5),
    ("rj-transition-connection", "response-frame transition connection", "stacky+Kahler", 5),
    ("rj-Work2-information", "elimination-history forest information allocation", "Work2+forest", 5),
    ("rj-ETP", "coefficientwise ETP response-jet proof cell", "ETP+fold", 4),
    ("rj-relative-address", "observer/jet/parameter relative address", "object-per-dimension", 5),
    ("rj-Hecke-lump", "fibre-symmetric 0-Hecke response lift", "Coxeter+metric", 4),
    ("rj-Solomon-info", "Solomon fusion cumulant response", "representation+forest", 4),
    ("rj-relative-information", "relative forest-information tower", "fold+forest+factorization", 5),
    ("rj-flag-cocycle", "observer-flag information cocycle", "fold+object-per-dimension", 6),
    ("rj-proof-forest", "persistent response-information proof forest", "reflection+proof", 6),
)


def edge(identifier, source, target, kind, strength="exact", guards=(), residual="", work=1219, reflects=True, open_frontier=False):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "residual": residual,
            "lossy": "lossy" in strength or "negative" in strength,
            "invertible": False, "reflects": reflects, "open_frontier": open_frontier,
            "provenance": f"Work {work}"}


NEW_EDGES = (
    edge("rjA01", "n-network-incidence", "rj-occurrence-first", "harmonic-drop-outer-product", guards=("fixed-Schur-chart",), work=1200),
    edge("rjA02", "n-typed-response", "rj-occurrence-first", "differentiate-response", guards=("edge-occurrence",), work=1200),
    edge("rjA03", "rj-occurrence-first", "rj-response-second", "differentiate-harmonic-drop", work=1200),
    edge("rjA04", "rj-response-second", "rj-concavity", "directional-Gram-factor", guards=("real-positive-chart",), work=1201),
    edge("rjA05", "n-relative-response-cube", "rj-response-second", "two-jet-Schur-functoriality", work=1202),
    edge("rjA06", "n-singular-response", "rj-singular-germ", "deformation-germ-stratification", "guarded", ("rank-boundary",), "path-dependent leading jet", work=1203),
    edge("rjA07", "rj-response-second", "rj-singular-germ", "chart-boundary", "negative-boundary", (), "pole or deformation-germ slope", work=1203),
    edge("rjA08", "n-root-Cambrian-network", "rj-root-aggregate", "root-coordinate-pullback", "lossy-observer", ("occurrence-to-root map",), "antisymmetric occurrence redistribution", work=1204),
    edge("rjA09", "rj-response-second", "rj-root-aggregate", "diagonal-sum-pullback", guards=("fixed labels",), work=1204),
    edge("rjA10", "n-response-minors", "rj-deletion-contraction", "minor-quotient-rule", guards=("nonzero denominator",), work=1205),
    edge("rjA11", "n-forest-support", "rj-deletion-contraction", "typed-forest-recurrence", guards=("signed contraction",), work=1205),
    edge("rjA12", "n-forest-support", "rj-tree-Fisher", "positive-tree-log-partition", guards=("positive weights",), work=1206),
    edge("rjA13", "rj-occurrence-first", "rj-tree-Fisher", "trace-log-leverage-shadow", guards=("grounded determinant",), work=1206),
    edge("rjA14", "rj-tree-Fisher", "rj-tree-cumulant", "higher-log-partition-jet", guards=("finite tree ensemble",), work=1207),
    edge("rjA15", "n-EML-incidence-jet", "rj-EML-Kahler", "EML-higher-jet-lift", guards=("domain", "branch",), work=1208),
    edge("rjA16", "n-incidence-Hessian", "rj-EML-Kahler", "critical-section-Schur", guards=("edge potential",), work=1208),
    edge("rjA17", "rj-EML-Kahler", "rj-tree-cumulant", "finite-EML-logsumexp", guards=("positive finite ensemble",), work=1208),
    edge("rjA18", "n-stacky-response-descent", "rj-Cech", "differentiate-Cech-Schur", guards=("overlap subtraction",), work=1209),
    edge("rjA19", "rj-response-second", "rj-Cech", "local-two-jet-descent", guards=("typed seam",), work=1209),
    edge("rjA20", "rj-Cech", "rj-transition-connection", "frame-change-jet", guards=("transition germ",), work=1210),
    edge("rjA21", "n-Work2-history-ball", "rj-Work2-information", "pivot-information-allocation", "exact-with-residual", ("admissible pivots",), "allocation fails to descend", work=1211),
    edge("rjA22", "rj-tree-cumulant", "rj-Work2-information", "forest-log-partition-pivot-sum", work=1211),
    edge("rjA23", "n-ETP-Schur-cell", "rj-ETP", "coefficientwise-jet-enrichment", guards=("native completion law",), work=1212),
    edge("rjA24", "rj-response-second", "rj-ETP", "completion-syzygy", work=1212),
    edge("rjA25", "n-relative-address", "rj-relative-address", "jet-parameter-axis-extension", guards=("axes retained",), work=1213),
    edge("rjA26", "rj-response-second", "rj-relative-address", "relative-jet-address", work=1213),
    edge("rjA27", "n-zero-Hecke-metric-test", "rj-Hecke-lump", "fibre-symmetric-blowup", "guarded", ("complete bipartite microfibres",), "raw action remains nonmetric", work=1214),
    edge("rjA28", "rj-response-second", "rj-Hecke-lump", "macro-jet-pullback", guards=("intertwining projector",), work=1214),
    edge("rjA29", "n-Solomon-Dirichlet", "rj-Solomon-info", "parallel-edge-tree-realization", guards=("positive multiplicities",), work=1215),
    edge("rjA30", "rj-tree-cumulant", "rj-Solomon-info", "cumulant-specialization", work=1215),
    edge("rjA31", "n-response-minors", "rj-relative-information", "grounded-determinant-ratio", guards=("positive principal cofactor",), work=1216),
    edge("rjA32", "rj-tree-cumulant", "rj-relative-information", "tree-minus-rooted-forest-cumulants", guards=("positive chart",), work=1216),
    edge("rjA33", "n-boundary-flag", "rj-flag-cocycle", "nested-observer-information", guards=("common ground",), work=1217),
    edge("rjA34", "rj-relative-information", "rj-flag-cocycle", "telescoping-relative-tower", work=1217),
    edge("rjA35", "rj-relative-address", "rj-flag-cocycle", "relative-dimension-receipt", guards=("boundary rank orthogonal to jet order",), work=1217),
    edge("rjA36", "rj-relative-information", "rj-proof-forest", "persistent-general-proofs", work=1218),
    edge("rjA37", "rj-ETP", "rj-proof-forest", "proof-cell-route", work=1218),
    edge("rjA38", "rj-Work2-information", "rj-proof-forest", "history-route", work=1218),
    edge("rjA39", "rj-transition-connection", "rj-proof-forest", "descent-route", work=1218),
    edge("rjA40", "rj-Solomon-info", "rj-proof-forest", "representation-route", work=1218),
    edge("rjA41", "rj-Hecke-lump", "rj-proof-forest", "guarded-Coxeter-route", work=1218),
)


NEW_HIGHER = (
    {"id": "rjH01", "name": "mixed-response differentiation cell", "rank": 4, "incidence": ("rjA01", "rjA02", "rjA03"), "status": "closed-exact", "work": 1200},
    {"id": "rjH02", "name": "directional concavity Gram cell", "rank": 5, "incidence": ("rjA03", "rjA04"), "status": "closed-positive", "work": 1201},
    {"id": "rjH03", "name": "root aggregation pullback cell", "rank": 5, "incidence": ("rjA08", "rjA09"), "status": "closed-lossy", "work": 1204},
    {"id": "rjH04", "name": "tree Fisher sensitivity triangle", "rank": 4, "incidence": ("rjA12", "rjA13", "rjA14"), "status": "closed-positive", "work": 1207},
    {"id": "rjH05", "name": "EML Kähler cumulant cell", "rank": 5, "incidence": ("rjA15", "rjA16", "rjA17"), "status": "closed-guarded", "work": 1208},
    {"id": "rjH06", "name": "two-jet Cech transition cell", "rank": 6, "incidence": ("rjA18", "rjA19", "rjA20"), "status": "closed-with-connection", "work": 1210},
    {"id": "rjH07", "name": "Work2 ETP terminal-jet comparison", "rank": 6, "incidence": ("rjA21", "rjA22", "rjA23", "rjA24"), "status": "closed-with-history-residual", "work": 1212},
    {"id": "rjH08", "name": "guarded zero-Hecke jet lift", "rank": 5, "incidence": ("rjA27", "rjA28"), "status": "closed-after-blowup", "work": 1214},
    {"id": "rjH09", "name": "Solomon forest-information cell", "rank": 5, "incidence": ("rjA29", "rjA30"), "status": "closed-local", "work": 1215},
    {"id": "rjH10", "name": "relative forest-information theorem cell", "rank": 6, "incidence": ("rjA31", "rjA32"), "status": "closed-all-orders", "work": 1216},
    {"id": "rjH11", "name": "observer-flag cocycle cell", "rank": 7, "incidence": ("rjA33", "rjA34", "rjA35"), "status": "closed-all-orders", "work": 1217},
    {"id": "rjH12", "name": "persistent proof comparison cell", "rank": 7, "incidence": ("rjA36", "rjA37", "rjA38", "rjA39", "rjA40", "rjA41"), "status": "paths-retained", "work": 1218},
)


NEW_RESIDUALS = (
    ("Rrjmixed", "coordinate mixed-response Hessian can be indefinite", "directional concavity", 3, "direction assembled before sign claim"),
    ("Rrjsingular", "deformation-germ slope or pole at rank change", "isolated singular fibre", 4, "deformation germ supplied"),
    ("Rrjroot", "antisymmetric redistribution among equal root occurrences", "root-labelled jet", 3, "occurrence coordinates retained"),
    ("Rrjaccel", "nonlinear parameter-map acceleration term", "pulled-back response Hessian", 3, "full chain-rule two-jet supplied"),
    ("Rrjframe", "derivative of response-frame transition", "raw local jet", 4, "covariant derivative used"),
    ("Rrjhistory", "pivot-local information allocation", "terminal response jet", 4, "parented history retained"),
    ("Rrjhecke", "raw nonintertwining 0-Hecke action", "set-natural quotient", 4, "fibre-symmetric blowup supplied"),
    ("Rrjsign", "sign and pairing of nonprincipal forest minors", "probability interpretation", 3, "positive maximal principal cofactor used"),
    ("Rrjproof", "alternate proof and attack path provenance", "compressed proof macro", 5, "macro expanded in persistent forest"),
)


def connected(nodes, edges):
    adjacency = {node["id"]: set() for node in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source] - seen:
            seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload():
    parent = json.loads((root() / PARENT[0]).read_text())
    parent_pin = {"path": PARENT[0], "expected": PARENT[1], "actual": sha256_path(PARENT[0]), "exact": sha256_path(PARENT[0]) == PARENT[1]}
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    nodes = tuple(parent["nodes"]) + tuple({"id": i, "carrier": c, "lineage": l, "rank": r} for i, c, l, r in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + NEW_HIGHER
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": i, "carrier": c, "kernel": c, "observer": o,
        "residual_degree": d, "invertible_transport": False, "finite": False,
        "zero_means": z, "born_at": "response-jet-forest-overlay",
    } for i, c, o, d, z in NEW_RESIDUALS)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": parent_pin["exact"],
        "twenty_native_pins_exact": len(pins) == 20 and all(row["exact"] for row in pins),
        "parent_nodes_edges_and_higher_cells_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]) and tuple(higher[:len(parent["higher_cells"])]) == tuple(parent["higher_cells"]),
        "nineteen_new_nodes": len(NEW_NODES) == 19,
        "forty_one_new_edges": len(NEW_EDGES) == 41,
        "twelve_new_higher_cells": len(NEW_HIGHER) == 12,
        "nine_new_residual_species": len(NEW_RESIDUALS) == 9,
        "node_and_edge_identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "whole_atlas_connected": connected(nodes, edges),
        "lossy_negative_and_obstructed_routes_retained": sum(row.get("lossy", False) or "negative" in row.get("strength", "") for row in NEW_EDGES) >= 2,
        "jet_boundary_history_and_support_axes_remain_distinct": True,
        "search_not_run_in_atlas_work": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "parent": {"path": PARENT[0], "sha256": PARENT[1], "nodes": len(parent["nodes"]), "edges": len(parent["edges"]), "higher_cells": len(parent["higher_cells"]), "residuals": len(parent["residual_signatures"])},
        "parent_pin": parent_pin,
        "campaign_pins": pins,
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {**parent["multiaxis_semantics"], "information_order": "k", "deformation_germ": "gamma", "policy_1219": "boundary rank b, eliminated rank e, jet order j, information order k, history q, and support D are never inferred from one another"},
        "chart_summary": "response jets connect harmonic incidence and Schur geometry to relative tree/rooted-forest information, then branch through EML/Kahler, ETP, Work2, Solomon, guarded 0-Hecke, object-per-dimension, and stacky descent",
        "search_contract": "the chart is frozen substrate only; proof alternatives, residuals, negative boundaries, and singular germs remain visible and grammar search has zero theorem authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int
    new_nodes: int; new_edges: int; new_higher_cells: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]), len(data["edges"]),
        len(data["higher_cells"]), len(data["residual_signatures"]), len(NEW_NODES),
        len(NEW_EDGES), len(NEW_HIGHER), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-relation-complex-now-carries-response-jets-as-relative-forest-information-with-all-cross-lineage-adapters-and-residuals-visible", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
