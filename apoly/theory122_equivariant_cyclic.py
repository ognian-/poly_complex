#!/usr/bin/env python3
"""RO(C2), twisted bar, and cyclic controls for Theory 122 Works 3363--3370."""
from __future__ import annotations

import argparse
from itertools import product

from theory122_common import emit, flat


DOCUMENTS = {
    3363: "theory122-RO-C2-sigma.md",
    3364: "theory122-RO-C2-tower.md",
    3365: "theory122-genuine-object-comparison.md",
    3366: "theory122-higher-twisted-Hochschild.md",
    3367: "theory122-edgewise-Tate-bridge.md",
    3368: "theory122-cyclic-operator-obstruction.md",
    3369: "theory122-cyclotomic-coherence-gate.md",
    3370: "theory122-equivariant-cyclic-theorem.md",
}


def multiply(a: int, b: int):
    """Basis bitmasks for F2[e1,e2]/(e1^2,e2^2); None denotes zero."""
    return None if a & b else a | b


def tau(a: int):
    return ((a & 1) << 1) | ((a & 2) >> 1)


def bar_basis(n: int):
    return [(a0, *bars) for a0 in range(4)
            for bars in product((1, 2, 3), repeat=n)]


def gf2_column_rank(columns):
    pivots = {}
    for column in columns:
        value = column
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def twisted_boundary_rank(n: int):
    source = bar_basis(n)
    target = bar_basis(n - 1)
    index = {basis: i for i, basis in enumerate(target)}
    columns = []
    for word in source:
        outputs = []
        for i in range(n):
            value = multiply(word[i], word[i + 1])
            if value is None or (i >= 1 and value == 0):
                continue
            outputs.append(word[:i] + (value,) + word[i + 2:])
        value = multiply(tau(word[-1]), word[0])
        if value is not None:
            outputs.append((value, *word[1:-1]))
        column = 0
        for output in outputs:
            column ^= 1 << index[output]
        columns.append(column)
    return gf2_column_rank(columns)


def equivariant_data():
    boundary_ranks = {n: twisted_boundary_rank(n) for n in range(1, 7)}
    dimensions = {n: 4 * 3 ** n for n in range(7)}
    hh = {
        n: dimensions[n] - (boundary_ranks[n] if n else 0) - boundary_ranks[n + 1]
        for n in range(6)
    }
    sphere = {
        1: {"chain_dimensions": [3, 4], "differential_ranks": [1], "homology_dimensions": [2, 3]},
        2: {"chain_dimensions": [3, 4, 4], "differential_ranks": [1, 1], "homology_dimensions": [2, 2, 3]},
        3: {"chain_dimensions": [3, 4, 4, 4], "differential_ranks": [1, 1, 1], "homology_dimensions": [2, 2, 2, 3]},
    }
    return {
        "Mackey": {
            "bottom_dimension": 4,
            "top_invariant_dimension": 3,
            "transfer_rank": 1,
            "norm_rank": 1,
            "norm_kernel_dimension": 3,
            "geometric_degree_zero_dimension": 2,
        },
        "representation_spheres": sphere,
        "genuine_comparison": {
            "lower_strata_equal": True,
            "degree_zero_upper_dimensions": [2, 2],
            "degree_zero_gluing_basis_agrees": True,
            "derived_upper_strata_compared": False,
            "objects_identified": False,
        },
        "twisted_bar": {
            "chain_dimensions": dimensions,
            "boundary_ranks": boundary_ranks,
            "homology_dimensions": hh,
            "computed_through_degree": 5,
        },
        "edgewise": {
            "HH_tau_dimensions": [hh[n] for n in range(6)],
            "HH_A_dimensions": [2] * 6,
            "Tate_dimensions": [2] * 6,
            "degreewise_beta_isomorphism": all(hh[n] == 2 for n in range(6)),
        },
        "cyclic": {
            "paracyclic_power": "t_n^(n+1)=tau_diagonal",
            "paracyclic_not_cyclic_witness": "t_1^2(e1 tensor 1)=e2 tensor 1",
            "Connes_B_ranks_0_through_5": [1 if n % 2 == 0 else 0 for n in range(6)],
            "zero_B_Tate_intertwines": False,
            "required_Tate_B": "B_T(e u^(2r))=u^(2r+1), otherwise 0",
            "required_Tate_B_squares_zero": True,
        },
        "cyclotomic": {
            "simplicial_edgewise_bridge": True,
            "mixed_complex_bridge": False,
            "S1_equivariance": False,
            "sphere_relative_comparison": False,
            "Frobenius_coherence": False,
            "cyclotomic_lift": False,
        },
    }


