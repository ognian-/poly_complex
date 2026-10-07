"""Exact advisory literature adapter controls; no atlas writes or promotion.

Run this file directly to print the receipt. It never overwrites frozen evidence.
"""
from fractions import Fraction
from itertools import product
import json


def controls():
    # Independently construct the actual H(4,3) undirected dual graph.
    vertices = tuple(product(range(3), repeat=4))
    edges = {
        tuple(sorted((v, v[:j] + ((v[j] + 1) % 3,) + v[j + 1:])))
        for v in vertices for j in range(4)
    }
    degrees = {v: sum(v in e for e in edges) for v in vertices}
    assert len(vertices) == 81 and len(edges) == 324
    assert set(degrees.values()) == {8}
    # Singleton partition gives the necessary packing inequality exactly.
    required_edges_for_five_trees = 5 * (len(vertices) - 1)
    assert len(edges) < required_edges_for_five_trees
    # 2610.06136's a=1 kernel is e^-u - e^-2u. At s=2,
    # integral u e^-bu du = 1/b^2 and Gamma(2)=1.
    actual_gamma_kernel_multiplier = Fraction(1) - Fraction(1, 4)
    actual_eta_multiplier = Fraction(1) - 2 * Fraction(1, 4)
    assert actual_gamma_kernel_multiplier != actual_eta_multiplier
    return {
        "authority": "exact-advisory-counterexample",
        "automatic_promotions": 0,
        "graph_partition": {
            "receiver": "H(4,3)", "vertices": len(vertices),
            "edges": len(edges), "degree": 8,
            "partition_parts": len(vertices),
            "five_tree_required_crossing_edges": required_edges_for_five_trees,
            "five_edge_disjoint_spanning_trees_impossible": True,
            "four_tree_existence_asserted": False,
            "Work2_flux_or_radius_conclusion": False,
        },
        "gamma_kernel_normalization": {
            "paper_id": "2610.06136", "a": 1, "s": 2,
            "actual_k1_over_zeta2": str(actual_gamma_kernel_multiplier),
            "eta2_over_zeta2": str(actual_eta_multiplier),
            "claimed_identity_rejected": True,
            "scope": "printed a=1 eta identity only; no whole-paper verdict",
        },
    }


if __name__ == "__main__":
    print(json.dumps(controls(), sort_keys=True, indent=2))
