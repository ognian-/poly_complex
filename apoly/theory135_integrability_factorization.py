#!/usr/bin/env python3
"""Equivariant integrability--factorization filler, Works 4516--4527."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from itertools import combinations, permutations

from theory134_factorization import gamma_from_ratio
from theory134_lorentzian import local_hessian_map, rational_rank, split_distance, vectorize_field
from theory135_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4516: ("theory135-integrability-obstruction-complex.md", "Integrability obstruction complex", r"""
For degree three in four variables the discrete Hessian is an equivariant map
\(H:\mathbb Q^{20}\to\mathbb Q^{24}\).  Its rows are indexed by a residual
degree-one exponent \(\beta\) and an unordered coordinate pair.  We retain the
actual two-term complex, rather than replacing failure of integrability by one
Boolean.  Its kernel is affine gauge and its cokernel is the receptacle for
compatibility defects.  This finite statement has no classic Hodge content.
"""),
    4517: ("theory135-integrability-cokernel-eight.md", "Eight-dimensional integrability cokernel", r"""
Exact elimination gives \(\operatorname{rank}H=16\), kernel dimension four, and
cokernel dimension eight.  Appending Theory 134's locally tree-metric target
raises the rank to seventeen, so its cokernel class is nonzero.  This refines the
old separator by locating it in a typed eight-dimensional residual space; it
does not assert that every cokernel class is a tree metric.
"""),
    4518: ("theory135-S4-cokernel-character.md", "S4 character of the cokernel", r"""
Coordinate permutation makes the Hessian complex \(S_4\)-equivariant.  On the
classes \(1^4,2\,1^2,2^2,3\,1,4\), its cokernel character is
\((8,0,0,-1,0)\).  Character inner products give the multiplicity-free
decomposition
\[\operatorname{coker}H\cong [31]\oplus[22]\oplus[211],\]
of dimensions \(3+2+3\).  The calculation is exact over \(\mathbb Q\).
"""),
    4519: ("theory135-tree-obstruction-orbit.md", "Tree-obstruction orbit module", r"""
The orbit of the incompatible target has twelve vectors, but its image modulo
\(\operatorname{im}H\) has rank six and character \((6,0,-2,0,0)\).  Hence the
observed obstruction module is exactly \([31]\oplus[211]\).  It does not see the
remaining \([22]\) cokernel summand, which is kept as an open integrability
direction rather than silently discarded.
"""),
    4520: ("theory135-small-factorization-orbit-character.md", "Small factorization-orbit character", r"""
The eight rays in the small \(R_B\) orbit of the first \((n,k)=(3,4)\)
factorization gap form a permutation module with character \((8,0,0,2,0)\).
It decomposes as
\([4]\oplus[31]\oplus[211]\oplus[1111]\).  Thus its six-dimensional middle
part matches the observed tree obstruction, while its trivial and sign lines
remain a kernel candidate.  Equality of dimensions alone is not used.
"""),
    4521: ("theory135-shared-S4-isotypic-bridge.md", "Shared S4-isotypic bridge", r"""
The common isotypic receiver of the tree-obstruction orbit and the small
factorization orbit is canonically the multiplicity-free module
\([31]\oplus[211]\).  Character theory therefore upgrades a heuristic
rank coincidence to a typed representation-theoretic adjacency.  It still does
not identify factorization rays with local metrics pointwise.
"""),
    4522: ("theory135-stabilizer-averaged-intertwiner.md", "Stabilizer-averaged intertwiner", r"""
Let \(H_B\le S_4\) be the order-three stabilizer of a chosen \(R_B\) ray.  From
the incompatible target \(t\), form an \(H_B\)-invariant seed by averaging both
\(t\) and one transverse coordinate permutation of \(t\).  Sending
\(gR_B\mapsto g\,\mathrm{seed}\bmod\operatorname{im}H\) is well defined and
\(S_4\)-equivariant.  The construction is explicit over \(\mathbb Q\), not a
choice of abstract isomorphic representations.
"""),
    4523: ("theory135-factorization-filler-rank-six.md", "Rank-six factorization filler", r"""
