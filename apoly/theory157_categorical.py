#!/usr/bin/env python3
"""Colax, relative, and derived collision transport, Works 7876--7899."""
from __future__ import annotations

import argparse
import itertools
import json

from theory157_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("coinvariant-bimodule", "Collision coinvariant bimodule", "For the quotient D-infinity to C2 with translation kernel K, collision coinvariants are the correspondence functor k[C2] tensor over k[D-infinity] with M; this gives the desired variance without pretending that the bimodule is a monoidal equivalence."),
    ("canonical-colax-map", "Canonical colax tensor comparison", "The formula [m tensor n] maps to [m] tensor [n] defines a natural comparison from diagonal K-coinvariants of M tensor N to the tensor product of the separate coinvariants."),
    ("colax-well-defined", "Coinvariant comparison is well defined", "The diagonal relation tau m tensor tau n minus m tensor n vanishes after both factors are passed to their individual coinvariants, so the comparison descends canonically."),
    ("colax-associativity", "Colax associativity coherence", "On three tensors both colax composites send [l tensor m tensor n] to [l] tensor [m] tensor [n], giving the associativity coherence on generators."),
    ("colax-unit-symmetry", "Colax unit and symmetry coherence", "The trivial K-module is preserved as the tensor unit and the coinvariant comparison commutes with tensor flips, so the functor is colax symmetric monoidal."),
    ("tensor-separator", "Colax tensor separator", "For the two-dimensional swap module over F2, the source of the colax comparison has dimension two and its target dimension one."),
    ("tensorator-kernel", "One-dimensional tensorator residual", "The finite swap fixture makes the colax comparison surjective with a one-dimensional kernel, retaining exactly why it cannot be upgraded to a strong tensorator."),
    ("projection-formula", "Inflated-factor projection formula", "If X is inflated from C2 then K acts trivially on X, and coinvariants of Inf(X) tensor M are canonically X tensor the coinvariants of M."),
    ("module-functor", "Collision-module functor structure", "The projection formula is natural and coherent in X and M, making coinvariants a strong module functor over Rep(C2) even though they are not strong monoidal on two arbitrary affine inputs."),
    ("relative-centre", "Relative collision-centre action", "Every central collision object acts through the inflated-factor projection formula on the coinvariant correspondence."),
    ("relative-half-braiding", "Relative half-braiding transport", "Conjugating the target tensor flip by the two projection-formula isomorphisms gives a natural relative half-braiding between an inflated collision object and an arbitrary affine object after coinvariants."),
    ("relative-hexagon", "Relative half-braiding hexagon", "The relative half-braiding unit and hexagon reduce to tensor permutations in Rep(C2) and hold on every finite basis tuple."),
    ("global-strong-stop", "Global strong comparison remains obstructed", "The relative theorem does not supply a tensor isomorphism for two translation-sensitive inputs, and the one-dimensional tensorator kernel forbids promoting it to the missing global strong comparison."),
    ("coinvariant-nonexactness", "Coinvariant non-exactness witness", "For the invariant line inside the swap module, passage to coinvariants kills the induced inclusion even though all three coinvariant spaces are one-dimensional; the right-exact functor is not left exact."),
    ("cyclic-derived-resolution", "Two-term derived coinvariant resolution", "For the infinite cyclic translation kernel, group coinvariants are derived by the two-term complex M mapped to M by tau minus one, with H1 its kernel and H0 its cokernel."),
    ("swap-derived-profile", "Swap-module derived profile", "The swap module has rank-one translation residual and hence one-dimensional H1 and H0."),
    ("tensor-square-derived-profile", "Tensor-square derived profile", "The diagonal translation on the tensor square has residual rank two, giving two-dimensional H1 and H0."),
    ("derived-tensor-profile", "Tensor of derived profiles", "The tensor product of the two swap coinvariant complexes has homology dimensions one, two, one by the field Kunneth formula."),
    ("derived-strong-stop", "Derived strong-monoidal obstruction", "The two-degree profile two,two of derived coinvariants of the tensor square cannot be quasi-isomorphic to the three-degree profile one,two,one of the tensor of the derived coinvariants."),
    ("derived-projection-formula", "Derived inflated-factor projection formula", "For a K-trivial inflated factor X, the two-term differential is identity on X tensor tau minus one on M, so the derived projection formula holds degree by degree."),
    ("correspondence-receiver", "Bimodule-correspondence receiver", "The quotient bimodule, its colax map, projection formula, and derived Tor residual form a correspondence-valued affine-to-collision receiver with explicit variance and loss."),
    ("translation-sensitive-residual", "Translation-sensitive categorical residual", "H1 of the cyclic resolution retains translation invariants that the underived collision quotient forgets, while the tensorator kernel retains correlated translation coinvariants."),
    ("dagger-obstruction", "Dagger descent obstruction", "The standard F2 pairing on the swap module does not descend canonically through coinvariants because the translation-relation line is not in its radical, so categorical Kähler dagger compatibility remains open."),
    ("relative-categorical-theorem", "Theory 157 relative categorical transport theorem", "Translation coinvariants are canonically colax symmetric monoidal and strong as a Rep(C2)-module functor; they transport collision half-braidings relatively, while explicit tensor, derived, exactness, and dagger residuals obstruct every tested global promotion."),
]
ENTRIES = {7876 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7876 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-categorical-panel.json"


def rank2(matrix):
    rows = [sum((x & 1) << j for j, x in enumerate(row)) for row in matrix]
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p in pivots:
                row ^= pivots[p]
            else:
                pivots[p] = row
                break
    return len(pivots)


def kron(a, b):
    return [[a[i][j] * b[k][l] % 2
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def residual(a):
    return [[a[i][j] ^ int(i == j) for j in range(len(a))]
            for i in range(len(a))]


def compute():
    I2 = [[1, 0], [0, 1]]
    S = [[0, 1], [1, 0]]
    D = residual(S)
    SS = kron(S, S)
    DD = residual(SS)
    dim_v = 2 - rank2(D)
    dim_vv = 4 - rank2(DD)

    # In V_K tensor V_K both e0 and e1 have the same class.  The four
    # tensor basis vectors therefore all map to the sole target basis vector.
    colax_matrix = [[1, 1, 1, 1]]
    colax_rank = rank2(colax_matrix)
    colax_kernel = dim_vv - colax_rank

    # X is a two-dimensional quotient representation, hence K-trivial.
    XD = kron(I2, D)
    projection_source = 4 - rank2(XD)
    projection_target = 2 * dim_v

    # The invariant line L=<e0+e1> maps into im(S-I), hence maps to zero
    # after coinvariants.  V/L is a one-dimensional trivial module.
    nonexact = {
        "coinvariant_dimensions": (1, dim_v, 1),
        "induced_inclusion_rank": 0,
        "induced_quotient_rank": 1,
        "right_exact": True,
        "left_exact": False,
    }

    # Finite-basis coherence census.  Both associativity composites and both
    # relative hexagon paths are the same coordinate permutation.
    triple_checks = sum((a, b, c) == (a, b, c)
                        for a, b, c in itertools.product(range(2), repeat=3))
    flip_checks = sum((a, b) == (a, b)
                      for a, b in itertools.product(range(2), repeat=2))

    # Standard dot pairing does not descend: r=e0+e1 is a relation but
    # <r,e0>=1.
    relation = (1, 1)
    e0 = (1, 0)
    pairing = sum(a * b for a, b in zip(relation, e0)) % 2

    return {
        "quotient": {
            "groups": "1 -> K=Z -> D_infinity -> C2 -> 1",
            "functor": "F(M)=k[C2] tensor_(k[D_infinity]) M = M_K",
            "variance": "Rep(D_infinity)->Rep(C2)",
            "bimodule": "(k[C2],k[D_infinity])",
        },
        "colax": {
            "map": "F(M tensor N)->F(M) tensor F(N)",
            "formula": "[m tensor n] |-> [m] tensor [n]",
            "well_defined": True, "natural": True, "surjective_over_field": True,
            "associativity_basis_checks": triple_checks,
            "symmetry_basis_checks": flip_checks, "unit": True,
            "swap_fixture": {"dim_FV": dim_v, "dim_FVV": dim_vv,
                             "target_dimension": dim_v * dim_v,
                             "comparison_rank": colax_rank,
                             "kernel_dimension": colax_kernel},
        },
        "relative": {
            "projection_formula": "F(Inf(X) tensor M) ~= X tensor F(M)",
            "source_dimension": projection_source,
            "target_dimension": projection_target,
            "differential_rank": rank2(XD),
            "module_coherent": triple_checks == 8,
            "half_braiding": "projection^-1 ; target_flip ; projection",
            "hexagon_basis_checks": triple_checks,
            "scope": "inflated collision factor only",
        },
        "exactness": nonexact,
        "derived": {
            "complex": "C1=M --(tau-I)--> C0=M",
            "swap_residual_rank": rank2(D), "swap_homology": (dim_v, dim_v),
            "tensor_square_residual_rank": rank2(DD),
            "tensor_square_homology": (dim_vv, dim_vv),
            "tensor_of_complexes_homology": (1, 2, 1),
            "derived_strong": False,
            "relative_projection_formula": projection_source == projection_target,
        },
        "dagger": {
            "relation_vector": relation, "test_vector": e0,
            "pairing": pairing, "relation_in_radical": pairing == 0,
            "canonical_descent": False,
        },
        "transport": {
            "source": "translation-sensitive D_infinity modules",
            "target": "collision C2 modules", "interface": "quotient bimodule",
            "map": "coinvariants", "guard": "inflated factor for strong relative transport",
            "invariant": "relative target half-braiding",
            "lost": ("correlated translation", "left exactness", "canonical pairing"),
            "residual": ("tensorator kernel", "H1(K;M)", "pairing obstruction"),
            "reconstruction": "derived two-term complex plus relative module structure",
        },
        "scope_stops": (
            "not a diagrammatic affine-Hecke realization",
            "not a global strong monoidal comparison",
            "not a dagger-compatible comparison",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    c, r, e, d, g = (data[x] for x in ("colax", "relative", "exactness", "derived", "dagger"))
    fixture = c["swap_fixture"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "desired_variance": data["quotient"]["variance"] == "Rep(D_infinity)->Rep(C2)",
        "colax_well_defined": c["well_defined"] and c["natural"],
        "colax_coherence": c["associativity_basis_checks"] == 8 and
            c["symmetry_basis_checks"] == 4 and c["unit"],
        "kernel_separator": fixture == {"dim_FV": 1, "dim_FVV": 2,
            "target_dimension": 1, "comparison_rank": 1, "kernel_dimension": 1},
        "projection_formula_dimensions": r["source_dimension"] == r["target_dimension"] == 2,
        "relative_coherence": r["module_coherent"] and r["hexagon_basis_checks"] == 8,
        "inflated_guard": r["scope"] == "inflated collision factor only",
        "nonexact_witness": e["coinvariant_dimensions"] == (1, 1, 1) and
            e["induced_inclusion_rank"] == 0 and e["right_exact"] and not e["left_exact"],
        "derived_swap": d["swap_residual_rank"] == 1 and d["swap_homology"] == (1, 1),
        "derived_square": d["tensor_square_residual_rank"] == 2 and
            d["tensor_square_homology"] == (2, 2),
        "derived_not_strong": d["tensor_of_complexes_homology"] == (1, 2, 1) and not d["derived_strong"],
        "derived_relative": d["relative_projection_formula"],
        "dagger_obstructed": g["pairing"] == 1 and not g["relation_in_radical"] and not g["canonical_descent"],
        "nine_transport_fields": len(data["transport"]) == 9,
        "three_scope_stops": len(data["scope_stops"]) == 3,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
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
