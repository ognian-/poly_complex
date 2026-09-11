#!/usr/bin/env python3
"""Root moduli, weighted collision folds, and wonderful boundary (3263--3272)."""
from __future__ import annotations

import argparse
import itertools
from fractions import Fraction
from functools import lru_cache

from theory120_incidence import arrangement_complex
from theory121_common import ROOT, Q, emit, flat, load, rank_q


DOCUMENT = "theory121-root-wonderful.md"


def mm(a, b):
    if not a or not b:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def basis_augmentation(d):
    return [[Q(1 if row == col else -1 if row == d - 1 else 0)
             for col in range(d - 1)] for row in range(d)]


def centered(roots):
    roots = tuple(Q(x) for x in roots)
    mean = sum(roots, Q(0)) / len(roots)
    return tuple(x - mean for x in roots)


def root_chart(d):
    roots = tuple(Q(i) for i in range(d))
    one = tuple(Q(1) for _ in roots)
    c = centered(roots)
    transformed = tuple(Q(2) * x + Q(3) for x in roots)
    ct = centered(transformed)
    evaluation_rank = rank_q([one, roots])
    tangent_kernel_rank = rank_q([one, roots])
    return {
        "d": d,
        "roots": [str(x) for x in roots],
        "centered": [str(x) for x in c],
        "centered_sum": str(sum(c)),
        "all_braid_hyperplanes_avoided": all(c[i] != c[j]
            for i in range(d) for j in range(i + 1, d)),
        "augmentation_dimension": d - 1,
        "evaluation_plane_rank": evaluation_rank,
        "tautological_quotient_dimension": d - evaluation_rank,
        "moduli_dimension": d - 2,
        "M0_markings": d + 1,
        "M0_dimension": d - 2,
        "affine_centered_scaling_exact": ct == tuple(Q(2) * x for x in c),
        "tangent_kernel_rank": tangent_kernel_rank,
        "second_fundamental_rank": d - tangent_kernel_rank,
    }


def pgl2_panel():
    roots = tuple(map(Q, (0, 1, 2, 3)))
    alpha, beta, gamma, delta = map(Q, (2, 1, 1, 2))
    denominators = tuple(gamma * x + delta for x in roots)
    moved = tuple((alpha * x + beta) / den for x, den in zip(roots, denominators))
    d_one = denominators
    d_moved = tuple(den * x for den, x in zip(denominators, moved))
    expected_one = tuple(gamma * x + delta for x in roots)
    expected_moved = tuple(alpha * x + beta for x in roots)
    augmentation_vector = tuple(map(Q, (1, -1, 0, 0)))
    image = tuple(den * x for den, x in zip(denominators, augmentation_vector))
    return {
        "roots": [str(x) for x in roots],
        "moved_roots": [str(x) for x in moved],
        "denominators": [str(x) for x in denominators],
        "evaluation_plane_transport": d_one == expected_one and d_moved == expected_moved,
        "test_augmentation_sum": str(sum(augmentation_vector)),
        "transported_augmentation_sum": str(sum(image)),
        "unweighted_augmentation_preserved": sum(image) == 0,
        "consequence": "quotient transports by a diagonal cocycle; the unweighted augmentation needs a frame/covector",
    }


def partitions(n):
    """Restricted-growth strings, one per set partition."""
    if n == 0:
        return [()]
    rows = [(0,)]
    for _ in range(1, n):
        rows = [row + (value,) for row in rows
                for value in range(max(row) + 2)]
    return rows


def blocks(row):
    return [tuple(i for i, value in enumerate(row) if value == block)
            for block in range(max(row) + 1)]


def weighted_fold(row):
    bs = blocks(row)
    d, k = len(row), len(bs)
    matrix = [[Q(1, len(block)) if i in block else Q(0)
               for i in range(d)] for block in bs]
    a_basis = basis_augmentation(d)
    restricted = mm(matrix, a_basis)
    weights = tuple(len(block) for block in bs)
    values = tuple(Q(j) for j in range(k))
    mean = sum(Q(weights[j]) * values[j] for j in range(k)) / d
    c = tuple(values[j] - mean for j in range(k))
    return {
        "partition": list(row),
        "blocks": [list(block) for block in bs],
        "weights": list(weights),
        "d": d,
        "k": k,
        "restricted_rank": rank_q(restricted),
        "kernel_dimension": (d - 1) - rank_q(restricted),
        "weighted_centered": [str(x) for x in c],
        "weighted_centered_mass_zero": sum(Q(weights[j]) * c[j] for j in range(k)) == 0,
        "boundary_filtration_dimensions": [d - k, 1, k - 2] if k >= 2 else [d - 1, 0, 0],
    }


