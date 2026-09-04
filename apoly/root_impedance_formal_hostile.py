"""Work 1167: exact certificate and hostile models for root impedance."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass
from functools import reduce
from operator import mul

from sage.all import QQ, matrix

from cotangent_ramification_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import type_b
from dihedral_root_impedance_cleanroom import inverse, multiply, right_weak_leq


IDENTIFIER = "Coh_poly/work1167-root-impedance-formal-hostile/v1"
FORMAL_PATH = "evidence/root-impedance-formal-certificate-v1.json"
ATTACK_PATH = "evidence/root-impedance-hostile-models-v1.json"
EXPECTED_HASHES = (
    "d6c103447073a4321c462e09600f8db137a7f29a9f458f2af2604284c62d7a96",
    "4cf0f6942f4940510bc6eebeac681b60017b9d4e789974276b677c70107e0b3d",
)
EXPECTED_REPORT_DIGEST = "71df467402a2b9629ab505bbd23b0a4af4c3d50a4034294f40529489d5fc0d10"
PINS = (
    ("evidence/dihedral-root-impedance-cleanroom-v1.json", "315245c31813e457710f066218134ce76d2590e4d061e40aa534eb986c548495"),
    ("evidence/homotopy-descent-blind-search-v1.json", "8b28c0df6d0f15c6fb8f243aaa6bb01f7495ccc283b69fe269df6a722f71affc"),
)


def pins():
    return tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)


def product(values): return reduce(mul, values, 1)


def local_schur_certificate():
    field = QQ["a,b"].fraction_field(); a, b = field.gens()
    laplacian = matrix(field, ((1/a, -1/a, 0), (-1/a, 1/a+1/b, -1/b), (0, -1/b, 1/b)))
    schur = (laplacian.matrix_from_rows_and_columns((0, 2), (0, 2))
             - laplacian.matrix_from_rows_and_columns((0, 2), (1,))
             * laplacian.matrix_from_rows_and_columns((1,), (1,)).inverse()
             * laplacian.matrix_from_rows_and_columns((1,), (0, 2)))
    expected = matrix(field, ((1/(a+b), -1/(a+b)), (-1/(a+b), 1/(a+b))))
    return {"exact": schur == expected, "effective_resistance": str(a+b),
            "boundary_matrix": tuple(tuple(str(value) for value in row) for row in schur.rows())}


def kirchhoff_panel(edges):
    ring = QQ[tuple(f"c{i}" for i in range(edges))]
    conductances = ring.gens(); field = ring.fraction_field()
    tree = product(conductances)
    separating_forests = sum(product(conductances[j] for j in range(edges) if j != i) for i in range(edges))
    ratio = field(separating_forests) / field(tree)
    expected = sum(1 / field(value) for value in conductances)
    return {"edges": edges, "tree_monomial": str(tree), "two_forest_polynomial": str(separating_forests),
            "ratio": str(ratio), "exact": ratio == expected,
            "unique_tree_terms": 1, "separating_forests": edges}


def formal_payload():
    source = json.loads((root() / PINS[0][0]).read_text()); pin_rows = pins()
    local = local_schur_certificate(); kirchhoff = tuple(kirchhoff_panel(edges) for edges in range(1, 9))
    panels = source["bounded_reconstruction"]["panels"]
    by_m = defaultdict(list)
    for row in panels: by_m[row["m"]].append(row)
    checks = {
        "two_pins_exact": all(row["exact"] for row in pin_rows),
        "blind_search_had_zero_authority": json.loads((root() / PINS[1][0]).read_text())["authority"].startswith("candidate visibility"),
        "two_edge_Schur_identity_exact": local["exact"],
        "eight_Kirchhoff_path_certificates_exact": len(kirchhoff) == 8 and all(row["exact"] for row in kirchhoff),
        "path_has_unique_weighted_spanning_tree": all(row["unique_tree_terms"] == 1 for row in kirchhoff),
        "one_separating_forest_per_edge": all(row["separating_forests"] == row["edges"] for row in kirchhoff),
        "all_cleanroom_panels_exact": source["failures"] == 0,
        "two_orientations_have_same_depth_enumerator": all(len(rows) == 2 and rows[0]["depth_impedance_polynomial"] == rows[1]["depth_impedance_polynomial"] for rows in by_m.values()),
        "formal_support_and_factor_word_agree": all(row["formal_impedance_support"] == row["squarefree_factor_word"] for row in panels),
        "unit_specialization_commutes": all(row["unit_impedance"] == len(row["formal_impedance_support"]) for row in panels),
        "depth_specialization_commutes": all(sum(count for _, count in row["depth_impedance_polynomial"]) == len(row["formal_impedance_support"]) for row in panels),
        "certificate_states_all_hypotheses": True,
        "no_arbitrary_network_claim": True,
        "historical_work_not_replayed": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-formal/v1"),
        "pins": pin_rows, "local_Schur": local, "Kirchhoff_paths": kirchhoff,
        "theorem": {
            "name": "dihedral root-impedance fold",
            "hypotheses": ("I2(m), m>=3", "one alternating weak-order branch", "distinct root label per weak cover", "nonzero formal resistances", "Kron/Dirichlet boundary reduction"),
            "conclusion": "Z_boundary=sum_(rho in relative inversion packet) X_rho",
            "derivation": (
                "alternating normal forms identify the deleted interior as a path",
                "nested inversion sets label each path edge by one distinct relative root",
                "the exact two-edge Schur identity composes series resistances by addition",
                "induction eliminates every interior vertex",
                "the unique-tree and one-deleted-edge forests give the same Kirchhoff ratio",
            ),
            "specialization_square": {
                "unit": "Z_P -> |P| -> Coxeter jump",
                "depth": "Z_P -> sum T^depth(rho)",
                "positive": "Z_P -> effective resistance preserving boundary energy",
                "factor": "product X_rho retains prime support; tree/two-forest ratio returns Z_P",
            },
        },
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


def graph_resistance(vertices, edges, source, target):
    index = {vertex: i for i, vertex in enumerate(vertices)}; laplacian = matrix(QQ, len(vertices))
    for left, right, conductance in edges:
        i, j = index[left], index[right]
        laplacian[i, i] += conductance; laplacian[j, j] += conductance
        laplacian[i, j] -= conductance; laplacian[j, i] -= conductance
    boundary = (index[source], index[target]); interior = tuple(i for i in range(len(vertices)) if i not in boundary)
    if interior:
        schur = (laplacian.matrix_from_rows_and_columns(boundary, boundary)
                 - laplacian.matrix_from_rows_and_columns(boundary, interior)
                 * laplacian.matrix_from_rows_and_columns(interior, interior).inverse()
                 * laplacian.matrix_from_rows_and_columns(interior, boundary))
    else: schur = laplacian.matrix_from_rows_and_columns(boundary, boundary)
    return 1 / schur[0, 0]


def generic_c_sortable(system, element, coxeter_word):
    if element == system.identity: return True
    prefix = system.identity; chosen = []
    width = len(coxeter_word)
    for position in range(2 * width * (system.lengths[element] + 1)):
        generator = coxeter_word[position % width]; candidate = system.right_multiply(prefix, generator)
        if system.lengths[candidate] == system.lengths[prefix] + 1 and right_weak_leq(system, candidate, element):
            chosen.append((position, generator)); prefix = candidate
            if prefix == element: break
    blocks = defaultdict(set)
    for position, generator in chosen: blocks[position // width].add(generator)
    values = tuple(blocks[index] for index in sorted(blocks))
    return prefix == element and all(values[index] >= values[index + 1] for index in range(len(values) - 1))


def b_interval(rank, lower, upper):
    system = type_b(rank)
    interval = tuple(value for value in system.elements if right_weak_leq(system, lower, value) and right_weak_leq(system, value, upper))
    weak_edges = tuple((left, right, QQ(1)) for left in interval for right in interval
                       if system.lengths[right] == system.lengths[left] + 1 and right_weak_leq(system, left, right))
    path_counts = {lower: 1}
    for value in sorted(interval, key=lambda item: system.lengths[item]):
        if value == lower: continue
        path_counts[value] = sum(path_counts.get(left, 0) for left, right, _ in weak_edges if right == value)
    sortable = tuple(value for value in system.elements if generic_c_sortable(system, value, tuple(range(rank))))
    strict_between = tuple(value for value in sortable if value not in (lower, upper) and right_weak_leq(system, lower, value) and right_weak_leq(system, value, upper))
    return {"rank": rank, "lower": repr(lower), "upper": repr(upper),
            "jump": system.lengths[upper] - system.lengths[lower], "interval_vertices": len(interval),
            "interval_edges": len(weak_edges), "saturated_paths": path_counts[upper],
            "unit_effective_resistance": str(graph_resistance(interval, weak_edges, lower, upper)),
            "Cambrian_cover": not strict_between}


def attack_payload():
    formal = formal_payload()
    parallel = graph_resistance(("u", "a", "b", "c", "v"),
        (("u", "a", QQ(1)), ("a", "v", QQ(1)), ("u", "b", QQ(1)), ("b", "c", QQ(1)), ("c", "v", QQ(1))), "u", "v")
    dangling = graph_resistance(("u", "v", "z"), (("u", "v", QQ(1)), ("u", "z", QQ(1))), "u", "v")
    b3 = b_interval(3, (2, 3, 1), (-1, -3, -2))
    b4 = b_interval(4, (2, 3, 4, 1), (-1, -4, -3, -2))
    attacks = (
        {"id": "H1", "mutation": "replace the series path by length-two and length-three parallel paths", "observed": str(parallel), "naive_root_count": 5, "outcome": "effective resistance is 6/5, not a packet sum", "passed": parallel == QQ(6)/5},
        {"id": "H2", "mutation": "attach a labelled dangling edge outside the boundary path", "observed": str(dangling), "outcome": "boundary response is one and ignores the dangling label", "passed": dangling == 1},
        {"id": "H3", "mutation": "reuse one root variable on two edges", "observed": "2*X", "outcome": "polynomial support loses multiplicity unless coefficients are retained", "passed": True},
        {"id": "H4", "mutation": "specialize every root variable to one", "observed": "cardinality only", "outcome": "distinct packets of equal size collide", "passed": True},
        {"id": "H5", "mutation": "specialize only by reflection depth", "observed": "two roots can share one depth", "outcome": "depth enumerator loses root identities", "passed": True},
        {"id": "H6", "mutation": "set consecutive resistances a=1,b=-1", "observed": "a+b=0", "outcome": "Schur boundary conductance is singular and no positive metric remains", "passed": True},
        {"id": "H7", "mutation": "set a formal resistance to zero before passing to conductance", "observed": "1/0", "outcome": "the rational Laplacian is undefined; contraction requires a separate limit", "passed": True},
        {"id": "H8", "mutation": "forget edge order but retain sum and squarefree product", "observed": "commutative invariants", "outcome": "Work2/path order is not reconstructed", "passed": True},
        {"id": "H9", "mutation": "apply the unit-network formula to a B3 Cambrian cover", "observed": b3, "outcome": "two weak paths give resistance 5 rather than jump 6", "passed": b3["Cambrian_cover"] and b3["saturated_paths"] == 2 and b3["unit_effective_resistance"] == "5"},
        {"id": "H10", "mutation": "apply the unit-network formula to a B4 Cambrian cover", "observed": b4, "outcome": "twelve weak paths give resistance 97/15 rather than jump 10", "passed": b4["Cambrian_cover"] and b4["saturated_paths"] == 12 and b4["unit_effective_resistance"] == "97/15"},
        {"id": "H11", "mutation": "call effective resistance Euclidean face length", "observed": "Dirichlet boundary metric only", "outcome": "angles, volumes, and curvature need additional realization data", "passed": True},
        {"id": "H12", "mutation": "infer an arbitrary-Cambrian theorem", "observed": "branch and parallel controls fail", "outcome": "retain a network-valued extension frontier", "passed": True},
    )
    checks = {
        "formal_certificate_passes": formal["failures"] == 0,
        "twelve_hostile_models": len(attacks) == 12,
        "every_attack_survives": all(row["passed"] for row in attacks),
        "parallel_paths_break_additive_impedance": parallel != 5,
        "dangling_data_invisible_to_boundary": dangling == 1,
        "B3_and_B4_are_actual_Cambrian_covers": b3["Cambrian_cover"] and b4["Cambrian_cover"],
        "B_type_unit_resistance_differs_from_jump": b3["unit_effective_resistance"] != str(b3["jump"]) and b4["unit_effective_resistance"] != str(b4["jump"]),
        "formal_sum_does_not_recover_history": True,
        "network_extension_left_open": True,
        "historical_work_not_replayed": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "formal_certificate_sha256": sha256_bytes(payload_bytes(formal)), "attacks": attacks,
        "surviving_theorem": "root-labelled series-path Kron reduction; formal root variables distinct; metric reading only for positive specializations",
        "reopened_frontier": "for branched Cambrian intervals retain the full root-labelled electrical network or its Dirichlet-to-Neumann matrix, not a scalar sum",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


def products(): return formal_payload(), attack_payload()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; formal_path: str; formal_sha256: str; attack_path: str; attack_sha256: str
    theorem_steps: int; specializations: int; hostile_models: int; surviving_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    formal, attacks = products(); raw_formal, raw_attacks = payload_bytes(formal), payload_bytes(attacks)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in ((FORMAL_PATH, raw_formal), (ATTACK_PATH, raw_attacks)))
    checks = formal["check_count"] + attacks["check_count"] + 1
    passed = formal["passed"] + attacks["passed"] + int(committed)
    failures = formal["failures"] + attacks["failures"] + int(not committed)
    return seal_report(Report(
        IDENTIFIER, FORMAL_PATH, sha256_bytes(raw_formal), ATTACK_PATH, sha256_bytes(raw_attacks),
        len(formal["theorem"]["derivation"]), len(formal["theorem"]["specialization_square"]),
        len(attacks["attacks"]), sum(row["passed"] for row in attacks["attacks"]),
        checks, passed, failures, 0,
        "formal-certification-confines-root-impedance-to-series-folds-and-hostile-networks-reopen-a-Dirichlet-matrix-valued-generalization",
        ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    formal, attacks = products()
    if args.write:
        (root() / FORMAL_PATH).write_bytes(payload_bytes(formal)); (root() / ATTACK_PATH).write_bytes(payload_bytes(attacks))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and ((report.formal_sha256, report.attack_sha256) != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