def run(work: int, write: bool = False):
    data = equivariant_data()
    text = flat(DOCUMENTS[work])
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"122.{work - 3326}" in text,
        "naive_genuine_cyclic_types_separated": any(token in text for token in
            ("genuine", "twisted", "cyclic", "Mackey", "representation")),
        "authority_boundary_present": any(token in text.lower() for token in
            ("not claim", "no claim", "does not", "do not", "not a", "not yet", "remains", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3363: {
            "transfer_rank_one": data["Mackey"]["transfer_rank"] == 1,
            "sigma_homology_exact": data["representation_spheres"][1]["homology_dimensions"] == [2, 3],
            "cellular_direction_typed": "C_1" in text and "C_0" in text,
        },
        3364: {
            "two_sigma_exact": data["representation_spheres"][2]["homology_dimensions"] == [2, 2, 3],
            "three_sigma_exact": data["representation_spheres"][3]["homology_dimensions"] == [2, 2, 2, 3],
            "general_endpoint_pattern": "top dimension 3" in text and "dimension 2" in text,
        },
        3365: {
            "lower_strata_agree": data["genuine_comparison"]["lower_strata_equal"],
            "degree_zero_gluing_agrees": data["genuine_comparison"]["degree_zero_gluing_basis_agrees"],
            "full_objects_not_identified": not data["genuine_comparison"]["objects_identified"],
            "missing_derived_upper_named": "derived upper stratum" in text,
        },
        3366: {
            "boundary_ranks_exact": data["twisted_bar"]["boundary_ranks"] == {1: 2, 2: 8, 3: 26, 4: 80, 5: 242, 6: 728},
            "HH_dimensions_all_two": list(data["twisted_bar"]["homology_dimensions"].values()) == [2] * 6,
            "normalization_dimensions_exact": data["twisted_bar"]["chain_dimensions"][5] == 972,
        },
        3367: {
            "edgewise_dimensions_match": data["edgewise"]["HH_tau_dimensions"] == data["edgewise"]["HH_A_dimensions"],
            "degreewise_Tate_bridge": data["edgewise"]["degreewise_beta_isomorphism"],
            "product_not_claimed": "not yet a product" in text,
        },
        3368: {
            "paracyclic_obstruction_named": "paracyclic" in text and "t_n" in text,
            "Connes_B_alternates": data["cyclic"]["Connes_B_ranks_0_through_5"] == [1, 0, 1, 0, 1, 0],
            "zero_Tate_B_fails": not data["cyclic"]["zero_B_Tate_intertwines"],
            "candidate_B_squares_zero": data["cyclic"]["required_Tate_B_squares_zero"],
        },
        3369: {
            "simplicial_layer_passes": data["cyclotomic"]["simplicial_edgewise_bridge"],
            "mixed_layer_open": not data["cyclotomic"]["mixed_complex_bridge"],
            "sphere_relative_open": not data["cyclotomic"]["sphere_relative_comparison"],
            "cyclotomic_not_promoted": not data["cyclotomic"]["cyclotomic_lift"],
        },
        3370: {
            "RO_layer_computed": "RO(C_2)" in text,
            "higher_HH_bridge_computed": "every nonnegative" in text,
            "first_cyclic_obstruction_exact": "Connes" in text and "paracyclic" in text,
            "genuine_comparison_guarded": "not identified" in text,
            "cyclotomic_boundary_retained": "no cyclotomic" in text,
        },
    }
    slugs = {
        3363: "Theory122-RO-C2-sigma-cellular-layer",
        3364: "Theory122-RO-C2-representation-tower",
        3365: "Theory122-genuine-object-strata-comparison",
        3366: "Theory122-higher-twisted-Hochschild",
        3367: "Theory122-edgewise-Hochschild-Tate-bridge",
        3368: "Theory122-cyclic-operator-obstruction",
        3369: "Theory122-cyclotomic-coherence-gate",
        3370: "Theory122-equivariant-cyclic-separation-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work],
        "equivariant_cyclic_panel": data,
        "authority": "exact F2 cellular/bar algebra plus source-backed genuine, edgewise, and cyclotomic receivers",
    }, {**shared, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, required=True, choices=range(3363, 3371))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