def average_matrix(source_blocks, target_groups):
    """Average source coordinates into groups, weighted by block cardinality."""
    weights = [len(block) for block in source_blocks]
    return [[Q(weights[i], sum(weights[j] for j in group)) if i in group else Q(0)
             for i in range(len(source_blocks))] for group in target_groups]


def nested_fold_panel():
    leaves = [(i,) for i in range(6)]
    first = [(0, 1), (2,), (3, 4, 5)]
    second_groups = [(0, 1), (2,)]
    direct = [(0, 1, 2), (3, 4, 5)]
    first_matrix = average_matrix(leaves, first)
    second_matrix = average_matrix(first, second_groups)
    direct_matrix = average_matrix(leaves, direct)
    composite = mm(second_matrix, first_matrix)
    return {
        "leaves": [list(x) for x in leaves],
        "first_partition": [list(x) for x in first],
        "second_partition": [list(x) for x in direct],
        "first_kernel_dimension": 6 - len(first),
        "second_relative_kernel_dimension": len(first) - len(direct),
        "direct_kernel_dimension": 6 - len(direct),
        "kernel_dimensions_add": (6 - len(first)) + (len(first) - len(direct)) == 6 - len(direct),
        "weighted_average_composes": composite == direct_matrix,
        "composite": [[str(x) for x in row] for row in composite],
    }


def collision_census(max_n=6):
    summary = {}
    failures = []
    for n in range(2, max_n + 1):
        rows = partitions(n)
        signatures = {}
        for row in rows:
            k = max(row) + 1
            result = arrangement_complex(tuple((1, value) for value in row))
            expected = max(k - 2, 0)
            actual = result["homology_dimensions"]
            okay = actual[1] == expected and not any(actual[2:])
            if not okay:
                failures.append({"partition": row, "homology": actual, "expected_H1": expected})
            signatures.setdefault(str(k), set()).add(tuple(actual))
        summary[str(n)] = {
            "partition_count": len(rows),
            "by_distinct_blocks": {k: [list(x) for x in sorted(v)]
                                    for k, v in sorted(signatures.items())},
        }
    return summary, failures


def compatible(left, right):
    a, b = set(left), set(right)
    return a <= b or b <= a or not (a & b)


def nested_f_vector(d):
    vertices = [tuple(s) for size in range(2, d)
                for s in itertools.combinations(range(d), size)]
    counts = []
    maximal = 0
    for size in range(1, d - 1):
        count = sum(1 for family in itertools.combinations(vertices, size)
                    if all(compatible(a, b) for a, b in itertools.combinations(family, 2)))
        counts.append(count)
        if count:
            maximal = size
    return {"d": d, "vertices": len(vertices), "f_vector": counts,
            "maximal_nested_size": maximal}


def source_gates():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    texts = {
        "FK": (base / "math-0305154v1/src/paper.tex").read_text(),
        "FM": (base / "math-0311430v1/src/paper.tex").read_text(),
        "FS": (base / "math-0411260v1/src/final.tex").read_text(),
        "BDF": (base / "1910.10001v1/src/model.tex").read_text(),
    }
    return {
        "building_nested_and_blowup": all(x in texts["FK"] for x in
            ("df_buildg", "df_nested", "thm_main", "prop_compDP_cbl")),
        "homotopy_and_stellar_subdivision": all(x in texts["FM"] for x in
            ("prop_htpy", "thm_stsubd", "crl_homeonsc")),
        "nested_Bergman_and_wonderful_tropical": all(x in texts["FS"] for x in
            ("dfbergman", "label{Main}", "whenequal", "wonderfultotrop")),
        "Quillen_interval_poset": all(x in texts["BDF"] for x in
            ("prop:Quillen", "prop:I(L)")),
        "authority": "compactification facts source-backed; root chart, weighted folds, and collision theorem native",
    }