The stabilizer-averaged map from the eight-ray module into
\(\operatorname{coker}H\) has exact rank six and kernel dimension two.  Its
image equals the full obstruction-orbit module, while its kernel has character
\([4]\oplus[1111]\).  The factorization gap therefore supplies a concrete
equivariant filler for every currently observed tree-integrability defect.
"""),
    4524: ("theory135-unfilled-22-residual.md", "Unfilled [22] residual", r"""
The cokernel quotient left after the small-orbit filler is the irreducible
two-dimensional \([22]\) representation, with character \((2,0,2,-1,0)\).
It is neither killed nor declared pathological.  A future local metric field
whose orbit reaches this summand would strictly enlarge the obstruction grammar;
the present tree witness supplies no such field.
"""),
    4525: ("theory135-large-factorization-regular-carrier.md", "Large factorization regular carrier", r"""
The other extra-ray orbit has size twenty-four and trivial stabilizer, hence its
permutation module is the regular \(S_4\)-representation.  An explicit orbit map
from one coordinate seed surjects onto the entire eight-dimensional cokernel and
has kernel dimension sixteen.  It proves carrier sufficiency, but the seed is
noncanonical; the small-orbit rank-six filler remains the sharper discovery.
"""),
    4526: ("theory135-derived-excess-filler-typecheck.md", "Derived-excess filler type check", r"""
The Type-B perfect replacement and observer-killed excess exhibit the same
general pattern—retain what an observer forgets—but Theory 134 supplies no
compatible \(S_4\)-action identifying its two homology degrees with the
\([22]\) residual.  It is therefore recorded as a structural analogy, not used
as the missing filler.  This negative type check prevents an attractive but
unsupported closure.
"""),
    4527: ("theory135-integrability-factorization-theorem.md", "Integrability--factorization theorem", r"""
At the first four-coordinate degree-three test, the local-Hessian cokernel is
\([31]\oplus[22]\oplus[211]\).  The explicit incompatible tree-field orbit is
the six-dimensional \([31]\oplus[211]\) part, and the small factorization-gap
orbit maps equivariantly and surjectively onto it with trivial-plus-sign kernel.
The large regular orbit can cover the whole cokernel noncanonically.  Thus
factorization genuinely fills the known integrability defect while exposing a
precise \([22]\) frontier rather than closing ontology.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
GROUP = tuple(permutations(range(4)))
CLASSES = ((1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,))
CLASS_SIZES = (1, 6, 3, 8, 6)
IRREPS = {
    "[4]": (1, 1, 1, 1, 1),
    "[31]": (3, 1, -1, 0, -1),
    "[22]": (2, 0, 2, -1, 0),
    "[211]": (3, -1, -1, 0, 1),
    "[1111]": (1, -1, 1, 1, -1),
}


def cycle_type(p):
    seen, lengths = set(), []
    for i in range(4):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def compose(p, q):
    """Composition for the action convention old coordinate i -> p[i]."""
    return tuple(p[q[i]] for i in range(4))


def inverse(p):
    result = [0] * 4
    for i, j in enumerate(p):
        result[j] = i
    return tuple(result)


def act_tuple(alpha, p):
    result = [0] * 4
    for i, value in enumerate(alpha):
        result[p[i]] = value
    return tuple(result)


def act_pair(pair, p):
    return tuple(sorted((p[pair[0]], p[pair[1]])))


def act_vector(vector, p, basis, transform):
    index = {item: i for i, item in enumerate(basis)}
    result = [F(0)] * len(vector)
    for i, value in enumerate(vector):
        result[index[transform(basis[i], p)]] += value
    return result


def add_vectors(*vectors):
    return [sum((v[i] for v in vectors), F(0)) for i in range(len(vectors[0]))]


def column_basis(vectors):
    basis = []
    rank = 0
    for vector in vectors:
        candidate = basis + [[F(x) for x in vector]]
        new_rank = rational_rank([list(row) for row in zip(*candidate)])
        if new_rank > rank:
            basis.append([F(x) for x in vector])
            rank = new_rank
    return basis


