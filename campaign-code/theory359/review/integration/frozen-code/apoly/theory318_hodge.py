"""Actual branch-permutation transport below the native c-fixing base.

This exact receiver is the named shared degree-one octic pilot.  Its cycle
conclusion uses the pinned geometric proof in theory318-hodge.md, not merely
a matrix or field-degree observation.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json

from sage.all import QQ, NumberField, PolynomialRing, matrix, vector, identity_matrix
import theory315_hodge as raw
import theory316_hodge as literal

SCHEMA = "Theory318NativeBranchInput-v1"
RECEIVER = "native-octic-shared-degree1-below-channel-base"


@lru_cache(maxsize=1)
def _construction():
    R = PolynomialRing(QQ, "z")
    B = NumberField(R.gen() ** 4 + 1, "zeta318")
    zeta = B.gen(); ii = zeta ** 2; h = zeta - zeta ** 3
    P = PolynomialRing(B, "g")
    defining = P.gen() ** 4 - 16 * ii * h
    if not defining.is_irreducible():
        raise AssertionError("named branch cover is not degree four")
    L = B.extension(defining, "gamma318")
    gamma = L.gen(); c = QQ(3) / 8 * gamma ** 2
    s = L(7 * ii * h / 4); k = L(8) / 3
    if c ** 2 != L(9 * ii * h / 4) or c ** 4 != s * s - 4 or gamma ** 2 != k * c:
        raise AssertionError("native branch relations failed")
    if gamma.minpoly().degree() != 4:
        raise AssertionError("relative field degree lost")
    F = PolynomialRing(L, "v").fraction_field(); v = F.gen()
    Q = PolynomialRing(F, "W")
    H = v ** 8 - 2 * s * v ** 4 + s * s - 4
    A = Q.quotient(Q.gen() ** 2 - H, "WH318"); W = A.gen()
    av = A(v); hi = A(h); ai = A(ii)

    def channels(cvalue, wvalue):
        Z = wvalue / av ** 2
        answer = []
        for q in (av + cvalue / av, ai * (av - cvalue / av)):
            X = 2 * (Z + q * q) - 4 * cvalue
            Y = 2 * q * X
            if Y * Y != X * (X * X + 8 * cvalue * X + 8 * (cvalue * cvalue + s)):
                raise AssertionError("literal channel cubic equation failed")
            answer.append((X, Y))
        return answer

    def composite(X, Y, cvalue, gvalue):
        D = X + k * cvalue
        q = Y / (hi * gvalue * D)
        RR = (D * D + k * k * cvalue * cvalue) / (2 * gvalue * gvalue * D)
        if RR * RR - q ** 4 != 1:
            raise AssertionError("literal quartic composite failed")
        return q, RR

    base_channels = channels(A(c), W)
    base_maps = [composite(X, Y, A(c), A(gamma)) for X, Y in base_channels]
    changed_channels_tau = channels(-A(c), -W)
    if changed_channels_tau[0] != (-base_channels[1][0], ai * base_channels[1][1]):
        raise AssertionError("plus-channel branch-permutation map failed")
    if changed_channels_tau[1] != (-base_channels[0][0], -ai * base_channels[0][1]):
        raise AssertionError("minus-channel signed branch-permutation map failed")
    changed_maps_tau = [composite(X, Y, -A(c), ai * A(gamma))
                        for X, Y in changed_channels_tau]
    if changed_maps_tau[0] != (-base_maps[1][0], base_maps[1][1]):
        raise AssertionError("quartic plus branch covariance failed")
    if changed_maps_tau[1] != base_maps[0]:
        raise AssertionError("quartic minus branch covariance failed")
    # A dropped minus in the return channel changes a literal map, not only
    # an interpretation of its class.
    wrong_return = (-base_channels[0][0], ai * base_channels[0][1])
    if wrong_return == changed_channels_tau[1]:
        raise AssertionError("wrong-sign hostile ceased to distinguish maps")
    J = matrix(QQ, [[0, -1], [1, 0]])
    rows = []
    for a in range(4):
        sigma = L.hom([L(ii) ** a * gamma], L)
        if sigma(c) != (-1) ** a * c or sigma(s) != s:
            raise AssertionError("branch automorphism changed native curve")
        if sigma(gamma) != L(ii) ** a * gamma:
            raise AssertionError("quartic deck group failed")
        # Shared two-side cycle: both channels change by J^a. In the native
        # channel quotient C--=-C++, C-+=C+-=g*C++.
        channel = J ** a
        coeff = [channel[0, 0] ** 2 - channel[1, 0] ** 2,
                 2 * channel[0, 0] * channel[1, 0]]
        action = (-1) ** a * identity_matrix(QQ, 2)
        if coeff != [(-1) ** a, 0]:
            raise AssertionError("native channel reduction failed")
        rows.append({"power": a, "gamma_phase": ["1", "i", "-1", "-i"][a],
                     "c_sign": (-1) ** a,
                     "channel_action": [[int(x) for x in row] for row in channel.rows()],
                     "native_class_action": [[int(x) for x in row] for row in action.rows()]})
    return {"base_absolute_degree": 4, "c_fixing_base_absolute_degree": 8,
            "map_extension_absolute_degree": 16,
            "base_field": "B=Q(zeta8)", "c_fixing_field": "K=B(c)",
            "map_field": "L=B(gamma), gamma^4=16*i*sqrt(2)",
            "native_parameter": "s=7*i*sqrt(2)/4", "c_square": "9*i*sqrt(2)/4",
            "gamma_square": "(8/3)*c", "quartic_irreducible_over_B": True,
            "literal_channel_cubic_checks": 4, "literal_quartic_composite_checks": 4,
            "literal_branch_transport_checks": 4,
            "branch_table": rows, "wrong_return_sign_rejected": True,
            "class_gram": [[4096, 0], [0, 4096]],
            "base_B_trace_projection": [[0, 0], [0, 0]],
            "base_K_trace_projection": [[1, 0], [0, 1]],
            "minimal_nonzero_class_field": "K=B(c)",
            "minimal_nonzero_class_degree_over_B": 2,
            "original_Chow_generator_descent_asserted": False,
            "elliptic_pointed_projector_origin": {"q": "0", "R": "1", "field": "Q subset B"},
            "Theta_N_origin_change_preserves_projected_class_not_Chow_generator": True,
            "curve_swap": "tau(x,y,z)=(y,x,z); v fixed, WH negated",
            "channel_transport": ["f[-c,+] tau=(-X,+iY) f[c,-]",
                                  "f[-c,-] tau=(-X,-iY) f[c,+]"],
            "quartic_transport": ["e[-c,i*gamma,+] tau=alpha2 e[c,gamma,-]",
                                  "e[-c,i*gamma,-] tau=e[c,gamma,+]"],
            "raw_branch_relabeling_without_transport_valid": False}


def fixture():
    return {"schema": SCHEMA, "coefficient": "Q", "receiver": RECEIVER,
            "map_certificate": raw.certificate("degree1-old"),
            "branch_power": 1, "combination": ["1", "0"]}


def receive_packet(packet):
    literal._literal_budget(packet)
    if type(packet) is not dict or set(packet) != {"schema", "coefficient", "receiver", "map_certificate", "branch_power", "combination"}:
        raise ValueError("exact named branch-pilot fields required")
    if packet["schema"] != SCHEMA or packet["coefficient"] != "Q" or packet["receiver"] != RECEIVER:
        raise ValueError("named rational native octic branch receiver required")
    checked = raw.validate_map(packet["map_certificate"])
    if packet["map_certificate"] != raw.certificate("degree1-old"):
        raise ValueError("this pilot requires the literal shared degree-one map")
    a = packet["branch_power"]
    if type(a) is not int or a not in range(4):
        raise ValueError("literal branch power zero through three required")
    values = packet["combination"]
    if type(values) is not list or len(values) != 2:
        raise ValueError("two rational class coordinates required")
    v = vector(QQ, [raw.rational(x) for x in values])
    result = deepcopy(_construction())
    A = matrix(QQ, result["branch_table"][a]["native_class_action"])
    result.update({"schema": "Theory318NativeBranchDescent-v1",
                   "output_kind": "NativeOcticBranchPermutationDescent",
                   "input": deepcopy(packet),
                   "input_sha256": sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
                   "raw_map_checked": checked, "selected_action_on_class": [str(x) for x in A * v],
                   "requested_class_representable_over_B": not any(v),
                   "requested_class_representable_over_K": True,
                   "proper_trace_cycle_recipe": "D_K=(pi_LK)_*(a*C+b*g^*C)/2",
                   "geometry_authority": "written proof with pinned native K-average, degree64 graph correspondence and full source-image theorem",
                   "automatic_promotions": 0})
    return result


def evidence():
    result = receive_packet(fixture())
    result["evidence_revision"] = 2
    result["supersedes"] = "theory318-hodge.json"
    result["revision_reason"] = "explicit Q-rational elliptic origin fixes B-defined pointed projectors; mathematical class unchanged"
    result["inherited_geometry_pins"] = {
        "theory297-geometry.md": "11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070",
        "theory298-geometry.md": "44adf656e3e6dc0262ba3e297e18c8a704e8076a9cd02e9495aa5c1968577524",
        "theory313-hodge.md": "aa178c7bf2053bc2a2373d59ec06e703fafc3f4d77131f724047bbe5a54fe741",
        "theory315-hodge.md": "080135c1a7632b4bf1ce9439fbaebe6a32473a2405735bef9d82d2e55262b28a",
        "theory317-hodge.md": "a29d0e4eef4197f88caf857f80fb658fd5904e0084f10f22ca876cff5b845fb4"}
    result["first_origin"] = "manual literal c-sign channel transport, before external source use"
    result["new_source_theorem_imported"] = False
    return result


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
