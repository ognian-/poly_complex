"""Actual two-cycle own-image assembly; no membership oracle for external targets."""
from fractions import Fraction as Q
from math import lcm
from theory290_coherence import rational


GRAM = ((32, 0), (0, 32))
PRODUCERS = ("A=e[Z]", "B=rho_q^*e[Z]")


def assemble_image_pairings(pairings):
    """Construct the unique class in span_Q(A,B) with these two pairings."""
    if not isinstance(pairings, (tuple, list)) or len(pairings) != 2:
        raise ValueError("two exact intersection coordinates required")
    target = tuple(rational(q) for q in pairings)
    coefficients = tuple(q / 32 for q in target)
    reconstructed = tuple(sum((Q(a)*b for a, b in zip(row, coefficients)), Q(0))
                          for row in GRAM)
    if reconstructed != target:
        raise AssertionError("native image assembly failed")
    return {"schema": "Theory291NativeCycleImageAssembly-v1",
            "producer_pair": list(PRODUCERS),
            "producer_provenance": "theory291-native-cycles.md, literal degree(2,2,4) surfaces and rational automorphic projector",
            "receiver": "own rank-two rational algebraic cycle-class image",
            "intersection_coordinate_matrix": [list(row) for row in GRAM],
            "intersection_coordinates": list(map(str, target)),
            "cycle_coefficients": list(map(str, coefficients)),
            "reconstructed_coordinates": list(map(str, reconstructed)),
            "sufficient_integral_cycle_combination_denominator": 1024*lcm(*(q.denominator for q in coefficients)),
            "denominator_is_minimal": False,
            "external_target_membership_decided": False,
            "old_Theory284_producer_map_supplied": False,
            "automatic_promotions": 0}


def service(value):
    if not isinstance(value, dict) or set(value) != {"receiver", "pairings"}:
        raise ValueError("exact receiver/pairings fields required; no external target cast")
    if value["receiver"] != "theory291-native-cycle-image":
        raise ValueError("only the actual own-image receiver is available")
    return assemble_image_pairings(value["pairings"])
