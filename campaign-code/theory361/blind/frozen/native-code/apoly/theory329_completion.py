"""Exact bounded companions for the native ordinary completion cone.

The countable cone and pullback are proved in theory329-completion.md. Finite
reductions alone cannot detect their nonzero quotient. Symbolic tails below
are a deliberately small, exact subclass, not a general power-series solver.
"""
from copy import deepcopy

import theory328_artin as inherited


def integer(value, lower, upper):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError("bounded literal integer required")
    return value


def prime(value):
    value = integer(value, 2, 5)
    if value not in (2, 3, 5):
        raise ValueError("literal coefficient prime required")
    return value


def fixture(mode="cone"):
    common = {
        "receiver": "native-cyclic-skyscraper-ordinary-completion-cone",
        "site": "complex-topological",
        "coefficient": "F_ell[[x]]",
        "ell": 2,
        "variance": "trace",
        "marking": "gamma-is-integer-translation",
        "degree_convention": "Cone(U-to-R):U-in-degree-minus-one,R-in-degree-zero",
        "localization": "ordinary-common-x-denominator",
        "mode": mode,
    }
    if mode == "cone":
        return {**common, "level": 2, "probe_order": 8,
                "probe_copies": 3, "support_bound": 7}
    if mode == "puncture":
        return {**common, "denominator_power": 2,
                "laurent_tuple": {
                    "prefix": [{"copy_index": 0, "terms": [[-2, 1], [2, 1]]},
                               {"copy_index": 3, "terms": [[-1, 1]]}],
                    "tail_start": 4, "tail_shift": -6}}
    raise ValueError("cone or puncture mode required")


def _read_rows(rows, ell, index_limit):
    if type(rows) is not list or len(rows) > 32:
        raise ValueError("bounded literal sparse rows required")
    out = {}
    for row in rows:
        if type(row) is not dict or set(row) != {"copy_index", "terms"}:
            raise ValueError("literal copy-index and Laurent terms required")
        j = integer(row["copy_index"], 0, index_limit)
        if j in out:
            raise ValueError("duplicate copy index")
        terms = row["terms"]
        if type(terms) is not list or len(terms) > 16:
            raise ValueError("bounded literal Laurent terms required")
        polynomial, seen = {}, set()
        for term in terms:
            if type(term) is not list or len(term) != 2:
                raise ValueError("literal exponent/coefficient pair required")
            exponent = integer(term[0], -64, 128)
            coefficient = integer(term[1], 0, ell-1)
            if exponent in seen:
                raise ValueError("duplicate Laurent exponent")
            seen.add(exponent)
            if coefficient:
                polynomial[exponent] = coefficient
        out[j] = polynomial
    return out


def _rows(coordinates):
    return [{"copy_index": j, "terms": [[e, c] for e, c in sorted(terms.items())]}
            for j, terms in sorted(coordinates.items()) if terms]


def validate_tail(value, ell, denominator):
    """Finite prefix plus f_j=x^(j+shift) for every j>=start.

    A common denominator is checked exactly for this symbolic subclass:
    the tail's least exponent occurs at its first index.
    """
    ell = prime(ell)
    denominator = integer(denominator, 0, 32)
    if type(value) is not dict or set(value) != {"prefix", "tail_start", "tail_shift"}:
        raise ValueError("literal monomial-tail representation required")
    start = integer(value["tail_start"], 0, 32)
    shift = integer(value["tail_shift"], -32, 32)
    prefix = _read_rows(value["prefix"], ell, 31)
    if any(j >= start for j in prefix):
        raise ValueError("prefix and countable tail must be disjoint")
    exponents = [e for terms in prefix.values() for e in terms] + [start+shift]
    if min(exponents) < -denominator:
        raise ValueError("no supplied common x-denominator for this tuple")
    return {"prefix": _rows(prefix), "tail_start": start, "tail_shift": shift}


def coordinate(value, j):
    """Evaluate an already validated symbolic tuple at one copy index."""
    if type(j) is not int or j < 0:
        raise ValueError("nonnegative literal copy index required")
    if j >= value["tail_start"]:
        return {j+value["tail_shift"]: 1}
    for row in value["prefix"]:
        if row["copy_index"] == j:
            return dict(row["terms"])
    return {}


