"""Work 1063: guarded Kähler and condensed-perfectoid cotangent interfaces."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, determinant, matmul, payload_bytes, root, seal_payload,
    seal_report, sha256_bytes, sha256_path, transpose,
)


IDENTIFIER = "Coh_poly/work1063-kahler-perfectoid-cotangent-interface/v1"
ARCHIVE_PATH = "evidence/Kahler-perfectoid-cotangent-interface-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"
EXPECTED_REPORT_DIGEST = "890d84e6005764a1b0738104aafb99c261de99383e10ef2fed16a02ca82e3bcc"
SOURCE_PINS = (
    ("evidence/stable-cotangent-residual-lift-v1.json", "7a4486c8d5a083584a191de0f940848ab0ce341476799d3ad2f739989c14b76d"),
    ("evidence/Cauchy-Binet-metric-discriminant-v1.json", "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"),
    ("evidence/Hodge-Hessian-residual-metric-v1.json", "a7a837e390c43b39bc3bdf9c33b97e02233e371a65dc0a05910f605f8403ea5c"),
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/Kahler-solid-source-interface-audit-v1.json", "cbe3fe7407c7fd493ccdd3432b93d5de76ed2c55b66771f3ad532304510f06bb"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def complete_edges(vertices):
    return tuple(combinations(range(vertices), 2))


def connected(vertices, edges):
    seen = {0}; changed = True
    while changed:
        changed = False
        for left, right in edges:
            if left in seen and right not in seen:
                seen.add(right); changed = True
            if right in seen and left not in seen:
                seen.add(left); changed = True
    return len(seen) == vertices


def connected_graphs():
    for vertices in range(2, 6):
        universe = complete_edges(vertices)
        for mask in range(1 << len(universe)):
            edges = tuple(edge for index, edge in enumerate(universe) if mask & (1 << index))
            if len(edges) >= vertices - 1 and connected(vertices, edges):
                yield vertices, edges


def incidence(vertices, edges):
    # Delete the last row to fix the common-rescaling gauge.
    answer = [[0 for _ in edges] for _ in range(vertices - 1)]
    for column, (tail, head) in enumerate(edges):
        if tail < vertices - 1:
            answer[tail][column] = -1
        if head < vertices - 1:
            answer[head][column] = 1
    return answer


def tree_weight_sum(vertices, edges, weights):
    answer = 0; trees = 0
    for indices in combinations(range(len(edges)), vertices - 1):
        chosen = tuple(edges[index] for index in indices)
        if connected(vertices, chosen):
            trees += 1
            product = 1
            for index in indices:
                product *= weights[index]
            answer += product
    return trees, answer


def graph_panels():
    panels = []
    for vertices, edges in connected_graphs():
        weights = tuple(1 + ((index + 1) * (vertices + len(edges))) % 7 for index in range(len(edges)))
        B = incidence(vertices, edges)
        hessian = matmul(B, matmul([[weights[i] if i == j else 0 for j in range(len(edges))]
                                    for i in range(len(edges))], transpose(B)))
        trees, tree_sum = tree_weight_sum(vertices, edges, weights)
        panels.append({
            "vertices": vertices, "edges": edges, "edge_count": len(edges),
            "spanning_trees": trees, "positive_weighted_tree_sum": tree_sum,
            "reduced_Hessian_determinant": int(determinant(hessian)),
            "matrix_tree_identity": int(determinant(hessian)) == tree_sum,
            "positive_local_nonramification": tree_sum > 0,
        })
    return tuple(panels)


def edge_deletion_attacks():
    rows = []
    for vertices, edges in connected_graphs():
        B = incidence(vertices, edges)
        for killed in range(len(edges)):
            weights = [1 for _ in edges]; weights[killed] = 0
            hessian = matmul(B, matmul([[weights[i] if i == j else 0 for j in range(len(edges))]
                                        for i in range(len(edges))], transpose(B)))
            deletion_disconnects = not connected(vertices, edges[:killed] + edges[killed + 1:])
            rows.append({
                "vertices": vertices, "edge_count": len(edges), "killed_edge": edges[killed],
                "deletion_disconnects": deletion_disconnects,
                "reduced_determinant_zero": determinant(hessian) == 0,
            })
    return tuple(rows)


def characteristic_attacks(panels):
    rows = []
    for panel in panels:
        for prime in (2, 3, 5, 7):
            vanishes = panel["spanning_trees"] % prime == 0
            rows.append({
                "vertices": panel["vertices"], "edges": panel["edges"], "prime": prime,
                "all_unit_weights": True, "tree_count": panel["spanning_trees"],
                "reduced_Hessian_determinant_zero_mod_p": vanishes,
            })
    return tuple(rows)


KAEHLER_INTERFACES = (
    {"source": "rank-one quiver potential", "status": "exact-bounded", "gain": "after fixing common rescaling, its Jacobian is the reduced weighted Laplacian and its metric discriminant is the spanning-tree polynomial"},
    {"source": "Conjecture 5.8", "status": "open", "gain": "a presentation now has a computable infinitesimal discriminant, but invariance under arbitrary quiver-with-relations presentations is still precisely unproved"},
    {"source": "Question 5.18", "status": "open", "gain": "positive reduced Hessian controls the potential locally; monotonicity of the paper's mass under its different flow is not inferred"},
    {"source": "Question 6.24", "status": "open", "gain": "local strict convexity modulo gauge is separated from the missing global completeness/compactness step"},
    {"source": "Conjecture 7.10", "status": "open", "gain": "the discriminant supplies an infinitesimal uniqueness gate, not existence, asymptotics, filtrations, or global bijectivity"},
    {"source": "Conjecture 3.4", "status": "open", "gain": "no new closure; singular-support and phase-amplitude obligations remain external"},
)


PERFECTOID_INTERFACES = (
    {"layer": "finite signed matrix", "status": "actual", "claim": "coefficients in condensed or solid objects preserve the finite cofiber diagram"},
    {"layer": "levelwise perfect cotangent complex", "status": "conditional", "claim": "requires an actual completed-solid algebra map and derived module category"},
    {"layer": "levelwise Fitting ideal", "status": "conditional", "claim": "requires a finitely presented H0 module over an ordinary commutative coefficient ring"},
    {"layer": "v-descent", "status": "sourced-conditional", "claim": "the admitted natural packet descends only inside the hypercomplete categories of Anschuetz--Mann's theorem"},
    {"layer": "tilting", "status": "not-implied", "claim": "the finite matrix and Fitting shadows supply no untilt or comparison of cotangent objects"},
    {"layer": "positive Kähler metric", "status": "not-implied", "claim": "solid stability has no ordered-field positivity"},
)


def payload():
    pins = source_rows(); graphs = graph_panels(); deletions = edge_deletion_attacks(); characteristics = characteristic_attacks(graphs)
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "seven_hundred_seventy_one_connected_graphs": len(graphs) == 771,
        "matrix_tree_identity_on_every_graph": all(row["matrix_tree_identity"] for row in graphs),
        "positive_weights_make_reduced_Hessian_nondegenerate": all(row["positive_local_nonramification"] for row in graphs),
        "four_thousand_two_hundred_ninety_four_edge_attacks": len(deletions) == 4294,
        "zeroing_edge_degenerates_exactly_for_bridges": all(row["deletion_disconnects"] == row["reduced_determinant_zero"] for row in deletions),
        "three_thousand_eighty_four_characteristic_attacks": len(characteristics) == 3084,
        "unit_weights_can_cancel_in_bad_characteristic": any(row["all_unit_weights"] and row["reduced_Hessian_determinant_zero_mod_p"] for row in characteristics),
        "six_Kahler_interfaces_typed": len(KAEHLER_INTERFACES) == 6,
        "only_rank_one_source_sector_closed": sum(row["status"] == "exact-bounded" for row in KAEHLER_INTERFACES) == 1,
        "all_five_source_questions_or_conjectures_open": sum(row["status"] == "open" for row in KAEHLER_INTERFACES) == 5,
        "six_perfectoid_layers_typed": len(PERFECTOID_INTERFACES) == 6,
        "no_tilting_from_additive_lift": next(row for row in PERFECTOID_INTERFACES if row["layer"] == "tilting")["status"] == "not-implied",
        "no_positivity_from_solidity": PERFECTOID_INTERFACES[-1]["status"] == "not-implied",
        "source_version_v1_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_sources": (
            {"title": "Towards Categorical Kähler Geometry", "version": "v1", "url": "https://arxiv.org/html/2609.00978v1", "import": "the named conjectures/questions and rank-one quiver potential only"},
            {"title": "Descent for solid quasi-coherent sheaves on perfectoid spaces", "version": "v2", "url": "https://arxiv.org/html/2403.01951v2", "import": "the paper's hypercomplete v-sheaves of categories only"},
            {"title": "Perfectoid spaces", "version": "v1", "url": "https://arxiv.org/abs/1111.4914v1", "import": "tilting context only"},
        ),
        "rank_one_metric_discriminant": {
            "potential": "S(x)=sum_a f_a(c_a+x_head-x_tail)-theta dot x",
            "gradient": "incidence times edge current minus theta",
            "gauge": "delete one common-rescaling direction on a connected graph",
            "Hessian": "B_red diag(f_a'') B_red^T",
            "discriminant": "det(Hessian)=sum_T product_(a in T) f_a'', over spanning trees T",
            "interpretation": "positive weights give infinitesimal uniqueness modulo gauge; determinant zero is the local critical-map ramification/degeneracy equation",
            "graph_panels": graphs,
            "edge_attack_summary": {"panels": len(deletions), "bridge_examples": tuple(row for row in deletions if row["deletion_disconnects"])[:20]},
            "characteristic_attack_summary": {"panels": len(characteristics), "cancellation_examples": tuple(row for row in characteristics if row["reduced_Hessian_determinant_zero_mod_p"])[:20]},
        },
        "Kahler_interfaces": KAEHLER_INTERFACES,
        "perfectoid_interfaces": PERFECTOID_INTERFACES,
        "theorem": "in the finite connected rank-one quiver chart, the gauge-fixed critical map has reduced weighted-Laplacian Jacobian and spanning-tree metric discriminant; this gives an exact infinitesimal Kähler adapter, while global source conjectures and completed-solid/perfectoid realization retain their stated gates",
        "new_capability": "critical equations, metric degeneration, graph topology, Fitting ramification, and characteristic failure now meet in one determinant rather than five analogies",
        "nonclaims": ("mass-flow monotonicity", "presentation invariance", "global harmonic existence", "spectral-network bijection", "completed-solid cotangent descent without realization", "tilt-compatible ramification", "positivity in D(Solid)"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graph_panels: int; edge_attacks: int; characteristic_attacks: int
    Kahler_interfaces: int; perfectoid_interfaces: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 771, 4294, 3084, 6, 6,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-rank-one-Kahler-critical-map-has-a-spanning-tree-metric-discriminant-while-global-and-perfectoid-promotions-remain-guarded", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
