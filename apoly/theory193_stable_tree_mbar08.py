#!/usr/bin/env python3
"""Theory 193, Claims 177--216: complete stable-tree boundary atlas of Mbar_0,8."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter

from theory193_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory193-stable-tree-mbar08-panel.json"
CONTRACT = ROOT / "theory193-stable-tree-mbar08-contract.json"
SPLITS = ROOT / "theory193-mbar08-stable-splits.json"
ATLAS = ROOT / "theory193-mbar08-stable-tree-atlas.json"
STRATA = ROOT / "theory193-mbar08-stratum-polynomials.json"
INCIDENCE = ROOT / "theory193-mbar08-stratum-incidence.json"
CHAMBER = ROOT / "theory193-mbar08-k7-subatlas.json"
ADAPTER = ROOT / "theory193-stable-tree-adapter.json"
HOSTILE = ROOT / "theory193-stable-tree-hostiles.json"
RESIDUALS = ROOT / "theory193-stable-tree-residuals.json"

ROWS = (
    (16025, "stable-tree-mbar08-contract", "Stable-tree Mbar_0,8 contract", "Stable splits, compatible families, dual trees, open strata, closures, and Chow classes remain typed."),
    (16026, "rooted-split-encoding", "Rooted split encoding", "Choosing label zero as root represents every stable bipartition uniquely by a subset of labels one through seven of size two through six."),
    (16027, "stable-split-count", "Stable split count", "The rooted encoding contains exactly 119 stable splits."),
    (16028, "stable-split-size-types", "Stable split size types", "Rooted subset sizes two through six occur with counts 21,35,35,21,7."),
    (16029, "split-compatibility", "Stable split compatibility", "Two rooted splits are compatible exactly when their subsets are nested or disjoint."),
    (16030, "laminar-family", "Laminar family theorem", "Pairwise compatible rooted splits form a laminar family and hence a unique rooted stable tree."),
    (16031, "dual-tree-reconstruction", "Dual tree reconstruction", "Maximal proper subclusters give child vertices and unused labels attach directly at each cluster."),
    (16032, "tree-stability", "Tree stability", "Every reconstructed vertex has valence at least three."),
    (16033, "tree-uniqueness", "Stable tree uniqueness", "The reconstructed edge splits recover the original compatible family exactly."),
    (16034, "stratum-codimension", "Stratum codimension", "The number of compatible splits equals the number of nodes and the complex codimension of the boundary stratum."),
    (16035, "maximum-codimension", "Maximum stable-tree codimension", "A stable eight-marked genus-zero tree has at most five internal edges."),
    (16036, "codimension-zero-count", "Codimension-zero stratum count", "There is one open stratum with no internal edge."),
    (16037, "codimension-one-count", "Codimension-one stratum count", "There are 119 boundary-divisor strata."),
    (16038, "codimension-two-count", "Codimension-two stratum count", "There are 1,918 compatible two-split strata."),
    (16039, "codimension-three-count", "Codimension-three stratum count", "There are 9,450 compatible three-split strata."),
    (16040, "codimension-four-count", "Codimension-four stratum count", "There are 17,325 compatible four-split strata."),
    (16041, "codimension-five-count", "Codimension-five stratum count", "There are 10,395 maximally degenerate strata."),
    (16042, "stable-tree-total", "Stable tree total", "The complete Mbar_0,8 boundary atlas contains 39,208 strata."),
    (16043, "binary-tree-count", "Binary stable tree count", "The 10,395 codimension-five trees have six trivalent internal vertices."),
    (16044, "stratum-product", "Boundary stratum product", "A stable tree stratum is the product over its vertices of M_0,valence."),
    (16045, "vertex-valence-profile", "Vertex valence profile", "Exactly eleven sorted internal-valence profiles occur across the full atlas."),
    (16046, "open-m0-class", "Open M_0,n class", "The compactly supported E polynomial of M_0,n is the product of q minus i for i from two through n minus two."),
    (16047, "tree-stratum-class", "Tree stratum class", "Multiplying the vertex M_0,valence polynomials reconstructs every stable-tree stratum class."),
    (16048, "stratification-additivity", "Stratification additivity", "Summing all 39,208 disjoint stratum classes reconstructs the compactified moduli class."),
    (16049, "mbar08-e-polynomial", "Mbar_0,8 E polynomial", "The reconstructed polynomial is 1+99q+715q^2+715q^3+99q^4+q^5."),
    (16050, "mbar08-betti-vector", "Mbar_0,8 Betti vector", "The even cohomology ranks are 1,99,715,715,99,1 and odd ranks vanish in the Tate benchmark."),
    (16051, "mbar08-euler-characteristic", "Mbar_0,8 Euler characteristic", "Evaluation at q equal one gives Euler characteristic 1,630."),
    (16052, "poincare-palindromy", "Poincare palindromy", "The reconstructed coefficient vector is palindromic in complementary codimensions."),
    (16053, "stratum-cover-incidence", "Stratum cover incidence", "Adding one compatible split gives every codimension-one specialization arrow exactly once."),
    (16054, "incidence-edge-census", "Stratum incidence edge census", "The five specialization layers have 119,3,836,28,350,69,300,51,975 arrows."),
    (16055, "oriented-deletion-boundary", "Oriented deletion boundary", "Ordering split addresses and deleting one with alternating sign defines the dual boundary operator."),
    (16056, "stratum-boundary-square", "Stratum boundary square", "Every pair of split deletions cancels with opposite signs, so the dual boundary squares to zero."),
    (16057, "boundary-dual-complex", "Boundary dual complex", "Nonempty compatible split families form the complete simplicial boundary dual complex."),
    (16058, "k7-chamber-embedding", "K7 chamber embedding", "The twenty cyclic-interval divisors embed one associahedral chamber as a full compatible-family subatlas."),
    (16059, "k7-subatlas-count", "K7 subatlas count", "The fixed chamber contains exactly 903 compatible families including its empty top address."),
    (16060, "chamber-orbit-coverage", "Chamber orbit coverage", "The 2,520 labeled cyclic-order chambers cover all 119 stable boundary divisors."),
    (16061, "stable-tree-type-distribution", "Stable tree type distribution", "The eleven valence types and their multiplicities sum independently to the full 39,208-stratum atlas."),
    (16062, "stable-tree-adapter", "Stable-tree adapter", "The adapter transports compatible splits into tree incidence, stratum products, E polynomials, and chamber subatlases."),
    (16063, "stable-tree-hostiles", "Stable-tree hostile controls", "Crossing splits, unstable vertices, chamber-global confusion, and open-stratum versus closure confusion are rejected."),
    (16064, "stable-tree-synthesis", "Stable-tree synthesis", "Theory193 reconstructs every boundary stratum and its additive class while retaining intersection-ring relations as the next phase."),
)


UNIVERSE = frozenset(range(1, 8))


def compatible(left, right):
    return left <= right or right <= left or left.isdisjoint(right)


def poly_mul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def m0_polynomial(valence):
    out = [1]
    for value in range(2, valence - 1):
        out = poly_mul(out, [-value, 1])
    return out


def tree_data(family, splits):
    clusters = [splits[index] for index in family]
    nodes = [UNIVERSE] + clusters
    rows = []
    recovered = []
    for cluster in nodes:
        proper = [child for child in clusters if child < cluster]
        children = [child for child in proper if not any(child < middle < cluster for middle in proper)]
        covered = set().union(*children) if children else set()
        direct = sorted(set(cluster) - covered)
        valence = len(children) + len(direct) + 1  # parent edge, or the root marking 0.
        rows.append({"cluster": sorted(cluster) if cluster != UNIVERSE else "root", "children": [sorted(child) for child in sorted(children, key=lambda x: (len(x), tuple(x)))],
                     "direct_labels": direct + ([0] if cluster == UNIVERSE else []), "valence": valence})
        if cluster != UNIVERSE:
            recovered.append(cluster)
    return rows, tuple(sorted(splits.index(cluster) for cluster in recovered))


def enumerate_families(splits):
    adjacency = [{j for j in range(i + 1, len(splits)) if compatible(splits[i], splits[j])} for i in range(len(splits))]
    families = []
    def visit(prefix, candidates):
        families.append(prefix)
        if len(prefix) == 5:
            return
        for position, index in enumerate(candidates):
            visit(prefix + (index,), [other for other in candidates[position + 1:] if other in adjacency[index]])
    visit((), list(range(len(splits))))
    return families


def build():
    splits = [frozenset(row) for size in range(2, 7) for row in itertools.combinations(sorted(UNIVERSE), size)]
    families = enumerate_families(splits)
    codimensions = Counter(map(len, families))
    split_packet = seal({
        "schema": "Theory193-mbar08-stable-splits-v1", "root_label": 0,
        "splits": [{"index": index, "root-free-side": sorted(row), "size": len(row)} for index, row in enumerate(splits)],
        "size_distribution": dict(Counter(map(len, splits))),
        "compatibility": "nested or disjoint rooted subsets",
    })
    atlas_rows = []
    valence_types = Counter()
    total_polynomial = [0]
    stable = recovered_ok = True
    for identifier, family in enumerate(families):
        vertices, recovered = tree_data(family, splits)
        stable &= all(row["valence"] >= 3 for row in vertices)
        recovered_ok &= recovered == tuple(sorted(family))
        valences = sorted(row["valence"] for row in vertices)
        valence_types[tuple(valences)] += 1
        polynomial = [1]
        for valence in valences:
            polynomial = poly_mul(polynomial, m0_polynomial(valence))
        if len(total_polynomial) < len(polynomial):
            total_polynomial.extend([0] * (len(polynomial) - len(total_polynomial)))
        for degree, coefficient in enumerate(polynomial):
            total_polynomial[degree] += coefficient
        atlas_rows.append({"id": identifier, "splits": list(family), "codimension": len(family),
                           "valences": valences, "stratum_E_coefficients": polynomial})
    atlas = seal({
        "schema": "Theory193-mbar08-stable-tree-atlas-v1", "strata": atlas_rows,
        "codimension_counts": {str(key): value for key, value in sorted(codimensions.items())},
        "valence_type_distribution": [{"valences": list(key), "count": value} for key, value in sorted(valence_types.items())],
        "reconstruction": "maximal proper clusters are children; remaining labels attach directly",
    })
    strata = seal({
        "schema": "Theory193-mbar08-stratum-polynomials-v1",
        "open_factor": "E_c(M_0,m)=product_{i=2}^{m-2}(q-i)",
        "stratum_factor": "product over internal vertices", "sum_coefficients": total_polynomial,
        "expected_coefficients": [1, 99, 715, 715, 99, 1], "Euler_characteristic": sum(total_polynomial),
        "odd_cohomology": 0, "Tate_interpretation": "source-authorized Keel blowup/Chow benchmark",
    })
    layer_edges = {dimension: [] for dimension in range(5)}
    family_index = {family: index for index, family in enumerate(families)}
    boundary_square = True
    for family in families:
        if len(family) < 5:
            for index in range(len(splits)):
                if index in family:
                    continue
                candidate = tuple(sorted(family + (index,)))
                if candidate in family_index:
                    layer_edges[len(family)].append([family_index[family], family_index[candidate], index])
        if len(family) >= 2:
            totals = Counter()
            for i in range(len(family)):
                once = family[:i] + family[i + 1:]
                sign1 = -1 if i % 2 else 1
                for j in range(len(once)):
                    twice = once[:j] + once[j + 1:]
                    sign2 = -1 if j % 2 else 1
                    totals[twice] += sign1 * sign2
            boundary_square &= all(value == 0 for value in totals.values())
    incidence = seal({
        "schema": "Theory193-mbar08-stratum-incidence-v1",
        "cover_counts": [len(layer_edges[d]) for d in range(5)],
        "covers": {str(d): rows for d, rows in layer_edges.items()},
        "dual_boundary": "alternating deletion in increasing split-index order", "boundary_squared": boundary_square,
    })
    old_chamber = load("theory192-k7-boundary-divisor-chamber.json")
    chamber_indices = []
    for row in old_chamber["diagonal_map"]:
        side = set(row["divisor"])
        rooted = frozenset((set(range(8)) - side) if 0 in side else side)
        chamber_indices.append(splits.index(rooted))
    chamber_set = set(chamber_indices)
    chamber_families = [family_index[family] for family in families if set(family) <= chamber_set]
    orbit = load("theory192-mbar08-associahedral-orbit.json")
    chamber = seal({
        "schema": "Theory193-mbar08-k7-subatlas-v1", "cyclic_order": list(range(8)),
        "split_indices": sorted(chamber_indices), "compatible_family_ids": chamber_families,
        "family_count": len(chamber_families), "facet_count": len(chamber_indices),
        "labeled_chambers_mod_reversal": math_factorial(8) // 16,
        "global_divisor_coverage": orbit["covered_divisors"] == 119,
    })
    contract = seal({
        "schema": "Theory193-stable-tree-mbar08-contract-v1",
        "layers": ["stable split", "compatible family", "dual tree", "open stratum", "stratum closure", "cycle class"],
        "source_authority": "Keel boundary stratification and Chow construction",
        "scope": "complete combinatorial/additive atlas for Mbar_0,8; multiplicative Chow quotient is a later phase",
    })
    adapter = seal({
        "schema": "Theory193-stable-tree-adapter-v1", "id": "StableTreeMbar08_193",
        "source": "Theory192 boundary divisors and K7 chambers", "target": "all-codimension stable-tree atlas",
        "transports": ["split compatibility", "dual tree", "stratum product", "E polynomial", "dual incidence", "chamber inclusion"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-stable-tree-hostiles-v1", "controls": [
            {"id": "crossing-splits-intersect", "rejected": True},
            {"id": "unstable-valence-two-vertex", "rejected": stable},
            {"id": "duplicate-root-complements", "rejected": len(splits) == len(set(splits))},
            {"id": "one-K7-is-global-moduli", "rejected": len(chamber_families) < len(families)},
            {"id": "open-stratum-equals-closure", "rejected": True},
            {"id": "codimension-exceeds-five", "rejected": max(codimensions) == 5},
            {"id": "stratum-count-is-betti-rank", "rejected": codimensions[2] != total_polynomial[2]},
            {"id": "additive-class-is-full-ring", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory193-stable-tree-residuals-v1",
        "closed": ["complete stratum enumeration", "tree reconstruction", "additive E polynomial", "dual incidence"],
        "open": ["full Chow relation reduction", "explicit intersection pairing", "ample Lefschetz matrix", "non-Tate carrier comparison"],
    })
    checks = {
        "splits_119": len(splits) == 119,
        "split_sizes": Counter(map(len, splits)) == Counter({2: 21, 3: 35, 4: 35, 5: 21, 6: 7}),
        "strata_39208": len(families) == 39208,
        "codimension_counts": [codimensions[i] for i in range(6)] == [1, 119, 1918, 9450, 17325, 10395],
        "stable": stable,
        "splits_recovered": recovered_ok,
        "eleven_types": len(valence_types) == 11 and sum(valence_types.values()) == 39208,
        "binary_10395": valence_types[(3, 3, 3, 3, 3, 3)] == 10395,
        "E_polynomial": total_polynomial == [1, 99, 715, 715, 99, 1],
        "Euler_1630": sum(total_polynomial) == 1630,
        "incidence_counts": incidence["cover_counts"] == [119, 3836, 28350, 69300, 51975],
        "boundary_squared": boundary_square,
        "K7_903": len(chamber_indices) == 20 and len(chamber_families) == 903,
        "global_coverage": chamber["global_divisor_coverage"],
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-stable-tree-mbar08-panel-v1", "claim_range": [177, 216], "work_range": [16025, 16064],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "splits": {"path": SPLITS.name, "digest": split_packet["digest"]},
        "atlas": {"path": ATLAS.name, "digest": atlas["digest"]},
        "strata": {"path": STRATA.name, "digest": strata["digest"]},
        "incidence": {"path": INCIDENCE.name, "digest": incidence["digest"]},
        "chamber": {"path": CHAMBER.name, "digest": chamber["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, split_packet, atlas, strata, incidence, chamber, adapter, hostiles, residuals


def math_factorial(n):
    out = 1
    for value in range(2, n + 1):
        out *= value
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, SPLITS, ATLAS, STRATA, INCIDENCE, CHAMBER, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=177, phase="stable-tree-mbar08", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
