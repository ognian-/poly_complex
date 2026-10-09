"""Finite companions of a nonperfect completion obstruction and native fibres.

The countable object and restricted-product limit require the written proof;
finite supports below probe truncations, not an exhaustive infinite check.
"""
from copy import deepcopy
from math import comb


def integer(value, lo, hi):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError("bounded literal integer required")
    return value


def matmul_mod(a, b, ell):
    return [[sum(x*y for x, y in zip(row, col)) % ell for col in zip(*b)] for row in a]


def polynomial_sheet_matrix(m, ell):
    """Column j is (gamma-1)^j in the marked sheet basis gamma^s."""
    return [[(comb(j, s)*(-1)**(j-s)) % ell if s <= j else 0
             for j in range(m)] for s in range(m)]


def fibre_trace(old_m, new_m):
    if new_m % old_m:
        raise ValueError("nested native cyclic covers required")
    return [[int(j % old_m == i) for j in range(new_m)] for i in range(old_m)]


def polynomial_quotient(old_m, new_m):
    return [[int(i == j) for j in range(new_m)] for i in range(old_m)]


def translate_sheet(vector):
    return vector[-1:]+vector[:-1]


def witness_stage(order, ell):
    order = integer(order, 1, 128)
    if ell not in (2, 3, 5):
        raise ValueError("literal coefficient prime required")
    return [{"copy_index": j, "polynomial_coefficients_mod_x_to_order":
             [int(i == j) for i in range(order)]} for j in range(order)]


def reduce_witness(stage, order):
    return [{"copy_index": row["copy_index"],
             "polynomial_coefficients_mod_x_to_order": row["polynomial_coefficients_mod_x_to_order"][:order]}
            for row in stage if any(row["polynomial_coefficients_mod_x_to_order"][:order])]


def fixture(mode="completion"):
    if mode == "completion":
        return {"receiver": "ordinary-Fell-polynomial-xadic-countable-free-module",
                "coefficient": "F_ell", "ell": 2, "order": 5,
                "base_ring": "F_ell[x]", "completed_ring": "F_ell[[x]]",
                "module": "direct-sum-j>=0-S-e_j", "variance": "quotient-inverse-tower"}
    if mode == "native":
        return {"receiver": "marked-cyclic-elliptic-isogeny-countable-skyscraper",
                "coefficient": "F_ell", "ell": 2, "level": 2,
                "tau": "i", "site": "complex-topological",
                "coefficient_rank": "countable-direct-sum", "variance": "trace",
                "marking": "gamma-is-integer-translation", "probe_copies": 3}
    raise ValueError("completion or native mode required")


def completion_analysis(packet):
    f = fixture()
    if type(packet) is not dict or set(packet) != set(f):
        raise ValueError("literal nonperfect x-adic receiver required")
    for key in ("receiver", "coefficient", "base_ring", "completed_ring", "module", "variance"):
        if packet[key] != f[key]:
            raise ValueError("ordinary module, x-adic ring and inverse quotient variance required")
    ell = integer(packet["ell"], 2, 5)
    if ell not in (2, 3, 5):
        raise ValueError("prime coefficient required")
    order = integer(packet["order"], 1, 64)
    old, new = witness_stage(order, ell), witness_stage(order+1, ell)
    if reduce_witness(new, order) != old:
        raise ValueError("witness outer bond failed")
    return {"schema": "Theory328NonperfectCompletionCertificate-v1", "input": deepcopy(packet),
        "finite_witness_stage": old, "next_finite_witness_stage": new,
        "outer_bond_compatible": True, "witness_formula": "sum_(j>=0) x^j e_j",
        "completion": "restricted-product-j>=0-F_ell[[x]]; valuations tend to infinity",
        "ordinary_tensor_with_completion": "direct-sum-j>=0-F_ell[[x]]",
        "comparison_injective_not_surjective": "proved in theory328-artin.md, not finite sampling",
        "derived_limit_cohomology_degree": 0, "module_flat": True, "module_perfect": False,
        "completion_mod_x_to_order": "direct-sum-j>=0-F_ell[x]/x^order",
        "defect_x_invertible": "proved by removing finite exceptional coordinates",
        "Theory271_solid_exchange_refuted": False, "perfectoid_descent_constructed": False,
        "automatic_promotions": 0}