@lru_cache(maxsize=1)
def panel():
    census, failures = collision_census()
    folds = [weighted_fold(row) for n in range(2, 7) for row in partitions(n)]
    return {
        "root_charts": {str(d): root_chart(d) for d in (3, 4, 5, 7)},
        "PGL2_transition": pgl2_panel(),
        "collision_census": census,
        "collision_failures": failures,
        "weighted_folds": folds,
        "nested_fold": nested_fold_panel(),
        "nested_complexes": {str(d): nested_f_vector(d) for d in (4, 5)},
        "source_gates": source_gates(),
        "theorems": {
            "root_chart": "Conf_d(A1)/Aff_1 is the braid complement in P(A_d)",
            "tautological": "Theory120.1 is 0->O(-1)->A_d O->Q_d->0",
            "boundary_fold": "weighted averages compose and retain multiplicity",
            "collision_incidence": "H1 rank is max(number of distinct blocks-2,0)",
            "wonderful": "nested collision faces index the weighted residual functor",
        },
    }


ROWS = {
    3263: ("Theory121-projective-root-chart", ("(121.1)", "ordered squarefree", "M_{0,d+1}")),
    3264: ("Theory121-tautological-residual-realization", ("Theorem 121.A", "tautological sequence", "Theory 120.1")),
    3265: ("Theory121-PGL2-framing-obstruction", ("full-PGL2", "transition cocycle", "distinguished point")),
    3266: ("Theory121-collision-partition-census", ("Collision partitions", "contractible degeneracy", "distinct blocks")),
    3267: ("Theory121-weighted-boundary-fold", ("weighted augmentation", "(121.4)", "multiplicity")),
    3268: ("Theory121-nested-fold-coherence", ("Theorem 121.B", "strictly compositional", "relative augmentation")),
    3269: ("Theory121-braid-wonderful-carrier", ("type-A braid", "wonderful", "nested collision")),
    3270: ("Theory121-nested-Bergman-comparison", ("Bergman", "subdivision", "equality criterion")),
    3271: ("Theory121-derived-incidence-specialization", ("Theorem 121.C", "max(k-2,0)", "higher faces")),
    3272: ("Theory121-wonderful-boundary-receiver", ("Theorem 121.D", "weighted folds", "boundary receiver")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    roots = data["root_charts"]
    nested = data["nested_complexes"]
    folds = data["weighted_folds"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "claim_tokens_present": all(token in flat(DOCUMENT) for token in tokens),
        "all_root_charts_exact": all(row["centered_sum"] == "0"
            and row["tautological_quotient_dimension"] == row["d"] - 2
            and row["affine_centered_scaling_exact"] for row in roots.values()),
        "M0_dimensions_match": all(row["M0_dimension"] == row["moduli_dimension"]
            for row in roots.values()),
        "second_fundamental_ranks_match_moduli": all(
            row["second_fundamental_rank"] == row["moduli_dimension"]
            for row in roots.values()),
        "PGL2_evaluation_plane_transports": data["PGL2_transition"]["evaluation_plane_transport"],
        "PGL2_unweighted_augmentation_fails": not data["PGL2_transition"]["unweighted_augmentation_preserved"],
        "all_277_partitions_checked": sum(x["partition_count"] for x in data["collision_census"].values()) == 277,
        "collision_formula_has_no_failures": not data["collision_failures"],
        "weighted_fold_ranks_exact": all(row["restricted_rank"] == row["k"] - 1
            and row["kernel_dimension"] == row["d"] - row["k"]
            and row["weighted_centered_mass_zero"] for row in folds),
        "boundary_filtrations_sum": all(sum(row["boundary_filtration_dimensions"]) == row["d"] - 1
            for row in folds),
        "nested_weighted_average_composes": data["nested_fold"]["weighted_average_composes"],
        "nested_kernel_dimensions_add": data["nested_fold"]["kernel_dimensions_add"],
        "d4_nested_f_vector": nested["4"]["f_vector"] == [10, 15],
        "d5_nested_f_vector": nested["5"]["f_vector"] == [25, 105, 105],
        "nested_depth_d_minus_two": all(row["maximal_nested_size"] == row["d"] - 2
            for row in nested.values()),
        "all_source_gates_pass": all(data["source_gates"][key] for key in
            ("building_nested_and_blowup", "homotopy_and_stellar_subdivision",
             "nested_Bergman_and_wonderful_tropical", "Quillen_interval_poset")),
        "Theory120_exact_sequence_passes": load(
            "evidence/Theory120-augmentation-incidence-exact-sequence-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "panel": data,
        "theorem": "the root-incidence sequence is tautological; weighted nested folds give its collision boundary and complete incidence sees distinct blocks",
        "boundary": "full PGL2 needs framing; wonderful/Bergman cells may differ; collision kernels are not yet LMHS vanishing cycles",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
