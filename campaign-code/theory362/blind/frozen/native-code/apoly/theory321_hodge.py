"""Exact companions for Theory321's three explicitly realized Hodge receivers.

The Chow proof and native geometric realizations are in theory321-hodge.md.
Exterior linear algebra is not a Chow-faithfulness or general Hodge oracle.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
import json
from math import gcd

from sage.all import QQ, ZZ, matrix, vector
import theory315_hodge as raw
import theory320_hodge as previous

SCHEMA = "Theory321GaussianNativeChowInput-v1"
FIELDS = {"schema", "coefficient", "receiver", "old_map", "origin",
          "surface_orbit", "left_integers", "right_integers", "winding"}


def fixture():
    old = previous.fixture()
    return {"schema": SCHEMA, "coefficient": "Q", "receiver": previous.RECEIVER,
            "old_map": old["old_map"], "origin": old["origin"],
            "surface_orbit": old["surface_orbit"],
            "left_integers": [2, 1], "right_integers": [3, -2], "winding": 1}


def _integer(x):
    if type(x) is not int or x.bit_length() > 128:
        raise ValueError("literal non-Boolean integer of at most128 bits required")
    return x


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != FIELDS:
        raise ValueError("exact native Gaussian input fields required")
    ref = fixture()
    for key in ("schema", "coefficient", "receiver", "old_map", "origin", "surface_orbit"):
        # Canonical JSON distinguishes True from1, unlike ordinary equality.
        if json.dumps(packet[key], sort_keys=True) != json.dumps(ref[key], sort_keys=True):
            raise ValueError("literal native maps, origin, coefficients and complete orbit required")
    raw.validate_map(packet["old_map"])
    coeffs = []
    for key in ("left_integers", "right_integers"):
        if type(packet[key]) is not list or len(packet[key]) != 2:
            raise ValueError("each actual map requires exactly two integer coefficients")
        coeffs.extend(_integer(x) for x in packet[key])
    m, n, r, s = coeffs
    k = _integer(packet["winding"])
    a, b = m*r-n*s, m*s+n*r
    norm = a*a+b*b
    if norm != (m*m+n*n)*(r*r+s*s):
        raise AssertionError("Gaussian norm identity failed")
    action = matrix(ZZ, [[a, -b], [b, a]])
    snf = [abs(int(d)) for d in action.smith_form()[0].diagonal()]
    d = gcd(a, b)
    if snf != ([d, norm//d] if d else [0, 0]):
        raise AssertionError("marked Gaussian lattice Smith invariant failed")
    monodromy = matrix(ZZ, [[1, 0, k*a], [0, 1, k*b], [0, 0, 1]])
    log_monodromy = monodromy-matrix.identity(ZZ, 3)
    if log_monodromy**2 != 0:
        raise AssertionError("actual Kummer extension is not square-zero")
    return {"schema": "Theory321GaussianNativeChow-v1",
            "output_kind": "NativeGaussianChowAndHigherKummerTransport",
            "input": deepcopy(packet),
            "input_sha256": sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
            "four_channel_coefficients": [m*r, m*s, n*r, n*s],
            "Chow_coordinates_C_gC": [a, b], "Gaussian_norm": norm,
            "marked_lattice_action": [list(map(int, row)) for row in action.rows()],
            "marked_lattice_SNF": snf,
            "marked_lattice_index": norm if norm else None,
            "native_Betti_square": 4096*norm,
            "higher_Chow_target": "CH^3(X_native x G_m,1)_Q",
            "higher_boundary_at_0": [k*a, k*b],
            "higher_monodromy": [list(map(int, row)) for row in monodromy.rows()],
            "higher_singularity_nonzero": bool(k and norm),
            "DB_zero_cycle_detected": False,
            "new_independent_native_Hodge_classes": 0,
            "fractional_map_coefficients_allowed": False,
            "ambient_integral_Chow_claim": False,
            "automatic_promotions": 0}


def wedge(a, b):
    """Sparse exterior product; keys are increasing tuples of basis indices."""
    result = {}
    for u, cu in a.items():
        for v, cv in b.items():
            if set(u) & set(v):
                continue
            sign = -1 if sum(x > y for x in u for y in v) % 2 else 1
            key = tuple(sorted(u+v))
            result[key] = result.get(key, 0)+sign*cu*cv
    return {key: value for key, value in result.items() if value}


def _add(*forms):
    result = {}
    for form in forms:
        for key, value in form.items():
            result[key] = result.get(key, 0)+value
    return {key: value for key, value in result.items() if value}


def _form_vector(form, basis):
    return vector(QQ, [form.get(key, 0) for key in basis])


def _one(index, coefficient=1):
    return {(index,): coefficient}


def _j_one(index):
    return _one(index+1, -1) if index % 2 == 0 else _one(index-1)


def _exterior_operator(degree, derivation):
    basis = list(combinations(range(8), degree))
    columns = []
    for key in basis:
        if derivation:
            terms = []
            for replaced in range(degree):
                term = {(): 1}
                for pos, index in enumerate(key):
                    term = wedge(term, _j_one(index) if pos == replaced else _one(index))
                terms.append(term)
            result = _add(*terms)
        else:
            result = {(): 1}
            for index in key:
                result = wedge(result, _j_one(index))
        columns.append(_form_vector(result, basis))
    return matrix(QQ, columns).transpose()


@lru_cache(maxsize=1)
def _cm_calculation():
    b2, b4 = list(combinations(range(8), 2)), list(combinations(range(8), 4))
    divisors = []
    for i in range(4):
        divisors.append((f"h{i+1}", wedge(_one(2*i), _one(2*i+1))))
    for i, j in combinations(range(4), 2):
        # Actual pullbacks of[O] by p_i+p_j and p_i+[i]p_j.
        divisors.append((f"add{i+1}{j+1}", wedge(_add(_one(2*i), _one(2*j)),
                                                   _add(_one(2*i+1), _one(2*j+1)))))
        divisors.append((f"cm{i+1}{j+1}", wedge(_add(_one(2*i), _one(2*j+1, -1)),
                                                  _add(_one(2*i+1), _one(2*j)))))
    divisor_matrix = matrix(QQ, [_form_vector(f, b2) for _, f in divisors]).transpose()
    D2, D4 = _exterior_operator(2, True), _exterior_operator(4, True)
    J4 = _exterior_operator(4, False)
    pair_labels, pair_forms = [], []
    for i, j in combinations_with_replacement(range(16), 2):
        pair_labels.append([divisors[i][0], divisors[j][0]])
        pair_forms.append(wedge(divisors[i][1], divisors[j][1]))
    products = matrix(QQ, [_form_vector(f, b4) for f in pair_forms]).transpose()
    coordinate_products = matrix(QQ, [_form_vector(wedge(divisors[i][1], divisors[j][1]), b4)
                                       for i, j in combinations(range(4), 2)]).transpose()
    pivots = list(products.pivots())
    if divisor_matrix.rank() != 16 or D2.nullity() != 16 or D2*divisor_matrix != 0:
        raise AssertionError("actual16 divisors do not span rational(1,1)")
    if products.rank() != 36 or D4.nullity() != 36 or D4*products != 0:
        raise AssertionError("actual divisor products do not span rational(2,2)")
    if any(wedge(f, f) for _, f in divisors):
        raise AssertionError("elliptic point-pullback divisor has nonzero square")
    if (J4-matrix.identity(QQ, 70)).nullity() != 38:
        raise AssertionError("quarter-turn invariant hostile dimension changed")
    # Re and Im of holomorphic4-form Omega=product(x_i+i y_i), overQ.
    real, imag = {}, {}
    for indices in product((0, 1), repeat=4):
        key = tuple(2*j+indices[j] for j in range(4))
        power = sum(indices) % 4
        (real if power % 2 == 0 else imag)[key] = 1 if power < 2 else -1
    rv, iv = _form_vector(real, b4), _form_vector(imag, b4)
    if J4*rv != rv or J4*iv != iv or D4*rv != -4*iv or D4*iv != 4*rv:
        raise AssertionError("finite-quarter-turn extras are not the stated(4,0)+(0,4)")
    enlarged = products.augment(matrix(QQ, [rv, iv]).transpose())
    if enlarged.rank() != 38:
        raise AssertionError("quarter-turn extras failed independence")
    named = wedge(divisors[4][1], divisors[2][1])  # ker(p1+p2) intersect p3^-1(O)
    if coordinate_products.augment(matrix(QQ, [_form_vector(named, b4)]).transpose()).rank() != 7:
        raise AssertionError("named new surface stayed in the old6 coordinate span")
    def sparse(form):
        return [{"indices": list(k), "coefficient": int(v)} for k, v in sorted(form.items())]
    return {"schema": "Theory321CMFourfoldDivisorCeiling-v1",
            "receiver": "E_i^4 over C; E_i:y^2=x^3-x; i(x,y)=(-x,i*y)",
            "basis_H1": [s for j in range(1, 5) for s in (f"x{j}", f"y{j}")],
            "NS_Q_rank": 16, "H22_Q_rank": 36, "divisor_product_rank": 36,
            "coordinate_product_rank": int(coordinate_products.rank()),
            "quarter_turn_fixed_H4_rank": 38, "quarter_turn_false_positive_rank": 2,
            "all_divisor_self_products_zero": True,
            "actual_pair_surface_count": 120,
            "basis_product_labels": [pair_labels[p] for p in pivots],
            "basis_product_vectors": [sparse(pair_forms[p]) for p in pivots],
            "divisor_classes": [{"name": name, "class": sparse(f)} for name, f in divisors],
            "outside_coordinate_span_surface": {"equations": ["P1+P2=O", "P3=O"], "class": sparse(named)},
            "quarter_turn_extra_ReOmega": sparse(real), "quarter_turn_extra_ImOmega": sparse(imag),
            "nondivisor_Hodge_quotient_dimension": 0,
            "Chow_kernel_vanishes_asserted": False,
            "integral_saturation_asserted": False,
            "geometric_divisors_defined_over": "Q(i)",
            "all_Hodge_classes_over_Q_field_of_definition_asserted": False,
            "automatic_promotions": 0}


def cm_ceiling():
    return deepcopy(_cm_calculation())


def evidence():
    inherited = previous._construction()  # necessary dependency, not a trust replay
    return {"schema": "Theory321HodgeEvidence-v1", "baseline_commit": "fcf101acfacfe528f40b330af5794ca3fd3308a5",
            "native": receive_packet(fixture()), "cm_fourfold": cm_ceiling(),
            "inherited_dependency": {k: inherited[k] for k in ("Chow_two_channel_reduction",
                                      "exact_group_ring_projector_idempotent", "proof_happens_before_native_push")},
            "proof_authority": "receiver-local written proof plus exact exterior/integer arithmetic; not formal Chow verification",
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True))
