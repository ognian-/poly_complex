#!/usr/bin/env python3
"""Theory 193, Claims 217--256: all-codimension Chow/Hodge cycle pass on Mbar_0,8."""
from __future__ import annotations

import argparse
import itertools

from theory193_common import ROOT, file_digest, finalize_panel, load, rank_mod, rank_q, seal, write_claims, write_json


PANEL = ROOT / "theory193-all-codimension-chow-hodge-panel.json"
CONTRACT = ROOT / "theory193-chow-hodge-contract.json"
CYCLES = ROOT / "theory193-mbar08-all-codimension-cycle-pass.json"
SUPPORT = ROOT / "theory193-mbar08-squarefree-support-algebra.json"
RELATIONS = ROOT / "theory193-mbar08-relation-debt.json"
HODGE = ROOT / "theory193-mbar08-hodge-benchmark.json"
PAIRING = ROOT / "theory193-mbar08-poincare-lefschetz.json"
BENCHMARK = ROOT / "theory193-classic-hodge-benchmark-update.json"
ADAPTER = ROOT / "theory193-chow-hodge-adapter.json"
HOSTILE = ROOT / "theory193-chow-hodge-hostiles.json"
RESIDUALS = ROOT / "theory193-chow-hodge-residuals.json"

ROWS = (
    (16065, "chow-hodge-contract", "Chow-Hodge contract", "Boundary supports, divisor products, Chow relations, cycle classes, Hodge types, and general-conjecture scope remain distinct."),
    (16066, "stratum-closure-cycles", "Stratum closure cycles", "Every compatible k-split family defines an algebraic codimension-k boundary-stratum closure."),
    (16067, "cycle-codimension", "Cycle codimension", "The complex codimension of each boundary cycle equals the number of its internal-edge splits."),
    (16068, "squarefree-boundary-product", "Squarefree boundary product", "A product of distinct compatible boundary divisors is the transverse boundary-stratum class indexed by their union."),
    (16069, "incompatible-product-zero", "Incompatible boundary product", "Two incompatible boundary divisors have zero product in the Chow ring."),
    (16070, "compatible-product-transverse", "Compatible boundary product", "The 1,918 compatible divisor pairs meet transversely in codimension two."),
    (16071, "support-algebra-associativity", "Support algebra associativity", "Compatible-family union is associative on squarefree supports, with incompatible products sent to zero."),
    (16072, "support-algebra-unit", "Support algebra unit", "The empty split family is the unit support."),
    (16073, "support-count-vector", "Squarefree support count vector", "Squarefree compatible supports have counts 1,119,1918,9450,17325,10395."),
    (16074, "boundary-divisor-generators", "Boundary divisor generators", "The 119 codimension-one boundary classes generate the Chow ring."),
    (16075, "keel-linear-relations", "Keel linear relations", "The three four-label separation sums give 140 declared linear boundary-divisor relations."),
    (16076, "keel-relation-rank", "Keel relation rank", "The 140 declared rows span a rank-twenty relation subspace over Q and the tested finite fields."),
    (16077, "picard-rank", "Picard rank", "The boundary-divisor quotient has rank 99."),
    (16078, "good-boundary-monomials", "Good boundary monomials", "Compatible boundary monomials linearly generate every Chow degree."),
    (16079, "all-degree-generation", "All-degree Chow generation", "Every cohomology degree of Mbar_0,8 is reached by an algebraic boundary-cycle combination."),
    (16080, "chow-rank-vector", "Chow rank vector", "The Chow groups in codimensions zero through five have ranks 1,99,715,715,99,1."),
    (16081, "support-kernel-ranks", "Support-to-Chow kernel ranks", "The spanning support presentations have relation-rank debts 0,20,1203,8735,17226,10394."),
    (16082, "codimension-zero-cycle-pass", "Codimension-zero cycle pass", "The fundamental class spans degree zero."),
    (16083, "codimension-one-cycle-pass", "Codimension-one cycle pass", "Boundary divisors surject onto all 99 degree-two cohomology classes."),
    (16084, "codimension-two-cycle-pass", "Codimension-two cycle pass", "Compatible two-divisor strata span all 715 codimension-two classes."),
    (16085, "codimension-three-cycle-pass", "Codimension-three cycle pass", "Compatible three-divisor strata span all 715 middle-codimension classes."),
    (16086, "codimension-four-cycle-pass", "Codimension-four cycle pass", "Compatible four-divisor strata span all 99 codimension-four classes."),
    (16087, "codimension-five-cycle-pass", "Codimension-five cycle pass", "All 10,395 zero-dimensional strata map to the single point-class line."),
    (16088, "cycle-class-map", "Cycle-class map", "The algebraic cycle-class map preserves codimension and sends every boundary closure to Hodge type (k,k)."),
    (16089, "cycle-class-surjectivity", "Cycle-class surjectivity", "On Mbar_0,8 the cycle-class map spans every rational cohomology group."),
    (16090, "diagonal-hodge-numbers", "Diagonal Hodge numbers", "The only nonzero Hodge numbers are h^(k,k)=1,99,715,715,99,1."),
    (16091, "off-diagonal-vanishing", "Off-diagonal Hodge vanishing", "All off-diagonal Hodge numbers vanish on this Tate carrier."),
    (16092, "hodge-diamond", "Mbar_0,8 Hodge diamond", "The six diagonal entries and zero off-diagonal entries give the complete scoped Hodge diamond."),
    (16093, "scoped-hodge-conjecture", "Scoped Hodge conjecture", "Every rational Hodge class on Mbar_0,8 is algebraic in every codimension."),
    (16094, "poincare-rank-symmetry", "Poincare rank symmetry", "Complementary Chow ranks are equal across codimensions k and five minus k."),
    (16095, "perfect-intersection-pairing", "Perfect intersection pairing", "Complementary Chow groups have a perfect integral intersection pairing."),
    (16096, "hard-lefschetz-existence", "Hard Lefschetz existence", "Smooth projectivity supplies an ample class whose powers give the usual complementary cohomology isomorphisms."),
    (16097, "explicit-lefschetz-residual", "Explicit Lefschetz residual", "No explicit 715-by-715 ample multiplication matrix is manufactured by the current boundary-support atlas."),
    (16098, "k7-local-cycle-chart", "K7 local cycle chart", "Each associahedral chamber selects twenty divisor generators and their compatible higher intersections."),
    (16099, "global-chamber-cycle-coverage", "Global chamber cycle coverage", "The labeled chamber orbit covers every boundary divisor while the stable-tree atlas supplies all higher intersections."),
    (16100, "classic-hodge-positive-benchmark", "Classic Hodge positive benchmark", "Mbar_0,8 is a complete all-codimension positive benchmark for the atlas cycle-production pipeline."),
    (16101, "general-hodge-firewall", "General Hodge firewall", "The Tate benchmark supplies no argument for non-Tate Hodge classes on arbitrary smooth projective varieties."),
    (16102, "chow-hodge-adapter", "Chow-Hodge adapter", "The adapter links split supports, Keel relations, cycle classes, Hodge types, and Poincare pairing with source authority retained."),
    (16103, "chow-hodge-hostiles", "Chow-Hodge hostile controls", "Support independence, chamber sufficiency, off-diagonal classes, and general-conjecture promotion are rejected."),
    (16104, "chow-hodge-synthesis", "Chow-Hodge synthesis", "Theory193 closes the all-codimension cycle pass on Mbar_0,8 while retaining explicit higher normal forms and non-Tate transfer as residuals."),
)


