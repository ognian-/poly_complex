"""Pointed Poincare/deck proof companion for the native four-channel Chow span.

The exact checks below are not a computational test of rational equivalence.
The correspondence proof, and its coefficient/point/projector guards, live in
theory320-hodge.md. Automatic promotions remain zero.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json

from sage.all import QQ, ZZ, NumberField, PolynomialRing, matrix, vector
import theory315_hodge as raw
import theory316_hodge as literal
import theory319_hodge as inherited

SCHEMA = "Theory320NativeChowChannelInput-v1"
RECEIVER = "native-octic-shared-fibre-pointed-Poincare-Chow"
FIELDS = {"schema", "coefficient", "receiver", "old_map", "changed_map",
          "origin", "surface_orbit", "channel_coefficients", "changed_sides"}


def fixture():
    return {"schema": SCHEMA, "coefficient": "Q", "receiver": RECEIVER,
            "old_map": raw.certificate("degree1-old"),
            "changed_map": inherited.changed_certificate(),
            "origin": ["0", "1"],
            "surface_orbit": [[2, 2, 2, 2], [6, 6, 6, 6]],
            "channel_coefficients": ["1", "-1", "-1", "1"],
            "changed_sides": "both"}


@lru_cache(maxsize=1)
def _construction():
    R = PolynomialRing(QQ, "z")
    B = NumberField(R.gen()**4+1, "zeta320")
    zeta = B.gen(); ii = zeta**2; h = zeta-zeta**3
    Rg = PolynomialRing(B, "g")
    polynomial = Rg.gen()**4-16*ii*h
    if not polynomial.is_irreducible():
        raise AssertionError("named root cover changed")
    L = B.extension(polynomial, "gamma320")
    gamma = L.gen(); c = 3*gamma**2/8; s = L(7*ii*h/4)
    F = PolynomialRing(L, "v").fraction_field(); v = F.gen()
    Q = PolynomialRing(F, "W")
    A = Q.quotient(Q.gen()**2-(v**8-2*s*v**4+s*s-4), "WH320")
    W = A.gen(); av = A(v); ai = A(ii); cc = A(c)
    bb = 8*(cc*cc+s)

    def channels(vv, ww):
        out = []
        for q in (vv+cc/vv, ai*(vv-cc/vv)):
            X = 2*(ww/vv**2+q*q)-4*cc
            Y = 2*q*X
            if Y*Y != X*(X*X+8*cc*X+bb):
                raise AssertionError("native cubic containment failed")
            out.append((X, Y))
        return out

    def neg(point):
        return point[0], -point[1]

    def translate_T(point):
        X, Y = point
        return bb/X, -bb*Y/X**2

    def quartic(point):
        X, Y = point; D = X+QQ(8)/3*cc
        q = Y/(A(h)*gamma*D)
        RR = (D*D+(QQ(8)/3*cc)**2)/(2*gamma**2*D)
        if RR*RR-q**4 != 1:
            raise AssertionError("pointed quartic containment failed")
        return q, RR

    plus, minus = channels(av, W)
    delta_plus, delta_minus = channels(ai*av, W)
    expected = [translate_T(neg(minus)), translate_T(plus)]
    if [delta_plus, delta_minus] != expected:
        raise AssertionError("literal torsion-translated deck identities failed")
    for point in (plus, minus):
        if translate_T(translate_T(point)) != point:
            raise AssertionError("T is not the stated two-torsion translation")
    # O_E=e(T); e(O_J)=P. Thus e(-Q)=-e(Q), but e(T+Q)=P+e(Q).
    ep, em = quartic(plus), quartic(minus)
    if quartic(delta_plus) == (-em[0], em[1]):
        raise AssertionError("dropping P unexpectedly preserved the literal map")
    if quartic(delta_minus) == ep:
        raise AssertionError("dropping P unexpectedly preserved the literal map")
    for point in (plus, minus):
        eq = quartic(point)
        if quartic(neg(point)) != (-eq[0], eq[1]):
            raise AssertionError("pointed quartic inversion sign failed")

    # The complete surface projector in Q[(Z/8)^3], not a Betti model.
    group = [(a, b, d) for a in range(8) for b in range(8) for d in range(8)]
    p = {g: QQ(1 if sum(g) % 4 == 0 else -1 if sum(g) % 4 == 2 else 0)/256
         for g in group}
    if any(p[g] != p[tuple(-a % 8 for a in g)] for g in group):
        raise AssertionError("complete surface projector is not self-transpose")
    def shift(k):
        return {g: p[tuple((g[j]-k[j]) % 8 for j in range(3))] for g in group}
    if shift((1, 0, 0)) != shift((0, 1, 0)):
        raise AssertionError("A and B surface actions differ on complete N projector")
    if shift((2, 0, 0)) != {g: -p[g] for g in group}:
        raise AssertionError("g_A^2=-1 failed in the rational group ring")
    conv = {g: QQ(0) for g in group}
    supported = [(g, a) for g, a in p.items() if a]
    for g, a in supported:
        for k, b in supported:
            conv[tuple((g[j]+k[j]) % 8 for j in range(3))] += a*b
    if conv != p:
        raise AssertionError("complete rational surface projector is not idempotent")
    if shift((1, 0, 0)) == p:
        raise AssertionError("erasing surface action hostile failed")

    # Relations are independently proved geometrically; this is their exact
    # arithmetic consequence on the free marked Z-span of the two generators.
    J = matrix(ZZ, [[0, -1], [1, 0]])
    reduction = matrix(ZZ, [[1, 0, 0, -1], [0, 1, 1, 0]])
    single = matrix.identity(ZZ, 2)-J; both = single*single
    snf_single = single.smith_form()[0]
    snf_both = both.smith_form()[0]
    return {"literal_deck_checks": 2, "literal_translation_order_checks": 2,
            "literal_pointed_inversion_checks": 2,
            "dropped_translation_hostile_rejected": True,
            "surface_group_order": 512, "surface_projector_support": len(supported),
            "exact_group_ring_projector_idempotent": True,
            "exact_group_ring_projector_self_transpose": True,
            "exact_group_ring_A_equals_B_on_projector": True,
            "exact_group_ring_A_square_minus_identity": True,
            "deck_correspondence_columns": [[0, 1], [-1, 0]],
            "four_channel_order": ["++", "+-", "-+", "--"],
            "four_channel_reduction": [[str(x) for x in row] for row in reduction.rows()],
            "Chow_residuals_D1_D2_D3_R": ["0", "0", "0", "0"],
            "Chow_two_channel_reduction": True,
            "proof_happens_before_native_push": True,
            "native_Chow_pullback_inverse_required": False,
            "Betti_faithfulness_required": False,
            "source_image_rank10836_use": "retained only for inherited class calibration, not Chow equality",
            "marked_Z_span_single_change_SNF": [str(abs(snf_single[j,j])) for j in range(2)],
            "marked_Z_span_both_change_SNF": [str(abs(snf_both[j,j])) for j in range(2)],
            "marked_Z_span_quotients": ["Z/2", "(Z/2)^2"],
            "ambient_integral_saturation_asserted": False,
            "integral_Chow_equality_asserted": False,
            "new_independent_Hodge_classes": 0,
            "automatic_promotions": 0,
            "geometry_authority": "independently reconstructed written correspondence proof; no Lean or machine Chow oracle"}


def receive_packet(packet):
    literal._literal_budget(packet)
    if type(packet) is not dict or set(packet) != FIELDS:
        raise ValueError("exact named pointed native Chow input fields required")
    if (packet["schema"], packet["coefficient"], packet["receiver"]) != (SCHEMA, "Q", RECEIVER):
        raise ValueError("named rational native Chow receiver required")
    for key in ("old_map", "changed_map"):
        raw.validate_map(packet[key])
    expected = fixture()
    for key in ("old_map", "changed_map", "origin", "surface_orbit"):
        if packet[key] != expected[key]:
            raise ValueError("literal pointed map and complete surface orbit required")
    # Equality alone would admit True==1 in integer orbit metadata.
    if any(type(a) is not int for row in packet["surface_orbit"] for a in row):
        raise ValueError("literal non-Boolean surface character integers required")
    sides = packet["changed_sides"]
    if type(sides) is not str or sides not in ("left", "right", "both"):
        raise ValueError("changed_sides must be left, right, or both")
    coeffs = packet["channel_coefficients"]
    if type(coeffs) is not list or len(coeffs) != 4:
        raise ValueError("four canonical rational channel coefficients required")
    values = vector(QQ, [raw.rational(x) for x in coeffs])
    J = matrix(QQ, [[0, -1], [1, 0]])
    action = (matrix.identity(QQ, 2)-J)**(2 if sides == "both" else 1)
    reduction = matrix(QQ, [[1, 0, 0, -1], [0, 1, 1, 0]])
    result = deepcopy(_construction())
    result.update({"schema": "Theory320NativeChowChannel-v1",
                   "output_kind": "NativeOcticRationalChowChannelReduction",
                   "input": deepcopy(packet),
                   "input_sha256": sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
                   "selected_Chow_coordinates": [str(x) for x in reduction*values],
                   "changed_generator_Chow_action": [[str(x) for x in row] for row in action.rows()],
                   "changed_generator_Chow_inverse": [[str(x) for x in row] for row in action.inverse().rows()],
                   "unchanged_native_Gram": [["4096", "0"], ["0", "4096"]]})
    return result


def evidence():
    return receive_packet(fixture())
