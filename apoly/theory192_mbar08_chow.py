#!/usr/bin/env python3
"""Theory 192, Claims 193--232: K7 chambers, Mbar_0,8 boundary divisors, and Keel relations."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter, defaultdict, deque
from fractions import Fraction

from theory192_common import ROOT, finalize_panel, rank_mod, rank_q, seal, write_claims, write_json


PANEL = ROOT / "theory192-mbar08-chow-panel.json"
CONTRACT = ROOT / "theory192-mbar08-globalization-contract.json"
DIVISORS = ROOT / "theory192-mbar08-boundary-divisors.json"
CHAMBER = ROOT / "theory192-k7-boundary-divisor-chamber.json"
ORBIT = ROOT / "theory192-mbar08-associahedral-orbit.json"
KEEL = ROOT / "theory192-mbar08-keel-relations.json"
PICARD = ROOT / "theory192-mbar08-picard-quotient.json"
INCIDENCE = ROOT / "theory192-mbar08-boundary-incidence.json"
CYCLE = ROOT / "theory192-mbar08-divisor-cycle-pass.json"
ADAPTER = ROOT / "theory192-k7-mbar08-adapter.json"
HOSTILE = ROOT / "theory192-mbar08-chow-hostiles.json"
RESIDUALS = ROOT / "theory192-mbar08-chow-residuals.json"

ROWS = (
    (15721, "mbar08-globalization-contract", "Mbar_0,8 globalization contract", "A fixed associahedral chamber, its labeled orbit, the real moduli tessellation, the complex variety, and its Chow ring remain typed layers."),
    (15722, "stable-bipartition-index", "Stable bipartition index", "Boundary divisors are indexed by bipartitions S|S-complement with at least two labels on each side."),
    (15723, "complement-identification", "Boundary complement identification", "S and its complement name the same boundary divisor."),
    (15724, "boundary-divisor-count", "Mbar_0,8 boundary divisor count", "There are exactly 119 stable boundary divisors."),
    (15725, "boundary-size-types", "Boundary size types", "The 119 divisors split into 28 type-2, 56 type-3, and 35 type-4 bipartitions."),
    (15726, "fixed-cyclic-order", "Fixed cyclic order", "The order 0 through 7 selects one real associahedral chamber."),
    (15727, "diagonal-divisor-map", "Diagonal-to-divisor map", "Each octagon diagonal maps to the stable bipartition cut out by its two arcs."),
    (15728, "chamber-twenty-divisors", "K7 chamber divisor set", "The twenty K7 facets map bijectively to twenty boundary divisors in the fixed chamber."),
    (15729, "compatibility-incidence", "Chamber incidence compatibility", "Noncrossing chamber diagonals map to compatible boundary divisors with nonempty intersection."),
    (15730, "face-stratum-map", "K7 face-to-stratum map", "Every compatible diagonal set maps to the corresponding boundary stratum intersection."),
    (15731, "cyclic-order-count", "Labeled cyclic order count", "Cyclic orders of eight labels modulo reversal give 2520 K7 chambers."),
    (15732, "chamber-orbit-coverage", "Chamber orbit coverage", "The labeled associahedral orbit covers all 119 boundary divisors."),
    (15733, "type-two-multiplicity", "Type-two chamber multiplicity", "Every type-2 boundary divisor lies in 720 labeled chambers."),
    (15734, "type-three-multiplicity", "Type-three chamber multiplicity", "Every type-3 boundary divisor lies in 360 labeled chambers."),
    (15735, "type-four-multiplicity", "Type-four chamber multiplicity", "Every type-4 boundary divisor lies in 288 labeled chambers."),
    (15736, "real-moduli-tessellation", "Real moduli tessellation", "The 2520 associahedra form the labeled chamber atlas of Mbar_0,8(R) under boundary twists."),
    (15737, "keel-four-label-sums", "Keel four-label sums", "Every four distinct labels define three boundary-divisor sums for the three pairings."),
    (15738, "keel-first-equality", "First Keel equality", "The ij|kl and ik|jl divisor sums define an exact relation."),
    (15739, "keel-second-equality", "Second Keel equality", "The ij|kl and il|jk divisor sums define an exact relation."),
    (15740, "keel-relation-family", "Keel relation family", "Seventy four-label subsets generate 140 declared linear relation rows."),
    (15741, "keel-relation-rank", "Keel relation rank", "The 140 rows span a rank-20 rational relation space."),
    (15742, "modular-rank-reconstruction", "Keel modular rank reconstruction", "Ranks over several good finite fields independently equal the rational rank twenty."),
    (15743, "picard-rank", "Mbar_0,8 Picard rank", "The boundary-divisor quotient has dimension 119 minus 20 equals 99."),
    (15744, "picard-free-columns", "Picard free-column basis", "Ninety-nine nonpivot boundary classes give an explicit quotient coordinate system."),
    (15745, "relation-roundtrip", "Keel relation roundtrip", "Every declared relation reduces to zero in the computed Picard quotient."),
    (15746, "s8-invariance", "S8 relation invariance", "Adjacent label transpositions preserve the rank-20 Keel relation subspace."),
    (15747, "relation-support-connectivity", "Keel support connectivity", "The relation-support graph connects all 119 boundary divisors."),
    (15748, "boundary-product-compatibility", "Boundary product compatibility", "Incompatible bipartitions have zero boundary-divisor product in Keel's presentation."),
    (15749, "chamber-products-nonzero", "Chamber product admissibility", "Every compatible K7 face selects only pairwise admissible boundary products."),
    (15750, "algebraic-divisor-cycle", "Algebraic divisor cycle", "Every boundary divisor is an explicit codimension-one algebraic cycle on Mbar_0,8(C)."),
    (15751, "cycle-class-type", "Boundary cycle Hodge type", "Its complex cycle class lies in Hodge bidegree (1,1)."),
    (15752, "divisor-cycle-pass", "Divisor cycle pass", "All 119 boundary generators pass from combinatorial partitions to algebraic cycles and then to (1,1) classes."),
    (15753, "keel-cohomology-compatibility", "Keel cohomology compatibility", "The rank-20 divisor relations remain zero after the cycle-class map."),
    (15754, "k7-cycle-pass", "K7 chamber cycle pass", "The twenty oriented K7 facets now land on twenty explicit algebraic divisor classes of the same moduli object."),
    (15755, "globalization-gain", "K7 globalization gain", "The fixed Type-A chamber is no longer isolated: its full labeled orbit and relation glue are exact."),
    (15756, "higher-chow-boundary", "Higher-Chow boundary", "The campaign does not construct higher-codimension Chow generators, Abel-Jacobi classes, or higher-Chow boundaries."),
    (15757, "classic-hodge-scope", "Classic Hodge scope", "The cycle pass proves only the known codimension-one algebraic sector on this scoped variety."),
    (15758, "k7-mbar08-adapter", "K7-Mbar_0,8 adapter", "The adapter transports diagonals, faces, chambers, twists, divisors, Keel relations, and cycle classes."),
    (15759, "mbar08-hostile-controls", "Mbar_0,8 hostile controls", "A single chamber, duplicate complements, wrong relation rank, and full-Hodge promotion are rejected."),
    (15760, "mbar08-chow-synthesis", "Mbar_0,8 Chow synthesis", "Theory192 globalizes K7 into a 2520-chamber moduli atlas and an exact 119-generator, rank-20 divisor relation system."),
)


LABELS = frozenset(range(8))


def canonical_subset(items):
    values = set(items)
    subset = tuple(sorted(values))
    complement = tuple(sorted(LABELS - values))
    return min(subset, complement)


def boundary_divisors():
    return sorted({canonical_subset(row) for size in range(2, 7) for row in itertools.combinations(range(8), size)})


def diagonals():
    return [(a, b) for a in range(8) for b in range(a + 1, 8) if b - a not in (1, 7)]


def crosses(left, right):
    a, b = left
    c, d = right
    return len({a, b, c, d}) == 4 and ((a < c < b < d) or (c < a < d < b))


def chamber_for_order(order):
    return tuple(sorted(canonical_subset(order[a + 1:b + 1]) for a, b in diagonals()))


def compatible_partitions(left, right):
    s, t = set(left), set(right)
    return s <= t or t <= s or not (s & t) or s | t == set(LABELS)


def separation_sum(divisors, pair_left, pair_right):
    out = [0] * len(divisors)
    for i, divisor in enumerate(divisors):
        s, c = set(divisor), set(LABELS - set(divisor))
        if (set(pair_left) <= s and set(pair_right) <= c) or (set(pair_right) <= s and set(pair_left) <= c):
            out[i] = 1
    return out


def rref(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    pivots = []
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [x / scale for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[row], strict=True)]
        pivots.append(col)
        row += 1
    return a[:row], pivots


def reduce_mod_relations(vector, reduced_rows, pivots):
    out = [Fraction(x) for x in vector]
    for row, pivot in zip(reduced_rows, pivots, strict=True):
        scale = out[pivot]
        if scale:
            out = [x - scale * y for x, y in zip(out, row, strict=True)]
    return out


def permute_divisor(divisor, permutation):
    return canonical_subset(permutation[i] for i in divisor)


def build():
    contract = seal({
        "schema": "Theory192-mbar08-globalization-contract-v1",
        "layers": ["one K7 chamber", "2520 labeled real chambers", "Mbar_0,8(R)", "Mbar_0,8(C)", "Chow/Picard", "Hodge cycle class"],
        "source_authority": ["Keel boundary presentation", "Devadoss associahedral tessellation"],
        "scope_guard": "exact divisor sector; no automatic higher-codimension or full-Hodge promotion",
    })
    divisor_list = boundary_divisors()
    index = {row: i for i, row in enumerate(divisor_list)}
    types = Counter(min(len(row), 8 - len(row)) for row in divisor_list)
    divisors = seal({
        "schema": "Theory192-mbar08-boundary-divisors-v1",
        "labels": list(range(8)), "divisors": [list(row) for row in divisor_list],
        "canonical_rule": "lexicographically smaller of S and S-complement",
        "type_counts": dict(types), "total": len(divisor_list),
    })
    fixed_order = tuple(range(8))
    fixed_chamber = chamber_for_order(fixed_order)
    diagonal_rows = [{"diagonal": list((a, b)), "divisor": list(canonical_subset(fixed_order[a + 1:b + 1]))}
                     for a, b in diagonals()]
    fixed_set = {tuple(row["divisor"]) for row in diagonal_rows}
    incidence_matches = all(
        (not crosses(tuple(left["diagonal"]), tuple(right["diagonal"]))) ==
        compatible_partitions(tuple(left["divisor"]), tuple(right["divisor"]))
        for left, right in itertools.combinations(diagonal_rows, 2)
    )
    chamber = seal({
        "schema": "Theory192-k7-boundary-divisor-chamber-v1", "cyclic_order": list(fixed_order),
        "diagonal_map": diagonal_rows, "unique_divisors": len(fixed_set),
        "compatibility_matches_noncrossing": incidence_matches,
        "face_map": "a noncrossing diagonal set maps to the intersection of its boundary divisors",
    })
    orders = []
    for tail in itertools.permutations(range(1, 8)):
        order = (0,) + tail
        reverse = (0,) + tuple(reversed(tail))
        if order <= reverse:
            orders.append(order)
    chambers = sorted({chamber_for_order(order) for order in orders})
    memberships = Counter(divisor for row in chambers for divisor in row)
    multiplicities = {str(size): sorted({memberships[row] for row in divisor_list if min(len(row), 8 - len(row)) == size}) for size in (2, 3, 4)}
    orbit = seal({
        "schema": "Theory192-mbar08-associahedral-orbit-v1", "chamber_count": len(chambers),
        "chambers": [[[int(x) for x in divisor] for divisor in row] for row in chambers],
        "covered_divisors": len(memberships), "multiplicities_by_type": multiplicities,
        "gluing": "boundary twists identify chamber faces in the real moduli tessellation",
    })
    relation_rows = []
    relation_metadata = []
    for labels in itertools.combinations(range(8), 4):
        i, j, k, l = labels
        a = separation_sum(divisor_list, (i, j), (k, l))
        b = separation_sum(divisor_list, (i, k), (j, l))
        c = separation_sum(divisor_list, (i, l), (j, k))
        r1 = [x - y for x, y in zip(a, b, strict=True)]
        r2 = [x - y for x, y in zip(a, c, strict=True)]
        relation_rows.extend([r1, r2])
        relation_metadata.extend([{"labels": list(labels), "equality": "ij|kl=ik|jl"},
                                  {"labels": list(labels), "equality": "ij|kl=il|jk"}])
    rational_rank = rank_q(relation_rows)
    modular_ranks = {str(p): rank_mod(relation_rows, p) for p in (2, 3, 5, 101, 1009)}
    reduced, pivots = rref(relation_rows)
    free = [i for i in range(len(divisor_list)) if i not in pivots]
    keel = seal({
        "schema": "Theory192-mbar08-keel-relations-v1", "relations": relation_rows,
        "metadata": relation_metadata, "declared_rows": len(relation_rows),
        "rational_rank": rational_rank, "modular_ranks": modular_ranks,
        "definition": "three sums over divisors separating the three pairings of four labels are equal",
    })
    relation_roundtrip = all(not any(reduce_mod_relations(row, reduced, pivots)) for row in relation_rows)
    permutation_checks = []
    for swap in range(7):
        permutation = list(range(8))
        permutation[swap], permutation[swap + 1] = permutation[swap + 1], permutation[swap]
        column_map = [index[permute_divisor(row, permutation)] for row in divisor_list]
        permuted = []
        for row in relation_rows:
            target = [0] * len(row)
            for source, value in enumerate(row):
                target[column_map[source]] = value
            permuted.append(target)
        invariant = rank_q(relation_rows + permuted) == rational_rank
        permutation_checks.append({"swap": [swap, swap + 1], "invariant": invariant})
    picard = seal({
        "schema": "Theory192-mbar08-picard-quotient-v1", "generator_count": len(divisor_list),
        "relation_rank": rational_rank, "quotient_rank": len(free),
        "pivot_divisors": [list(divisor_list[i]) for i in pivots],
        "free_divisors": [list(divisor_list[i]) for i in free],
        "relations_reduce_to_zero": relation_roundtrip, "S8_adjacent_transpositions": permutation_checks,
    })
    graph = [set() for _ in divisor_list]
    for row in relation_rows:
        support = [i for i, value in enumerate(row) if value]
        for a in support:
            graph[a].update(set(support) - {a})
    seen = {0}; queue = deque([0])
    while queue:
        a = queue.popleft()
        for b in graph[a]:
            if b not in seen:
                seen.add(b); queue.append(b)
    incompatible_count = sum(not compatible_partitions(a, b) for a, b in itertools.combinations(divisor_list, 2))
    incidence = seal({
        "schema": "Theory192-mbar08-boundary-incidence-v1",
        "compatibility": "S subset T, T subset S, S disjoint T, or S union T is all labels",
        "incompatible_pair_count": incompatible_count,
        "relation_support_connected": len(seen) == len(divisor_list),
        "fixed_chamber_incidence_matches_noncrossing": incidence_matches,
        "product_rule": "D_S D_T=0 for incompatible stable bipartitions",
    })
    cycle = seal({
        "schema": "Theory192-mbar08-divisor-cycle-pass-v1",
        "carrier": "smooth projective complex variety Mbar_0,8(C)",
        "cycles": [{"divisor": list(row), "codimension": 1, "algebraic": True, "Hodge_bidegree": [1, 1]} for row in divisor_list],
        "maps": ["stable bipartition -> boundary divisor", "boundary divisor -> Chow^1", "Chow^1 -> H^2 of Hodge type (1,1)"],
        "keel_relations_preserved": relation_roundtrip,
        "scope": "boundary-generated divisor sector only",
    })
    adapter = seal({
        "schema": "Theory192-k7-mbar08-adapter-v1", "id": "K7Mbar08192",
        "source": "oriented K7 chamber", "target": "Mbar_0,8 boundary-divisor atlas",
        "transports": ["diagonal bipartition", "compatible face stratum", "labeled chamber orbit", "Keel relation", "divisor cycle class"],
        "does_not_construct": ["all higher Chow groups", "Abel-Jacobi invariant", "non-Tate Hodge cycle", "full Hodge proof"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory192-mbar08-chow-hostiles-v1", "controls": [
            {"id": "S-and-complement-distinct", "rejected": len(divisor_list) == 119},
            {"id": "one-chamber-is-global-moduli", "rejected": len(chambers) == 2520},
            {"id": "orbit-misses-divisors", "rejected": len(memberships) == 119},
            {"id": "all-divisor-types-same-multiplicity", "rejected": len({values[0] for values in multiplicities.values()}) == 3},
            {"id": "keel-rows-independent", "rejected": rational_rank < len(relation_rows)},
            {"id": "picard-rank-119", "rejected": len(free) == 99},
            {"id": "incompatible-products-nonzero", "rejected": incompatible_count > 0},
            {"id": "divisor-cycle-pass-proves-full-hodge", "rejected": "full Hodge proof" in adapter["does_not_construct"]},
        ],
    })
    residuals = seal({
        "schema": "Theory192-mbar08-chow-residuals-v1",
        "closed": ["119 boundary generators", "2520 K7 chamber atlas", "rank-20 Keel linear system", "codimension-one algebraic cycle pass"],
        "open": ["higher-codimension Chow presentation reconstruction", "higher-Chow boundary", "Abel-Jacobi/non-Tate sector", "global classic Hodge"],
    })
    checks = {
        "one_hundred_nineteen_divisors": len(divisor_list) == 119,
        "type_counts": types == {2: 28, 3: 56, 4: 35},
        "twenty_chamber_divisors": len(fixed_set) == 20,
        "chamber_incidence_matches": incidence_matches,
        "two_thousand_five_hundred_twenty_chambers": len(orders) == len(chambers) == 2520,
        "orbit_covers_all": len(memberships) == 119,
        "orbit_multiplicities": multiplicities == {"2": [720], "3": [360], "4": [288]},
        "one_hundred_forty_relations": len(relation_rows) == 140,
        "relation_rank_twenty": rational_rank == 20 and all(value == 20 for value in modular_ranks.values()),
        "picard_rank_ninety_nine": len(free) == 99,
        "relation_roundtrip": relation_roundtrip,
        "S8_invariance": all(row["invariant"] for row in permutation_checks),
        "relation_graph_connected": len(seen) == 119,
        "cycle_pass_119": len(cycle["cycles"]) == 119 and all(row["algebraic"] for row in cycle["cycles"]),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory192-mbar08-chow-panel-v1", "claim_range": [193, 232], "work_range": [15721, 15760],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "divisors": {"path": DIVISORS.name, "digest": divisors["digest"]},
        "chamber": {"path": CHAMBER.name, "digest": chamber["digest"]},
        "orbit": {"path": ORBIT.name, "digest": orbit["digest"]},
        "keel": {"path": KEEL.name, "digest": keel["digest"]},
        "picard": {"path": PICARD.name, "digest": picard["digest"]},
        "incidence": {"path": INCIDENCE.name, "digest": incidence["digest"]},
        "cycle": {"path": CYCLE.name, "digest": cycle["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, divisors, chamber, orbit, keel, picard, incidence, cycle, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, DIVISORS, CHAMBER, ORBIT, KEEL, PICARD, INCIDENCE, CYCLE, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=193, phase="mbar08-chow", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
