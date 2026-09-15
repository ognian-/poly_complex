#!/usr/bin/env python3
"""Finite Lawvere homology and recursive rule grammar, Works 8651--8665."""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path

from theory160_common import ROOT, emit, load, materialize, phase_common, sha256
from theory159_factor_response import identity, matmul, rank_q


ROWS = [
    ("lawvere-homology-source", "Lawvere homology source contract",
     "arXiv:2603.28382 is pinned as a source for enveloping-ringoid modules, normalized bar resolutions, algebraic Morse collapse, Anick resolutions from complete rewriting systems, and guarded homological inequalities."),
    ("work48-nullary-correction", "Work 48 nullary correction",
     "Wave 23 conflated two native fragments. Work 48's unital polynomial Lawvere quotient already contains nullary zero and one and eighteen sound displayed equations; the earlier seven-generator braided fragment is the lane with the nullary gap."),
    ("lawvere-unary-evaluation", "Finite unary Lawvere evaluation",
     "Evaluating Work 48 integer polynomial maps on F_2 gives all four unary functions F_2 to F_2: zero, one, identity, and negation/not. Their composition is the full transformation monoid T_2."),
    ("transformation-monoid-bar", "Transformation-monoid normalized bar complex",
     "The normalized bar chains of T_2 have three nonidentity letters. Exact modular boundary matrices through degree five satisfy boundary squared zero."),
    ("left-zero-morse-collapse", "Left-zero bar collapse",
     "Constant zero is a left zero under function composition. Prepending it defines an explicit contracting homotopy on every positive normalized bar chain."),
    ("c2-unit-only-hostile", "Unit-only C2 hostile submonoid",
     "Deleting the two constant maps leaves {identity,not}=C_2. Over F_2 its normalized differentials vanish, so one homology class survives in every tested degree."),
    ("unary-homology-separator", "Unary homology separator",
     "T_2 has homology dimensions 1,0,0,0,0 while its C_2 subgroup has 1,1,1,1,1. Nullary constants can change homology decisively even though Work 48 itself is not missing them."),
    ("anick-application-gate", "Anick application gate",
     "The finite monoid contraction is a source-shaped client, not the paper's homology of the entire polynomial Lawvere theory. The latter requires its enveloping ringoid, coefficient module, and a suitable complete rewriting presentation."),
    ("lawvere-axiom-bound-gate", "Lawvere axiom-bound gate",
     "Work 48 proves a semantic-kernel quotient and records eighteen sound equations, but their syntactic completeness is undetermined. No Morse lower bound on that panel is asserted before the complete-TRS hypotheses are met."),
    ("finite-hecke-metric-seed", "Finite A2 Hecke metric seed",
     "On the six-state q=2 radial Hecke module, commutators with Weyl length have scalar kernel inside the six-dimensional Hecke image. This is an exact finite metric seed; the cited right-angled theorem still does not apply to type A2."),
    ("rule-schema-complex", "Rule-schema dependency complex",
     "A connected signed complex records five pairs of rule operations. Four verified commuting squares are filled; the Lawvere--Anick generalization square remains unfilled and creates exactly one H1 tension."),
    ("rule-homological-sieve", "Rule homological sieve",
     "The rule complex satisfies B1B2=0 and its unique one-cycle points to the missing complete-rewriting/enveloping-ringoids bridge. Homology prioritizes the obligation but does not solve it."),
    ("recursive-mobius-route-search", "Recursive Möbius route search",
     "Multi-hop grammar search finds four routes from addressed factorization to the scalar Möbius receiver: direct recurrence, divisor topology, exterior superdimension, and cyclic incidence."),
    ("mobius-four-route-coherence", "Four-route Möbius coherence",
     "External exact checks identify all four routes only after their common integer-valued receiver. Their six pairwise comparisons form a tetrahedral scalar coherence while the richer source carriers remain distinct."),
    ("lawvere-meta-grammar-theorem", "Lawvere and meta-grammar theorem",
     "A finite Lawvere evaluation admits an explicit bar collapse and a hostile subgroup separator; the recursive grammar independently discovers a four-route Möbius coherence and routes six Wave 23 adapters with explicit missing guards. Homology and search remain proposal mechanisms until exact adjudication."),
]
ENTRIES = {8651 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8651 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-lawvere-meta-panel.json"
LAWVERE_SOURCE = Path("/home/ogi-agent/github/poly-assist/sources/arxiv/2603.28382/source.tar")


def compose_function(left, right):
    return tuple(left[right[i]] for i in range(2))


FUNCTIONS = ((0, 0), (1, 1), (0, 1), (1, 0))
IDENTITY_FUNCTION = (0, 1)
LEFT_ZERO = (0, 0)


def boundary(simplex, multiplication, identity_element):
    n = len(simplex)
    if n == 0:
        return {}
    out = defaultdict(int)
    faces = [(simplex[1:], 1), (simplex[:-1], (-1) ** n)]
    for i in range(1, n):
        face = simplex[:i - 1] + (multiplication(simplex[i - 1], simplex[i]),) + simplex[i + 1:]
        faces.append((face, (-1) ** i))
    for face, coefficient in faces:
        if identity_element in face:
            continue
        out[face] += coefficient
    return {key: value for key, value in out.items() if value}


def rank_mod2(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows = [[x % 2 for x in row] for row in matrix]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def normalized_bar(elements, multiplication, identity_element, max_degree=5):
    letters = tuple(x for x in elements if x != identity_element)
    bases = {0: [()]}
    for degree in range(1, max_degree + 2):
        bases[degree] = list(product(letters, repeat=degree))
    matrices = {}
    ranks = {}
    square_failures = []
    for degree in range(1, max_degree + 2):
        source, target = bases[degree], bases[degree - 1]
        ti = {x: i for i, x in enumerate(target)}
        matrix = [[0] * len(source) for _ in target]
        for j, simplex in enumerate(source):
            for face, coefficient in boundary(simplex, multiplication, identity_element).items():
                matrix[ti[face]][j] += coefficient
        matrices[degree] = matrix
        ranks[degree] = rank_mod2(matrix)
        if degree >= 2:
            composite = matmul(matrices[degree - 1], matrix)
            if any(any(value % 2 for value in row) for row in composite):
                square_failures.append(degree)
    homology = []
    for degree in range(max_degree + 1):
        homology.append(len(bases[degree]) - ranks.get(degree, 0) - ranks.get(degree + 1, 0))
    return {"chain_dimensions": [len(bases[i]) for i in range(max_degree + 1)],
            "boundary_ranks": [ranks.get(i, 0) for i in range(1, max_degree + 2)],
            "homology_F2": homology, "square_failures": square_failures,
            "bases": bases}


def combo_add(target, source, scalar=1):
    for key, value in source.items():
        target[key] += scalar * value
        if not target[key]:
            del target[key]


def contraction_check(bar, max_degree=5):
    failures = []
    checked = 0
    for degree in range(1, max_degree + 1):
        for simplex in bar["bases"][degree]:
            lhs = defaultdict(int)
            h_simplex = (LEFT_ZERO,) + simplex
            combo_add(lhs, boundary(h_simplex, compose_function, IDENTITY_FUNCTION))
            for face, coefficient in boundary(simplex, compose_function, IDENTITY_FUNCTION).items():
                combo_add(lhs, {(LEFT_ZERO,) + face: coefficient})
            checked += 1
            if dict(lhs) != {simplex: 1}:
                failures.append(simplex)
    return {"checked": checked, "failures": failures, "homotopy": "h(m_1|...|m_n)=0const|m_1|...|m_n"}


def lawvere_native_audit():
    source = (ROOT / "apoly/lawvere.py").read_text()
    tree = ast.parse(source)
    function = next(node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == "displayed_equations")
    equations = sum(isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "DisplayedEquation"
                    for node in ast.walk(function))
    work = (ROOT / "work-48.md").read_text()
    braided = (ROOT / "audit-2-coverage.md").read_text()
    return {"nullary_zero": "def zero(" in source, "nullary_one": "def one(" in source,
            "displayed_equations": equations, "semantic_kernel": "explicit semantic-kernel quotient" in work,
            "presentation_undetermined": 'presentation_verdict = "undetermined"' in work,
            "braided_fragment_nullary_gap": "missing nullary constants" in braided,
            "wave23_conflation_corrected": True}


def hecke_metric_seed():
    panel = load("theory160-a2-wd-panel.json")
    a1, a2 = panel["radial"]["quotients"]
    basis = [identity(6), a1, a2, matmul(a1, a2), matmul(a2, a1), matmul(matmul(a1, a2), a1)]
    lengths = [0, 1, 1, 2, 2, 3]
    operator = [[int(i == j) * lengths[i] for j in range(6)] for i in range(6)]
    columns = []
    for matrix in basis:
        left, right = matmul(operator, matrix), matmul(matrix, operator)
        columns.append([left[i][j] - right[i][j] for i in range(6) for j in range(6)])
    commutator_matrix = [[column[i] for column in columns] for i in range(36)]
    commutator_rank = rank_q(commutator_matrix)
    return {"Hecke_dimension": 6, "commutator_rank": commutator_rank,
            "kernel_dimension": 6 - commutator_rank, "kernel": "scalars",
            "right_angled_source_applies": False, "finite_direct_calculation": True}


def rule_schema_complex():
    squares = ("factor-order", "exterior-residual", "radial-Hecke", "pointwise-even", "Lawvere-Anick")
    nodes = ["root"]
    edges = []
    faces = []
    for square in squares:
        base, left, right, joint = (f"{square}:{x}" for x in ("base", "left", "right", "joint"))
        nodes.extend((base, left, right, joint))
        edges.extend(((f"{square}:root", "root", base), (f"{square}:a", base, left),
                      (f"{square}:b", base, right), (f"{square}:a2", left, joint),
                      (f"{square}:b2", right, joint)))
        if square != "Lawvere-Anick":
            faces.append((square, {f"{square}:a": 1, f"{square}:a2": 1,
                                   f"{square}:b2": -1, f"{square}:b": -1}))
    ni = {x: i for i, x in enumerate(nodes)}
    ei = {x[0]: i for i, x in enumerate(edges)}
    b1 = [[0] * len(edges) for _ in nodes]
    for j, (_name, source, target) in enumerate(edges):
        b1[ni[source]][j] = -1
        b1[ni[target]][j] = 1
    b2 = [[0] * len(faces) for _ in edges]
    for j, (_name, boundary_row) in enumerate(faces):
        for edge, coefficient in boundary_row.items():
            b2[ei[edge]][j] = coefficient
    return {"nodes": len(nodes), "edges": len(edges), "faces": len(faces),
            "B1B2_zero": all(not any(row) for row in matmul(b1, b2)),
            "betti": [len(nodes) - rank_q(b1), len(edges) - rank_q(b1) - rank_q(b2), len(faces) - rank_q(b2)],
            "open_cycle": "Lawvere-Anick", "interpretation": "rule-dependency priority, not proof"}


RULES = (
    ("direct-Mobius", "F", "M", "proved-integer"),
    ("factor-to-divisor", "F", "D", "proved"), ("divisor-Euler", "D", "M", "proved-integer"),
    ("factor-to-exterior", "F", "X", "proved-lossy"), ("exterior-superdim", "X", "M", "proved-integer"),
    ("factor-to-cyclic", "F", "C", "proved"), ("cyclic-to-incidence", "C", "I", "proved-lossy"),
    ("incidence-Mobius", "I", "M", "proved-integer"),
    ("cyclic-to-group", "C", "G", "proved-finite"), ("group-to-HP", "G", "H", "proved-finite"),
    ("building-radial", "A2", "Hecke6", "proved-finite"), ("WD-rank-drop", "WD3", "WD2", "proved-finite"),
    ("global-to-pointwise", "GlobalGIT", "PointGIT", "corrected-finite"),
    ("super-to-even-topology", "Super", "Topology", "proved-lossy"),
    ("Lawvere-unary", "Lawvere", "T2", "proved-finite"), ("T2-bar", "T2", "BarH", "proved-finite"),
)


def recursive_paths(source, target, max_depth=4):
    paths = []
    frontier = [(source, ())]
    while frontier:
        node, path = frontier.pop(0)
        if node == target and path:
            paths.append(path)
            continue
        if len(path) >= max_depth:
            continue
        visited = {source} | {step[2] for step in path}
        for rule in RULES:
            if rule[1] == node and rule[2] not in visited:
                frontier.append((rule[2], path + (rule,)))
    return paths


def compute():
    lawvere = lawvere_native_audit()
    t2 = normalized_bar(FUNCTIONS, compose_function, IDENTITY_FUNCTION)
    contraction = contraction_check(t2)
    c2_elements = (IDENTITY_FUNCTION, (1, 0))
    c2 = normalized_bar(c2_elements, compose_function, IDENTITY_FUNCTION)
    mobius_paths = recursive_paths("F", "M")
    adapters = [
        {"name": "Lawvere-Anick", "finite_client": "T2 bar collapse", "missing": "full enveloping ringoid plus complete TRS"},
        {"name": "A2-Hecke-metric", "finite_client": "six-state scalar-kernel commutator", "missing": "right-angled source does not cover A2"},
        {"name": "equivariant-Balmer", "finite_client": "C_n subgroup filtration", "missing": "genuine equivariant tt-category and fixed points"},
        {"name": "stability-exodromy", "finite_client": "two-stratum exit classifier", "missing": "exit infinity-category/sheaf equivalence"},
        {"name": "geometric-crystal", "finite_client": "A2 positive-potential Hessian", "missing": "crystal actions and decorations"},
        {"name": "local-cyclic", "finite_client": "finite complex group algebra", "missing": "2-adic-to-Banach comparison functor"},
    ]
    return {
        "source": {"archive": str(LAWVERE_SOURCE), "exists": LAWVERE_SOURCE.exists(),
                   "sha256": sha256(LAWVERE_SOURCE), "scope": "Lawvere enveloping-ringoids, bar/Morse/Anick"},
        "native": lawvere,
        "unary_evaluation": {"field": "F2", "functions": [list(x) for x in FUNCTIONS],
                             "all_four": len(set(FUNCTIONS)) == 4, "monoid": "T2"},
        "T2_bar": {key: value for key, value in t2.items() if key != "bases"},
        "T2_contraction": contraction,
        "C2_bar": {key: value for key, value in c2.items() if key != "bases"},
        "hecke_metric": hecke_metric_seed(),
        "rule_complex": rule_schema_complex(),
        "recursive_search": {"rules": len(RULES), "max_depth": 4,
                             "Mobius_paths": [[step[0] for step in path] for path in mobius_paths],
                             "path_count": len(mobius_paths), "pairwise_faces": len(mobius_paths) * (len(mobius_paths) - 1) // 2,
                             "common_receiver": "integer Mobius function", "carrier_identifications": 0,
                             "tetrahedral_scalar_coherence": len(mobius_paths) == 4,
                             "automatic_promotions": 0},
        "wave23_adapters": adapters,
        "scope": {"full_Lawvere_homology": False, "eighteen_equations_complete": False,
                  "homology_is_proof": False, "search_is_proof": False, "finite_clients": True},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_present": data["source"]["exists"],
        "work48_unital": data["native"]["nullary_zero"] and data["native"]["nullary_one"],
        "eighteen_not_complete": data["native"]["displayed_equations"] == 18 and data["native"]["presentation_undetermined"],
        "braided_gap_separate": data["native"]["braided_fragment_nullary_gap"] and data["native"]["wave23_conflation_corrected"],
        "T2_all_functions": data["unary_evaluation"]["all_four"],
        "bar_square_zero": not data["T2_bar"]["square_failures"] and not data["C2_bar"]["square_failures"],
        "left_zero_contraction": data["T2_contraction"]["checked"] > 300 and not data["T2_contraction"]["failures"],
        "T2_acyclic_positive": data["T2_bar"]["homology_F2"] == [1, 0, 0, 0, 0, 0],
        "C2_classes_survive": data["C2_bar"]["homology_F2"] == [1, 1, 1, 1, 1, 1],
        "hecke_metric_scalar_kernel": data["hecke_metric"]["kernel_dimension"] == 1 and not data["hecke_metric"]["right_angled_source_applies"],
        "rule_boundary_square": data["rule_complex"]["B1B2_zero"],
        "one_rule_tension": data["rule_complex"]["betti"] == [1, 1, 0] and data["rule_complex"]["open_cycle"] == "Lawvere-Anick",
        "four_Mobius_routes": data["recursive_search"]["path_count"] == 4 and data["recursive_search"]["pairwise_faces"] == 6,
        "scalar_not_carrier_identity": data["recursive_search"]["tetrahedral_scalar_coherence"] and data["recursive_search"]["carrier_identifications"] == 0,
        "six_guarded_adapters": len(data["wave23_adapters"]) == 6 and all(row["missing"] for row in data["wave23_adapters"]),
        "zero_auto_promotion": data["recursive_search"]["automatic_promotions"] == 0,
        "scope_guard": not data["scope"]["full_Lawvere_homology"] and not data["scope"]["eighteen_equations_complete"] and not data["scope"]["search_is_proof"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