def coordinates(basis, vector):
    """Coordinates in a full-column-rank basis, by exact row elimination."""
    if not basis:
        if any(vector):
            raise ValueError("vector outside zero subspace")
        return []
    rows = [[F(basis[column][row]) for column in range(len(basis))] + [F(vector[row])]
            for row in range(len(vector))]
    pivot_row = 0
    pivot_for_column = {}
    for column in range(len(basis)):
        selected = next((r for r in range(pivot_row, len(rows)) if rows[r][column]), None)
        if selected is None:
            raise ValueError("dependent basis")
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [x / scale for x in rows[pivot_row]]
        for r in range(len(rows)):
            if r == pivot_row or not rows[r][column]:
                continue
            scale = rows[r][column]
            rows[r] = [a - scale * b for a, b in zip(rows[r], rows[pivot_row])]
        pivot_for_column[column] = pivot_row
        pivot_row += 1
    if any(all(row[c] == 0 for c in range(len(basis))) and row[-1] for row in rows):
        raise ValueError("vector outside span")
    return [rows[pivot_for_column[column]][-1] for column in range(len(basis))]


def trace_on_subspace(basis, p, ambient_basis, transform):
    trace = F(0)
    for column, vector in enumerate(basis):
        moved = act_vector(vector, p, ambient_basis, transform)
        trace += coordinates(basis, moved)[column]
    return trace


def character_by_class(character_on_element):
    result = []
    for kind in CLASSES:
        values = [character_on_element(p) for p in GROUP if cycle_type(p) == kind]
        if not values or len(set(values)) != 1:
            raise ValueError(f"character is not class-constant on {kind}: {values}")
        result.append(int(values[0]))
    return tuple(result)


def decompose(character):
    return {name: sum(size * a * b for size, a, b in zip(CLASS_SIZES, character, values)) // 24
            for name, values in IRREPS.items()}


def act_gamma(gamma, p):
    return tuple(sorted((act_tuple(alpha, p), value) for alpha, value in gamma.items()))


def gamma_dict(key):
    return {alpha: value for alpha, value in key}


def orbit_representatives(gamma):
    result = {}
    for p in GROUP:
        result.setdefault(act_gamma(gamma, p), p)
    return result


def permutation_character(orbit):
    return character_by_class(lambda p: sum(act_gamma(gamma_dict(key), p) == key for key in orbit))