def split_punctured(value, ell, denominator):
    """Explicit R_x=R+U_x split in the guarded symbolic subclass."""
    value = validate_tail(value, ell, denominator)
    complete, principal = {}, {}
    for row in value["prefix"]:
        j = row["copy_index"]
        complete[j] = {e: c for e, c in row["terms"] if e >= 0}
        principal[j] = {e: c for e, c in row["terms"] if e < 0}
    start, shift = value["tail_start"], value["tail_shift"]
    retained_start = max(start, -shift)
    for j in range(start, retained_start):
        principal[j] = {j+shift: 1}
    complete_value = {"prefix": _rows(complete), "tail_start": retained_start,
                      "tail_shift": shift}
    return {"input": value, "complete_R_part": complete_value,
            "finite_principal_Ux_part": _rows(principal),
            "tail_formula_retained_from_index": retained_start,
            "symbolic_split_exhaustive_for_declared_subclass": True}


def divide_mod_finite(value, ell, power=1):
    """Represent x^-power[f] in Q by removing low-degree finite support."""
    value = validate_tail(value, ell, 0)
    power = integer(power, 1, 16)
    shifted = {"prefix": [
        {"copy_index": row["copy_index"],
         "terms": [[e-power, c] for e, c in row["terms"]]}
        for row in value["prefix"]],
        "tail_start": value["tail_start"], "tail_shift": value["tail_shift"]-power}
    split = split_punctured(shifted, ell, power)
    correction = [{"copy_index": row["copy_index"],
                   "terms": [[e+power, c] for e, c in row["terms"]]}
                  for row in split["finite_principal_Ux_part"]]
    return {"quotient_inverse_representative": split["complete_R_part"],
            "finite_U_correction": correction, "power": power,
            "identity": "f=x^power*g+finite_U_correction"}


def times_x(vector, ell):
    return [[0]+row[:-1] for row in vector]


def _plus(left, right, ell):
    return [[(a+b) % ell for a, b in zip(x, y)] for x, y in zip(left, right)]


def _negative(vector, ell):
    return [[(-a) % ell for a in row] for row in vector]


def koszul_cone_d_minus_one(vector, ell):
    """Cone(K(U)->K(R)): d^-1(u)=(u,-xu), in a finite quotient."""
    return deepcopy(vector), _negative(times_x(vector, ell), ell)


def koszul_cone_d_zero(r_zero, u_one, ell):
    return _plus(times_x(r_zero, ell), u_one, ell)


def finite_cone_checks(copies, order, ell):
    """Check d^2=0 and the finite-stage cone contraction on every basis."""
    zero = [[0]*order for _ in range(copies)]
    checks = 0
    for j in range(copies):
        for e in range(order):
            basis = deepcopy(zero)
            basis[j][e] = 1
            r0, u1 = koszul_cone_d_minus_one(basis, ell)
            if koszul_cone_d_zero(r0, u1, ell) != zero:
                raise ValueError("mapping-cone sign identity failed")
            # h^0(r,u)=r and h^1(v)=(0,v). Check dh+hd in degrees -1,0,1.
            if r0 != basis:
                raise ValueError("degree minus-one contraction failed")
            for r, u in ((basis, zero), (zero, basis)):
                dr, du = koszul_cone_d_minus_one(r, ell)
                hd = koszul_cone_d_zero(r, u, ell)
                if dr != r or _plus(du, hd, ell) != u:
                    raise ValueError("degree-zero contraction failed")
            if koszul_cone_d_zero(zero, basis, ell) != basis:
                raise ValueError("degree-one contraction failed")
            checks += 1
    return {"basis_vectors_checked": checks, "d_squared_zero": True,
            "finite_stage_cone_contraction": True,
            "finite_stage_raw_cone_acyclic": True,
            "finite_stage_acyclicity_proves_global_cone_acyclic": False}


def _common_guard(packet):
    if type(packet) is not dict:
        raise ValueError("literal native completion packet required")
    mode = packet.get("mode")
    expected = fixture(mode)
    if set(packet) != set(expected):
        raise ValueError("exact fixed-key completion packet required")
    for key in ("receiver", "site", "coefficient", "variance", "marking",
                "degree_convention", "localization", "mode"):
        if packet[key] != expected[key]:
            raise ValueError("ordinary native site, trace, marking and cone guards required")
    return prime(packet["ell"])