def native_analysis(packet):
    f = fixture("native")
    if type(packet) is not dict or set(packet) != set(f):
        raise ValueError("literal native cyclic-skyscraper receiver required")
    for key in ("receiver", "coefficient", "tau", "site", "coefficient_rank", "variance", "marking"):
        if packet[key] != f[key]:
            raise ValueError("native complex site, countable coefficients, trace and marking required")
    ell = integer(packet["ell"], 2, 5)
    if ell not in (2, 3, 5):
        raise ValueError("prime coefficient required")
    n = integer(packet["level"], 0, 4)
    copies = integer(packet["probe_copies"], 1, 8)
    old_m, new_m = ell**n, ell**(n+1)
    if new_m > 64:
        raise ValueError("finite native fibre probe budget exceeded")
    old_basis, new_basis = [polynomial_sheet_matrix(m, ell) for m in (old_m, new_m)]
    trace = fibre_trace(old_m, new_m)
    quotient = polynomial_quotient(old_m, new_m)
    trace_square = matmul_mod(trace, new_basis, ell) == matmul_mod(old_basis, quotient, ell)
    for m, basis in ((old_m, old_basis), (new_m, new_basis)):
        for j in range(m):
            column = [row[j] for row in basis]
            expected = [(column[s]+(basis[s][j+1] if j+1 < m else 0)) % ell for s in range(m)]
            if translate_sheet(column) != expected:
                raise ValueError("native generator-to-1+x identity failed")
    if not trace_square:
        raise ValueError("native fibre trace versus polynomial quotient failed")
    return {"schema": "Theory328NativeInfiniteSkyscraperCertificate-v1", "input": deepcopy(packet),
        "source_curve": "E_n=C/(ell^n Z+i Z)", "target_curve": "E=C/(Z+i Z)",
        "isogeny": "identity on C modulo nested lattices", "old_fibre_order": old_m,
        "next_fibre_order": new_m, "old_polynomial_sheet_matrix": old_basis,
        "next_polynomial_sheet_matrix": new_basis, "native_trace_matrix": trace,
        "polynomial_quotient_matrix": quotient, "trace_quotient_square": trace_square,
        "generator_acts_as_one_plus_x": True, "finite_probe_dimensions": [copies*old_m, copies*new_m],
        "actual_coefficient_stalk_dimension": "countably infinite",
        "native_cohomology": "RΓ(E_n,pi_n^* P_infinity)=direct-sum-j>=0-F_ell[C_(ell^n)] in degree0",
        "actual_limit": "restricted-product of F_ell[[x]] coefficients in degree0",
        "naive_tensor_limit": "direct-sum of F_ell[[x]] coefficients in degree0",
        "source_constructibility_hypothesis_satisfied": False,
        "source_perfect_transform_theorem_invoked_for_infinite_coefficients": False,
        "native_site_erased": False, "perfectoid_site_identified": False,
        "all_stage_argument": "theory328-artin.md", "automatic_promotions": 0}


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal packet required")
    if packet.get("receiver") == fixture()["receiver"]:
        return completion_analysis(packet)
    if packet.get("receiver") == fixture("native")["receiver"]:
        return native_analysis(packet)
    raise ValueError("unknown native receiver")


def certificate():
    return {"schema": "Theory328ArtinEvidence-v1", "automatic_promotions": 0,
            "authority": "exact finite quotient/fibre companions; countable proof in theory328-artin.md",
            "completion": completion_analysis(fixture()), "native": native_analysis(fixture("native")),
            "scope": "ordinary polynomial-module x-adic completion; not Theory271 solid tensor exchange"}