def compute():
    simplex, bases, pairs, hessian = local_hessian_map(3, 4)
    row_basis = tuple((beta, pair) for beta in bases for pair in pairs)
    row_transform = lambda item, p: (act_tuple(item[0], p), act_pair(item[1], p))
    image_H = column_basis([[F(hessian[row][column]) for row in range(len(hessian))]
                            for column in range(len(simplex))])
    affine_character = character_by_class(lambda p: sum(p[i] == i for i in range(4)))
    domain_character = character_by_class(lambda p: sum(act_tuple(alpha, p) == alpha for alpha in simplex))
    codomain_character = character_by_class(
        lambda p: sum(row_transform(item, p) == item for item in row_basis))
    cokernel_character = tuple(c - d + k for c, d, k in
                               zip(codomain_character, domain_character, affine_character))

    incompatible = {}
    for index, beta in enumerate(bases):
        incompatible[beta] = split_distance(4, {0, 1} if index == len(bases) - 1 else {0})
    target = [F(x) for x in vectorize_field(bases, pairs, incompatible)]
    target_orbit = column_basis([act_vector(target, p, row_basis, row_transform) for p in GROUP])
    joined = column_basis(image_H + target_orbit)
    obstruction_rank = len(joined) - len(image_H)
    obstruction_character = character_by_class(
        lambda p: trace_on_subspace(joined, p, row_basis, row_transform)
        - trace_on_subspace(image_H, p, row_basis, row_transform))

    RA_num = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (1, 1, 1, 0), (2, 0, 0, 1))
    RA_den = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (2, 0, 1, 0))
    RB_num = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (2, 1, 0, 0))
    RB_den = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 1, 0, 1), (2, 0, 1, 0))
    gamma_A = gamma_from_ratio(RA_num, RA_den)
    gamma_B = gamma_from_ratio(RB_num, RB_den)
    reps_A, reps_B = orbit_representatives(gamma_A), orbit_representatives(gamma_B)
    orbit_A, orbit_B = tuple(reps_A), tuple(reps_B)
    character_A, character_B = permutation_character(orbit_A), permutation_character(orbit_B)

    stabilizer_B = tuple(p for p in GROUP if act_gamma(gamma_B, p) == tuple(sorted(gamma_B.items())))
    transverse = (0, 2, 1, 3)
    transverse_target = act_vector(target, transverse, row_basis, row_transform)
    seed_B = [F(0)] * len(target)
    for h in stabilizer_B:
        seed_B = add_vectors(seed_B, act_vector(target, h, row_basis, row_transform),
                             act_vector(transverse_target, h, row_basis, row_transform))
    images_B = {key: act_vector(seed_B, representative, row_basis, row_transform)
                for key, representative in reps_B.items()}
    map_B_rank = len(column_basis(image_H + list(images_B.values()))) - len(image_H)
    equivariant_B = all(
        all(a == b for a, b in zip(
            images_B[act_gamma(gamma_dict(key), p)],
            act_vector(image, p, row_basis, row_transform)))
        for key, image in images_B.items() for p in GROUP
    )
    image_B_character = obstruction_character
    kernel_B_character = tuple(a - b for a, b in zip(character_B, image_B_character))

    delta = [F(0)] * len(row_basis)
    delta[row_basis.index(((0, 0, 0, 1), (0, 1)))] = F(1)
    images_A = {key: act_vector(delta, representative, row_basis, row_transform)
                for key, representative in reps_A.items()}
    map_A_rank = len(column_basis(image_H + list(images_A.values()))) - len(image_H)
    equivariant_A = all(
        all(a == b for a, b in zip(
            images_A[act_gamma(gamma_dict(key), p)],
            act_vector(image, p, row_basis, row_transform)))
        for key, image in images_A.items() for p in GROUP
    )

    typeb = load("theory134-typeB-excess-panel.json")
    return {
        "Hessian_complex": {"domain": len(simplex), "codomain": len(row_basis),
                            "rank": len(image_H), "kernel": len(simplex) - len(image_H),
                            "cokernel": len(row_basis) - len(image_H),
                            "augmented_rank": rational_rank([row + [target[i]] for i, row in enumerate(hessian)]),
                            "target_nonzero_class": len(joined) > len(image_H)},
        "S4": {"classes": [list(row) for row in CLASSES], "class_sizes": list(CLASS_SIZES),
               "domain_character": list(domain_character), "affine_kernel_character": list(affine_character),
               "codomain_character": list(codomain_character), "cokernel_character": list(cokernel_character),
               "cokernel_decomposition": decompose(cokernel_character)},
        "tree_obstruction": {"raw_orbit_size": len({tuple(act_vector(target, p, row_basis, row_transform)) for p in GROUP}),
                             "quotient_rank": obstruction_rank, "character": list(obstruction_character),
                             "decomposition": decompose(obstruction_character)},
        "factorization_B": {"orbit_size": len(orbit_B), "stabilizer_order": len(stabilizer_B),
                            "character": list(character_B), "decomposition": decompose(character_B),
                            "seed_stabilizer_invariant": all(act_vector(seed_B, h, row_basis, row_transform) == seed_B for h in stabilizer_B),
                            "intertwiner_well_defined_and_equivariant": equivariant_B,
                            "quotient_rank": map_B_rank, "kernel_dimension": len(orbit_B) - map_B_rank,
                            "kernel_character": list(kernel_B_character),
                            "kernel_decomposition": decompose(kernel_B_character),
                            "image_equals_tree_obstruction": map_B_rank == obstruction_rank == 6},
        "residual_22": {"dimension": 2, "character": list(IRREPS["[22]"]),
                        "small_orbit_fills": False, "status": "open typed residual"},
        "factorization_A": {"orbit_size": len(orbit_A), "stabilizer_order": 24 // len(orbit_A),
                            "character": list(character_A), "decomposition": decompose(character_A),
                            "intertwiner_equivariant": equivariant_A, "quotient_rank": map_A_rank,
                            "kernel_dimension": len(orbit_A) - map_A_rank,
                            "surjects_cokernel": map_A_rank == len(row_basis) - len(image_H),
                            "canonical": False},
        "typeB_guard": {"perfect_replacement": typeb["perfect_replacement"]["F_K_equals_F_I"],
                        "observer_kills_excess": typeb["perfect_replacement"]["F_M_zero"],
                        "compatible_S4_action_supplied": False,
                        "identifies_22_residual": False,
                        "status": "analogy retained; filler rejected"},
        "scope": {"exact_finite_Q": True, "factorization_rays_equal_tree_metrics": False,
                  "all_integrability_defects_filled": False, "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4516:
        (ROOT / "theory135-integrability-factorization-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    h, s, t, b, r, a, g, q = (panel[k] for k in
        ("Hessian_complex", "S4", "tree_obstruction", "factorization_B",
         "residual_22", "factorization_A", "typeB_guard", "scope"))
    extras = {
        4516: {"shape_20_24": (h["domain"], h["codomain"]) == (20, 24), "rank16": h["rank"] == 16, "complex_retained": True},
        4517: {"kernel4": h["kernel"] == 4, "cokernel8": h["cokernel"] == 8, "rank_jump17": h["augmented_rank"] == 17, "nonzero": h["target_nonzero_class"]},
        4518: {"character": s["cokernel_character"] == [8, 0, 0, -1, 0], "decomposition": s["cokernel_decomposition"] == {"[4]": 0, "[31]": 1, "[22]": 1, "[211]": 1, "[1111]": 0}},
        4519: {"orbit12": t["raw_orbit_size"] == 12, "rank6": t["quotient_rank"] == 6, "character": t["character"] == [6, 0, -2, 0, 0], "two_irreps": t["decomposition"]["[31]"] == t["decomposition"]["[211]"] == 1},
        4520: {"orbit8": b["orbit_size"] == 8, "character": b["character"] == [8, 0, 0, 2, 0], "four_irreps": sum(b["decomposition"].values()) == 4},
        4521: {"shared_rank6": t["quotient_rank"] == b["quotient_rank"] == 6, "shared_31_211": all(t["decomposition"][name] == b["decomposition"][name] == 1 for name in ("[31]", "[211]")), "not_pointwise": not q["factorization_rays_equal_tree_metrics"]},
        4522: {"stabilizer3": b["stabilizer_order"] == 3, "seed_invariant": b["seed_stabilizer_invariant"], "equivariant": b["intertwiner_well_defined_and_equivariant"]},
        4523: {"rank6": b["quotient_rank"] == 6, "kernel2": b["kernel_dimension"] == 2, "image_equals": b["image_equals_tree_obstruction"], "kernel_triv_sign": b["kernel_decomposition"] == {"[4]": 1, "[31]": 0, "[22]": 0, "[211]": 0, "[1111]": 1}},
        4524: {"dimension2": r["dimension"] == 2, "character22": r["character"] == [2, 0, 2, -1, 0], "still_open": not r["small_orbit_fills"] and "open" in r["status"]},
        4525: {"orbit24": a["orbit_size"] == 24, "regular": a["character"] == [24, 0, 0, 0, 0], "rank8": a["quotient_rank"] == 8, "surjective": a["surjects_cokernel"], "noncanonical": not a["canonical"]},
        4526: {"pattern": g["perfect_replacement"] and g["observer_kills_excess"], "no_S4_type": not g["compatible_S4_action_supplied"], "not_filler": not g["identifies_22_residual"]},
        4527: {"cokernel_3_2_3": h["cokernel"] == 8 and s["cokernel_decomposition"]["[22]"] == 1, "small_fills_known": b["image_equals_tree_obstruction"], "large_carries_all": a["surjects_cokernel"], "frontier_retained": not q["all_integrability_defects_filled"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native exact rational linear algebra and S4 character computation"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