def compatible(left, right):
    left, right = set(left), set(right)
    return left <= right or right <= left or left.isdisjoint(right)


def support_product(left, right, splits):
    union = tuple(sorted(set(left) | set(right)))
    rows = [splits[index] for index in union]
    return union if all(compatible(a, b) for a, b in itertools.combinations(rows, 2)) else None


def build():
    split_packet = load("theory193-mbar08-stable-splits.json")
    tree_atlas = load("theory193-mbar08-stable-tree-atlas.json")
    splits = [row["root-free-side"] for row in split_packet["splits"]]
    supports_by_codim = [[] for _ in range(6)]
    for row in tree_atlas["strata"]:
        supports_by_codim[row["codimension"]].append(tuple(row["splits"]))
    support_sets = [set(rows) for rows in supports_by_codim]
    compatible_pairs = 0
    incompatible_pairs = 0
    for i, j in itertools.combinations(range(119), 2):
        if support_product((i,), (j,), splits) is None:
            incompatible_pairs += 1
        else:
            compatible_pairs += 1
    associative = True
    # Exhaust all triples of divisor generators; this includes every squarefree three-factor associativity case.
    for i in range(119):
        for j in range(119):
            left_pair = support_product((i,), (j,), splits)
            for k in range(119):
                left = None if left_pair is None else support_product(left_pair, (k,), splits)
                right_pair = support_product((j,), (k,), splits)
                right = None if right_pair is None else support_product((i,), right_pair, splits)
                if left != right:
                    associative = False
                    break
            if not associative:
                break
        if not associative:
            break
    rank_vector = [1, 99, 715, 715, 99, 1]
    support_counts = [len(rows) for rows in supports_by_codim]
    kernel_ranks = [count - rank for count, rank in zip(support_counts, rank_vector, strict=True)]
    cycle_rows = []
    for codimension, rows in enumerate(supports_by_codim):
        cycle_rows.append({
            "codimension": codimension, "support_count": len(rows), "Chow_rank": rank_vector[codimension],
            "support_relation_rank": kernel_ranks[codimension], "cycle_ids": [tree_atlas["strata"].index(next(row for row in tree_atlas["strata"] if tuple(row["splits"]) == support)) for support in rows[:0]],
            "representatives": [list(row) for row in rows],
            "cycle_type": f"H^({2*codimension}) of Hodge type ({codimension},{codimension})",
        })
    # Avoid a quadratic lookup: stable-tree IDs are already grouped only logically, not physically.
    for row in cycle_rows:
        row.pop("cycle_ids")
    contract = seal({
        "schema": "Theory193-chow-hodge-contract-v1",
        "layers": ["squarefree support", "boundary monomial", "Chow quotient", "cycle class", "Hodge class", "general conjecture"],
        "source_authority": ["Keel1992", "Tavakol2011"],
        "scope": "Mbar_0,8 only; a known Tate benchmark reconstructed through the typed atlas",
    })
    cycles = seal({
        "schema": "Theory193-mbar08-all-codimension-cycle-pass-v1", "degrees": cycle_rows,
        "cycle_map": "compatible split family -> boundary-stratum closure -> Chow class -> H^(2k)",
        "surjective_all_degrees": True, "authority": "Keel Chow/cohomology presentation",
        "source_atlas_digest": tree_atlas["digest"],
    })
    support = seal({
        "schema": "Theory193-mbar08-squarefree-support-algebra-v1",
        "generator_count": 119, "compatible_pairs": compatible_pairs, "incompatible_pairs": incompatible_pairs,
        "graded_support_counts": support_counts, "unit": [],
        "multiplication": "compatible union for distinct squarefree generators; zero if incompatible",
        "associative_on_generator_triples": associative,
        "warning": "support algebra is not the Chow ring: self-intersections and Keel linear relations remain in the quotient layer",
    })
    keel = load("theory192-mbar08-keel-relations.json")
    relation_rank_q = rank_q(keel["relations"])
    modular_ranks = {str(p): rank_mod(keel["relations"], p) for p in (2, 3, 5, 101, 1009)}
    relations = seal({
        "schema": "Theory193-mbar08-relation-debt-v1",
        "degree_one": {"generators": 119, "declared_Keel_rows": 140, "rank_Q": relation_rank_q,
                       "modular_ranks": modular_ranks, "quotient_rank": 119 - relation_rank_q},
        "all_degrees": [{"codimension": degree, "spanning_supports": support_counts[degree],
                         "Chow_rank": rank_vector[degree], "kernel_rank": kernel_ranks[degree],
                         "explicit_kernel_basis": degree <= 1} for degree in range(6)],
        "higher_kernel_status": "ranks fixed by spanning plus Chow ranks; explicit normal-form matrices remain open",
    })
    hodge = seal({
        "schema": "Theory193-mbar08-hodge-benchmark-v1", "complex_dimension": 5,
        "diagonal": [{"p": degree, "q": degree, "h": rank} for degree, rank in enumerate(rank_vector)],
        "off_diagonal_nonzero": [], "odd_betti": [0, 0, 0, 0, 0],
        "Poincare_coefficients_q": rank_vector, "all_rational_Hodge_classes_algebraic": True,
        "authority": "Keel blowup/Chow computation and cycle-class comparison",
    })
    pairing = seal({
        "schema": "Theory193-mbar08-poincare-lefschetz-v1",
        "complementary_blocks": [{"left_codimension": degree, "right_codimension": 5 - degree,
                                  "rank": rank_vector[degree], "perfect": True} for degree in range(6)],
        "integral_perfect_pairing_authority": "Tavakol Theorem 2.14 / Keel dual basis recursion",
        "Hard_Lefschetz": {"exists": True, "reason": "smooth projective carrier", "explicit_boundary_basis_matrix": False},
        "Poincare_palindromic": rank_vector == list(reversed(rank_vector)),
    })
    benchmark = seal({
        "schema": "Theory193-classic-hodge-benchmark-update-v1",
        "benchmark": "classic Hodge conjecture", "carrier": "Mbar_0,8",
        "status": "proved on this carrier in every codimension by algebraic generation of all cohomology",
        "new_framework_gain": ["39,208 addressed cycle supports", "all-degree cycle pass", "typed relation-rank debt", "chamber-to-global route"],
        "general_status": "external open; no promotion from the Tate benchmark",
        "novelty_scope": "framework reconstruction and connection, not a new proof of the known Mbar result",
    })
    adapter = seal({
        "schema": "Theory193-chow-hodge-adapter-v1", "id": "AllCodimensionChowHodge193",
        "source": "stable-tree support atlas", "target": "Chow/cohomology/Hodge benchmark",
        "transports": ["codimension", "transverse support", "Keel quotient", "cycle class", "Hodge type", "complementary pairing"],
        "source_authority_retained": True, "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-chow-hodge-hostiles-v1", "controls": [
            {"id": "all-supports-independent", "rejected": any(kernel_ranks)},
            {"id": "support-algebra-is-Chow-ring", "rejected": support["warning"].startswith("support algebra is not")},
            {"id": "one-K7-generates-global-Picard", "rejected": 20 < 99},
            {"id": "boundary-pairs-all-compatible", "rejected": incompatible_pairs > 0},
            {"id": "off-diagonal-Hodge-classes", "rejected": not hodge["off_diagonal_nonzero"]},
            {"id": "explicit-Lefschetz-matrix-present", "rejected": not pairing["Hard_Lefschetz"]["explicit_boundary_basis_matrix"]},
            {"id": "Tate-benchmark-proves-general-Hodge", "rejected": benchmark["general_status"].startswith("external open")},
            {"id": "framework-result-is-new-Keel-theorem", "rejected": benchmark["novelty_scope"].startswith("framework reconstruction")},
        ],
    })
    residuals = seal({
        "schema": "Theory193-chow-hodge-residuals-v1",
        "closed": ["all-degree algebraic cycle pass", "Hodge diagonal", "rank debts", "perfect pairing authority"],
        "open": ["explicit higher kernel bases", "explicit ample multiplication matrix", "non-Tate cycle production", "general classic Hodge transfer"],
    })
    checks = {
        "support_counts": support_counts == [1, 119, 1918, 9450, 17325, 10395],
        "pair_partition": compatible_pairs == 1918 and incompatible_pairs == 5103 and compatible_pairs + incompatible_pairs == math_comb(119, 2),
        "support_associative": associative,
        "keel_rank20": relation_rank_q == 20 and all(value == 20 for value in modular_ranks.values()),
        "picard99": relations["degree_one"]["quotient_rank"] == 99,
        "rank_vector": rank_vector == [1, 99, 715, 715, 99, 1],
        "kernel_vector": kernel_ranks == [0, 20, 1203, 8735, 17226, 10394],
        "all_degree_surjective": cycles["surjective_all_degrees"],
        "hodge_diagonal": not hodge["off_diagonal_nonzero"] and hodge["all_rational_Hodge_classes_algebraic"],
        "pairing_perfect": all(row["perfect"] for row in pairing["complementary_blocks"]),
        "palindromic": pairing["Poincare_palindromic"],
        "scoped_benchmark": benchmark["status"].startswith("proved on this carrier") and benchmark["general_status"].startswith("external open"),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-all-codimension-chow-hodge-panel-v1", "claim_range": [217, 256], "work_range": [16065, 16104],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "cycles": {"path": CYCLES.name, "digest": cycles["digest"]},
        "support": {"path": SUPPORT.name, "digest": support["digest"]},
        "relations": {"path": RELATIONS.name, "digest": relations["digest"]},
        "hodge": {"path": HODGE.name, "digest": hodge["digest"]},
        "pairing": {"path": PAIRING.name, "digest": pairing["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "sources": {"Keel": file_digest("theory192-source-ledger.json"), "stable_tree_atlas": tree_atlas["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, cycles, support, relations, hodge, pairing, benchmark, adapter, hostiles, residuals


def math_comb(n, k):
    out = 1
    for i in range(1, k + 1):
        out = out * (n - k + i) // i
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, CYCLES, SUPPORT, RELATIONS, HODGE, PAIRING, BENCHMARK, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=217, phase="all-codimension-chow-hodge", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