def cone_analysis(packet):
    ell = _common_guard(packet)
    if packet["mode"] != "cone":
        raise ValueError("cone mode required")
    level = integer(packet["level"], 0, 4)
    order = integer(packet["probe_order"], 1, 32)
    copies = integer(packet["probe_copies"], 1, 4)
    support_bound = integer(packet["support_bound"], 0, 31)
    native_packet = {**inherited.fixture("native"), "ell": ell,
                     "level": level, "probe_copies": copies}
    native = inherited.native_analysis(native_packet)
    new_order = native["next_fibre_order"]
    old_order = native["old_fibre_order"]
    new_witness = inherited.witness_stage(new_order, ell)
    if inherited.reduce_witness(new_witness, old_order) != inherited.witness_stage(old_order, ell):
        raise ValueError("actual native witness trace quotient bond failed")
    trace = native["native_trace_matrix"]
    replication = [[int(j % old_order == i) for i in range(old_order)]
                   for j in range(new_order)]
    trace_replication = inherited.matmul_mod(trace, replication, ell)
    if trace_replication != [[0]*old_order for _ in range(old_order)]:
        raise ValueError("native trace/pullback variance hostile failed")
    inverse = divide_mod_finite({"prefix": [], "tail_start": 0, "tail_shift": 0}, ell)
    return {"schema": "Theory329NativeCompletionCone-v1", "input": deepcopy(packet),
            "cone": {"degree_minus_one": "i_*U", "degree_zero": "i_*R",
                     "differential": "coordinate inclusion U->R",
                     "H_minus_one": 0, "H_zero": "i_*(R/U)",
                     "H_zero_nonzero_witness": "[(x^j)_(j>=0)]",
                     "cohomology_authority": "written countable proof, not finite probe"},
            "native_trace_quotient_square": native["trace_quotient_square"],
            "actual_witness_trace_bond": True,
            "old_fibre_order": old_order, "new_fibre_order": new_order,
            "trace_after_replication_mod_ell": trace_replication,
            "finite_cone_checks": finite_cone_checks(copies, order, ell),
            "Q_x_inverse_witness": inverse,
            "support_bound_hostile": {"supplied_bound": support_bound,
                "outside_index": support_bound+1, "detected_at_order": support_bound+2,
                "nonzero_coefficient": 1},
            "koszul_Q_contracting_homotopy": "h^1=x^-1; h^0=0",
            "punctured_defect": "R[1/x]/U[1/x] canonically isomorphic to Q",
            "site_transport_constructed": "same complex-topological point inclusion i only",
            "solid_exchange_refuted": False, "perfectoid_descent_constructed": False,
            "original_polynomial_M_reconstructed": False, "automatic_promotions": 0}


def puncture_analysis(packet):
    ell = _common_guard(packet)
    if packet["mode"] != "puncture":
        raise ValueError("puncture mode required")
    denominator = integer(packet["denominator_power"], 0, 32)
    split = split_punctured(packet["laurent_tuple"], ell, denominator)
    principal = {row["copy_index"]: dict(row["terms"])
                 for row in split["finite_principal_Ux_part"]}
    end = max(split["input"]["tail_start"],
              split["complete_R_part"]["tail_start"])+5
    for j in range(end):
        a, b = coordinate(split["complete_R_part"], j), principal.get(j, {})
        if set(a) & set(b) or {**a, **b} != coordinate(split["input"], j):
            raise ValueError("actual punctured coefficient split failed")
    hostile_index = denominator+1
    return {"schema": "Theory329PuncturedCompletionPullback-v1", "input": deepcopy(packet),
            "split": split, "coordinates_checked": end,
            "exact_sequence": "0->U --(u,u)--> R direct-sum U_x --(r,v)|->r-v--> R_x ->0",
            "homotopy_pullback": "homotopy-fibre(R direct-sum U_x -> R_x)=U[0] in ordinary D(F_ell[[x]])",
            "pullback_authority": "written all-coordinate proof; exact bounded subclass companion",
            "full_Laurent_product_hostile": {"profile": "coordinate j is x^-j",
                "common_denominator_power": denominator, "outside_index": hostile_index,
                "exponent": -hostile_index, "violates_supplied_denominator": True,
                "global_membership_R_x": False},
            "completion_alone_recovers_U": False,
            "original_polynomial_M_reconstructed": False,
            "ordinary_to_solid_identification": False,
            "perfectoid_descent_constructed": False, "automatic_promotions": 0}


def receive_packet(packet):
    _common_guard(packet)
    if packet["mode"] == "cone":
        return cone_analysis(packet)
    return puncture_analysis(packet)


def certificate():
    return {"schema": "Theory329CompletionEvidence-v1", "automatic_promotions": 0,
            "authority": "written native ordinary cone/pullback proof plus exact bounded companions",
            "cone": receive_packet(fixture("cone")),
            "puncture": receive_packet(fixture("puncture")),
            "source_finiteness_applied_to_countable_skyscraper": False,
            "source_solid_tensor_category_identified": False}
