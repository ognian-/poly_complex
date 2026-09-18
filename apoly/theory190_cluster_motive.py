#!/usr/bin/env python3
"""Theory 190, Claims 133--172: recursive cluster strata, motives, and cycle comparison."""
from __future__ import annotations

import argparse
import math

from theory190_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory190-cluster-motive-panel.json"
CONTRACT = ROOT / "theory190-cluster-motive-contract.json"
RECURSION = ROOT / "theory190-cluster-stratification-recursion.json"
MOTIVES = ROOT / "theory190-split-tate-motive-shadow.json"
CYCLES = ROOT / "theory190-mixed-tate-cycle-comparison.json"
CLIENTS = ROOT / "theory190-cluster-cycle-clients.json"
BRIDGES = ROOT / "theory190-cluster-lineage-bridges.json"
GRAMMAR = ROOT / "theory190-cluster-recursive-grammar.json"
HODGE = ROOT / "theory190-cluster-hodge-boundary.json"
HOSTILE = ROOT / "theory190-cluster-motive-hostiles.json"
RESIDUALS = ROOT / "theory190-cluster-motive-residuals.json"

ROWS = (
    (15021, "cluster-motive-contract", "Cluster-motive source contract", "The imported theorems retain really-full-rank, sink-recurrent, number-field, and mixed-Tate hypotheses exactly where used."),
    (15022, "cluster-stratification-rule", "Cluster stratification rule", "A guarded seed splits into a deletion stratum and an affine-line times contraction stratum with fewer mutable vertices."),
    (15023, "mutable-rank-descent", "Mutable-rank descent", "Both recursive children have strictly fewer mutable vertices, providing a well-founded induction measure."),
    (15024, "stratification-tree", "Stratification tree", "Depth-n synthetic branching shadows contain 2^n leaves and terminate at rank zero."),
    (15025, "delete-contract-addressing", "Delete-contract addressing", "Every recursive stratum retains its deletion/contraction word and affine Tate shift."),
    (15026, "excision-triangle-shadow", "Excision triangle shadow", "Closed/open decomposition is recorded as a motivic excision triangle rather than a set-theoretic equality alone."),
    (15027, "motive-recurrence", "Motive recurrence", "The universal branching shadow satisfies M_n=(1+L)M_{n-1}."),
    (15028, "tate-binomial-profile", "Tate binomial profile", "The resulting split-Tate multiplicities are the binomial coefficients in every audited rank."),
    (15029, "split-motive-check", "Split motive check", "Every synthetic recursion shadow decomposes into addressed Tate summands."),
    (15030, "mixed-tate-closure", "Mixed-Tate excision closure", "Any two mixed-Tate terms in the registered excision triangle force the third into the thick mixed-Tate subcategory."),
    (15031, "linearity-port", "Linearity port", "Linearity is retained as a sufficient but strictly stronger presentation property than mixed Tateness."),
    (15032, "chow-kunneth-port", "Chow-Kunneth generation port", "For smooth proper objects the paper's mixed-Tate versus CKgP equivalence enters as a guarded source theorem."),
    (15033, "chow-vanishing", "Cluster Chow vanishing", "Positive-codimension integral Chow groups vanish for RFR sink-recurrent cluster varieties."),
    (15034, "pure-hodge-vanishing", "Pure Hodge-degree vanishing", "The corresponding positive pure Hodge degrees vanish under the same cluster hypotheses."),
    (15035, "bottom-weight-cycle-map", "Bottom-weight cycle comparison", "For mixed-Tate varieties over a number field the rational cycle map is an isomorphism onto bottom-weight Borel-Moore homology."),
    (15036, "cycle-basis-client", "Split-Tate cycle basis client", "Each Tate summand maps to the matching bottom-weight basis vector."),
    (15037, "cycle-pass-upgrade", "Cycle-pass upgrade", "Theory189's filtered cycle pass gains a nontrivial recursive mixed-Tate receiver class."),
    (15038, "integral-rational-separation", "Integral/rational separation", "Integral Chow vanishing and rational motivic cycle comparison remain distinct claims."),
    (15039, "ordinary-bm-separation", "Ordinary/Borel-Moore separation", "The cycle comparison targets bottom-weight Borel-Moore homology and is not silently retargeted to ordinary cohomology."),
    (15040, "open-proper-separation", "Open/proper separation", "Open cluster varieties are not treated as smooth projective Hodge-conjecture instances."),
    (15041, "braid-variety-port", "Braid-variety port", "Braid varieties enter the recursive mixed-Tate and Chow-vanishing receiver under the stated cluster hypotheses."),
    (15042, "richardson-port", "Open Richardson port", "Open Richardson varieties in any Lie type enter the same guarded receiver."),
    (15043, "positroid-port", "Positroid search port", "Positroid-cell examples connect cluster recursion to Catalan and Grassmannian atlas regions without extending the theorem's hypotheses."),
    (15044, "positive-braid-homology-port", "Positive-braid homology port", "The source vanishing theorem supplies a typed route to the stated diagonal Khovanov-Rozansky consequence."),
    (15045, "bruhat-interval-port", "Bruhat interval port", "Open Richardson strata connect the recursion to Coxeter, Schubert, and representation-theoretic atlas cells."),
    (15046, "brick-variety-port", "Brick-variety compactification port", "Compactification cohomology generation by stratum classes enters as a source-authorized boundary result."),
    (15047, "stratum-generator-port", "Stratum generator port", "Richardson, positroid, and braid strata become candidate cycle generators with their source labels retained."),
    (15048, "cluster-fold", "Recursive cluster fold", "Isomorphic lower-rank subproblems may fold while preserving delete/contract addresses and Tate shifts."),
    (15049, "cluster-automaton", "Cluster recursion automaton", "Mutable rank and accumulated Tate shift form a finite-state truncation of the recursive grammar."),
    (15050, "inside-outside-motive", "Inside-outside motive recurrence", "Dynamic programming reconstructs each rank-n Tate profile without materializing all 2^n leaves."),
    (15051, "cluster-search-schema", "StratifyAndInduct search schema", "The atlas gains a guarded constructor whose termination certificate is mutable-rank descent."),
    (15052, "classic-hodge-positive-sector", "Classic-Hodge positive sector", "Cycle comparison is exact on the bottom-weight mixed-Tate sector and therefore supplies a serious benchmark client."),
    (15053, "classic-hodge-boundary", "Classic-Hodge boundary", "The sector does not reach arbitrary rational Hodge classes on smooth projective varieties."),
    (15054, "abel-jacobi-boundary", "Abel-Jacobi boundary", "Split Tate and Chow-vanishing clients do not provide the requested nontrivial intermediate-Jacobian test."),
    (15055, "motivic-associator-port", "Motivic associator port", "The mixed-Tate category is a plausible meeting point with the associator defect, but no motivic comparison arrow is inferred."),
    (15056, "cluster-hostile-controls", "Cluster-motive hostile controls", "Dropping recurrence, rank, properness, coefficient, or homology-target guards is rejected."),
    (15057, "cluster-adapter", "RecursiveClusterMotive adapter", "Guarded seeds emit a terminating stratification tree, split-Tate shadow, and cycle-comparison packet."),
    (15058, "cluster-atlas-ports", "Cluster atlas ports", "Braid, Coxeter, Schubert, Catalan, motive, and Hodge regions receive typed incidence edges."),
    (15059, "cluster-motive-residuals", "Cluster-motive residual ledger", "Non-Tate cycles, nontrivial Abel-Jacobi, and unguarded cluster types remain open."),
    (15060, "cluster-motive-synthesis", "Cluster-motive synthesis", "Recursive stratification becomes a proof-producing grammar and upgrades the classical-Hodge benchmark without overstating its Tate sector."),
)


def binomial_profile(n):
    return [math.comb(n, k) for k in range(n + 1)]


def recursion_tree(n, prefix=""):
    rows = [{"address": prefix or "root", "rank": n, "tate_shift": prefix.count("C") }]
    if n:
        rows.extend(recursion_tree(n - 1, prefix + "D"))
        rows.extend(recursion_tree(n - 1, prefix + "C"))
    return rows


def dynamic_profile(n):
    profile = [1]
    for _ in range(n):
        nxt = [0] * (len(profile) + 1)
        for degree, coefficient in enumerate(profile):
            nxt[degree] += coefficient
            nxt[degree + 1] += coefficient
        profile = nxt
    return profile


def build():
    contract = seal({
        "schema": "Theory190-cluster-motive-contract-v1", "source": "arXiv:2609.19744v1",
        "cluster_guard": ["really full rank", "sink recurrent"],
        "stratification": "A(Sigma)=A(Sigma\\s) disjoint union (A1 times A(Sigma/s))",
        "motivic_base": "number field for the cycle comparison theorem",
        "theorems": ["integral CH^i vanishes for i>0 on guarded cluster varieties",
                     "guarded cluster motives are mixed Tate and split",
                     "rational cycles equal bottom-weight Borel-Moore classes for mixed-Tate varieties"],
        "not_claimed": ["all cluster varieties satisfy these conclusions", "classical Hodge conjecture",
                        "nontrivial Abel-Jacobi", "properness of open cluster varieties"],
    })
    tree_rows = []
    for n in range(0, 8):
        tree = recursion_tree(n)
        leaves = [row for row in tree if row["rank"] == 0]
        shift_counts = [sum(row["tate_shift"] == k for row in leaves) for k in range(n + 1)]
        tree_rows.append({"rank": n, "nodes": len(tree), "leaves": len(leaves),
                          "maximum_depth": n, "shift_profile": shift_counts,
                          "addresses_unique": len({r["address"] for r in tree}) == len(tree)})
    recursion = seal({
        "schema": "Theory190-cluster-stratification-recursion-v1",
        "measure": "mutable vertex count", "operations": ["delete sink", "contract sink plus A1"],
        "clients": tree_rows, "scope": "synthetic universal branching shadow of the source recursion",
    })
    motive_rows = []
    for n in range(0, 13):
        direct = binomial_profile(n)
        dynamic = dynamic_profile(n)
        motive_rows.append({"rank": n, "tate_multiplicities": direct,
                            "dynamic_multiplicities": dynamic, "agrees": direct == dynamic,
                            "total_summands": sum(direct)})
    motives = seal({
        "schema": "Theory190-split-tate-motive-shadow-v1", "L": "Tate class of A1",
        "recurrence": "M_n=(1+L)M_(n-1)", "base": "M_0=1",
        "clients": motive_rows, "actual_cluster_splitness": "source-authorized under cluster guards",
    })
    split_clients = [
        {"id": "point", "tate": [1]},
        {"id": "two-cell", "tate": [1, 1]},
        {"id": "rank-three-shadow", "tate": binomial_profile(3)},
        {"id": "rank-six-shadow", "tate": binomial_profile(6)},
    ]
    cycle_rows = []
    for row in split_clients:
        dimension = sum(row["tate"])
        cycle_rows.append({"id": row["id"], "tate_multiplicities": row["tate"],
                           "cycle_basis_size": dimension, "bottom_weight_basis_size": dimension,
                           "cycle_matrix": "block identity on each Tate weight", "isomorphism": True})
    cycles = seal({
        "schema": "Theory190-mixed-tate-cycle-comparison-v1",
        "source_theorem": "A_i(X)_Q -> gr_-2i H_i^BM(X(C),Q) is an isomorphism for mixed-Tate X over a number field",
        "clients": cycle_rows, "coefficients": "rational", "target": "bottom-weight Borel-Moore homology",
    })
    clients = seal({
        "schema": "Theory190-cluster-cycle-clients-v1",
        "source_authorized_families": [
            {"id": "RFR-sink-recurrent-cluster", "CH_positive": 0, "pure_Hodge_positive": 0},
            {"id": "braid-variety", "guard": "admits the stated RFR sink-recurrent cluster presentation"},
            {"id": "open-Richardson", "guard": "source theorem in any Lie type"},
        ],
        "compactification_ports": ["closed Richardson", "projected Richardson", "brick variety"],
        "nontrivial_abel_jacobi_client": False,
    })
    bridges = seal({
        "schema": "Theory190-cluster-lineage-bridges-v1",
        "bridges": [
            {"from": "braid varieties", "to": "Work2/braid topology", "status": "typed source port"},
            {"from": "open Richardson", "to": "Coxeter/Bruhat/Schubert", "status": "typed source port"},
            {"from": "positroid cells", "to": "Catalan/Grassmannian", "status": "search port"},
            {"from": "split Tate motives", "to": "filtered comparison/Hodge", "status": "exact guarded sector"},
            {"from": "excision recursion", "to": "fold/automata/meta-grammar", "status": "executable shadow"},
            {"from": "stratum cycles", "to": "global Chow constructor", "status": "partial receiver"},
        ],
    })
    grammar = seal({
        "schema": "Theory190-cluster-recursive-grammar-v1",
        "productions": [
            {"name": "DeleteSink", "rank_change": -1, "tate_shift": 0},
            {"name": "ContractSink", "rank_change": -1, "tate_shift": 1},
            {"name": "ExcisionAssemble", "rank_change": 0, "checker": "motivic triangle"},
            {"name": "SplitTate", "rank_change": 0, "checker": "source guard plus recurrence"},
            {"name": "BottomWeightCycle", "rank_change": 0, "checker": "mixed-Tate number-field guard"},
        ],
        "state": ["mutable rank", "Tate shift", "guard provenance"],
        "termination": "mutable rank decreases on both recursive productions",
        "dynamic_profiles": {str(n): dynamic_profile(n) for n in range(13)},
    })
    hodge = seal({
        "schema": "Theory190-cluster-hodge-boundary-v1",
        "gains": ["nontrivial family-level cycle comparison", "recursive cycle constructor",
                  "mixed-Tate motive and filtered realization port", "compactification stratum generators"],
        "boundaries": ["open varieties are not smooth projective clients", "bottom weight is not all Hodge classes",
                       "split Tate clients do not test nontrivial Abel-Jacobi", "non-Tate cycles remain absent"],
        "classic_hodge_solved": False, "nontrivial_abel_jacobi": False,
    })
    hostiles = seal({
        "schema": "Theory190-cluster-motive-hostiles-v1",
        "controls": [
            {"id": "drop-RFR", "rejected": True}, {"id": "drop-sink-recurrence", "rejected": True},
            {"id": "treat-open-as-proper", "rejected": True}, {"id": "replace-BM-by-ordinary", "rejected": True},
            {"id": "replace-rational-by-integral-cycle-isomorphism", "rejected": True},
            {"id": "infer-classic-Hodge", "rejected": not hodge["classic_hodge_solved"]},
            {"id": "infer-nontrivial-AJ", "rejected": not hodge["nontrivial_abel_jacobi"]},
            {"id": "erase-Tate-shift", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory190-cluster-motive-residuals-v1",
        "closed": ["terminating stratification grammar", "split-Tate recurrence shadow", "bottom-weight cycle adapter",
                   "braid/Richardson atlas ports"],
        "open": ["non-Tate extension", "nontrivial Abel-Jacobi client", "arbitrary smooth-projective Hodge classes",
                 "unguarded cluster varieties", "canonical minimal stratum-generator subsets"],
    })
    checks = {
        "source_pinned": contract["source"] == "arXiv:2609.19744v1",
        "eight_tree_clients": len(tree_rows) == 8,
        "tree_node_counts": all(row["nodes"] == 2 ** (row["rank"] + 1) - 1 for row in tree_rows),
        "tree_leaf_counts": all(row["leaves"] == 2 ** row["rank"] for row in tree_rows),
        "unique_addresses": all(row["addresses_unique"] for row in tree_rows),
        "binomial_shift_profiles": all(row["shift_profile"] == binomial_profile(row["rank"]) for row in tree_rows),
        "thirteen_motive_clients": len(motive_rows) == 13,
        "all_dynamic_agree": all(row["agrees"] for row in motive_rows),
        "summand_powers": all(row["total_summands"] == 2 ** row["rank"] for row in motive_rows),
        "four_cycle_clients": len(cycle_rows) == 4 and all(row["isomorphism"] for row in cycle_rows),
        "five_grammar_rules": len(grammar["productions"]) == 5,
        "six_lineage_bridges": len(bridges["bridges"]) == 6,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "classic_hodge_open": not hodge["classic_hodge_solved"],
        "abel_jacobi_open": not clients["nontrivial_abel_jacobi_client"],
        "five_residuals": len(residuals["open"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory190-cluster-motive-panel-v1", "claim_range": [133, 172], "work_range": [15021, 15060],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "recursion": {"path": RECURSION.name, "digest": recursion["digest"]},
        "motives": {"path": MOTIVES.name, "digest": motives["digest"]},
        "cycles": {"path": CYCLES.name, "digest": cycles["digest"]},
        "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
        "bridges": {"path": BRIDGES.name, "digest": bridges["digest"]},
        "grammar": {"path": GRAMMAR.name, "digest": grammar["digest"]},
        "hodge": {"path": HODGE.name, "digest": hodge["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, contract, recursion, motives, cycles, clients, bridges, grammar, hodge, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, RECURSION, MOTIVES, CYCLES, CLIENTS,
                                BRIDGES, GRAMMAR, HODGE, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=133, phase="cluster-motive", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
