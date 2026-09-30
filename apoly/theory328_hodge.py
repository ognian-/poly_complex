"""Exact companions to a geometric Kummer membrane recipe and native bar transfer.

No scalar regulator germ, numerical elliptic integral, singular triangulation,
strict singular cup comparison, or automatic mathematical promotion is produced.
The unbounded constructions and geometric guards are in theory328-hodge.md.
"""
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product
import json

import theory325_fold as native
import theory327_hodge as finite

BASELINE = "be948d40a09af157bb23d0d8cbea1f9b420e8962"
SCHEMA = "Theory328NativeHodgeInput-v1"


@dataclass(frozen=True)
class Gaussian:
    real: Q = Q(0)
    imag: Q = Q(0)

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Gaussian) else Gaussian(Q(value))

    def __add__(self, other):
        other = self.coerce(other)
        return Gaussian(self.real+other.real, self.imag+other.imag)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.real, -self.imag)

    def __sub__(self, other):
        return self+self.coerce(other).__neg__()

    def __rsub__(self, other):
        return self.coerce(other)+self.__neg__()

    def __mul__(self, other):
        other = self.coerce(other)
        return Gaussian(self.real*other.real-self.imag*other.imag,
                        self.real*other.imag+self.imag*other.real)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        norm = other.real**2+other.imag**2
        if not norm:
            raise ZeroDivisionError("Gaussian denominator is zero")
        return self*Gaussian(other.real/norm, -other.imag/norm)

    def __rtruediv__(self, other):
        return self.coerce(other)/self

    def __pow__(self, exponent):
        if type(exponent) is not int or exponent < 0:
            raise ValueError("nonnegative literal power required")
        result = Gaussian(Q(1))
        for _ in range(exponent):
            result = result*self
        return result


def elliptic(value, parameter):
    return value*(value-1)*(value-parameter)


def lift_coordinates(parameter, s):
    """Literal D cut in the Kummer product; no square-root value is entered."""
    a, s = Gaussian.coerce(parameter), Q(s)
    x = (a*s*s+1)/(s*s+a)
    z = Gaussian(Q(0), Q(-1))*s*(a*a-1)/(s*s+a)
    y = (x-1)*z
    return x, z, y, 1/x


def kummer_checks():
    a = Gaussian(Q(-1), Q(1, 16))
    values = (Q(-1), Q(-3, 4), Q(-1, 2), Q(0), Q(1, 2), Q(3, 4), Q(1))
    for s in values:
        x, z, y, x2 = lift_coordinates(a, s)
        opposite = lift_coordinates(a, -s)
        assert x == opposite[0] and z == -opposite[1] and y == -opposite[2]
        assert z*z == (x-a)*(a*x-1)
        assert y*y == x*x*elliptic(x, a)*elliptic(x2, a)
        if abs(s) != 1:
            assert elliptic(x, a) != Gaussian()
    assert lift_coordinates(a, Q(0))[0] == 1/a
    assert lift_coordinates(a, Q(1))[0] == Gaussian(Q(1))
    # Stokes primitive alpha=u1 du2 vanishes on the comparison loop u1=0.
    # The derivative term in the ruled-strip integral is a total derivative.
    return {
        "schema": "Theory328KummerLiftCompanion-v1",
        "parameter": ["-1", "1/16"], "cut_samples": len(values),
        "literal_product_and_parity_identities": True,
        "first_Abel_lift_period": "0, by odd derivative and fixed branch",
        "second_Abel_lift_period": "actual closed elliptic path integral lambda2 in Lambda_a; not entered scalar",
        "ambient_membrane_recipe": "Abel-lift ruled strip plus rational and exceptional caps",
        "raw_holomorphic_integral": "integral_-1^1 u1(s) dx2(s)/w2(s)",
        "recipe_authority": "written geometric construction; exact samples check only rational identities",
        "singular_triangulation_or_cap_coordinates_emitted": False,
        "Gauss_Manin_global_primitive_constructed": False,
        "regularized_Asakura_scalar_or_numeric_bound_produced": False,
        "period_gauge_and_Tate_normalization_retained": True,
        "automatic_promotions": 0
    }


def bar_anchor(word, gauge=Q(1, 2)):
    return native.extend(native.bar_projection(word, gauge), native.bar_inclusion)


def native_log_transfer(word, gauge=Q(1, 2)):
    """Ibar R327 Pbar on the actual infinite Laurent Cech relative cone.

    This is J-relative, not identity-prefix, comodule data.
    """
    projected = native.bar_projection(word, gauge)
    acted = native.extend(projected, finite.bar_log)
    return native.extend(acted, native.bar_inclusion)


def anchored_coproduct(word, gauge):
    out = {}
    for cut in range(1, len(word)):
        left, right = word[:cut], word[cut:]
        sign = native.koszul(native.word_degree(left))
        for a, c in bar_anchor(left, gauge).items():
            for b, d in native_log_transfer(right, gauge).items():
                out = native.add(out, {(a, b): sign*c*d})
    return out


def native_unary_log(cell):
    return {(target,): native.koszul(native.degree(cell))*c
            for target, c in native.log_action_cell(cell).items()}


def unary_log_homotopy(cell, gauge):
    """Q=h r on compact-support K; b Q-Q b = r_K-rhat_1."""
    return native.extend(native_unary_log(cell),
                         lambda w: {(target,): -c for target, c in native.h_cell(w[0], gauge).items()})


def native_checks(max_arity=3, gauge=Q(1, 2)):
    if type(max_arity) is not int or not 1 <= max_arity <= 4:
        raise ValueError("literal companion arity in 1..4 required")
    q = Q(gauge)
    alphabet = (("f0", 0), ("fi", 0), ("g", 0), ("c0", 0),
                ("ci", 0), ("b", -1), ("a0", 0), ("ai", -2))
    checked = 0
    for n in range(1, max_arity+1):
        words = product(alphabet, repeat=n) if n <= 3 else (
            tuple(alphabet[(i+j*k) % len(alphabet)] for j in range(n))
            for i in range(8) for k in range(8))
        for word in words:
            out = native_log_transfer(word, q)
            differential = lambda v: native.extend(v, native.bar_d)
            action = lambda v: native.extend(v, lambda w: native_log_transfer(w, q))
            assert not native.add(differential(out), action(native.bar_d(word)))
            assert not action(out)
            assert native.coproduct(out) == anchored_coproduct(word, q)
            assert native.extend(out, lambda w: native.bar_projection(w, q)) == native.extend(
                native.bar_projection(word, q), finite.bar_log)
            checked += 1
    # Actual compact-support Laurent cells, including large exponents.
    kernel = (("f0", 1), ("fi", -1), ("g", 0), ("g", 10000),
              ("g", -10000), ("a0", 0), ("ai", -2), ("b", -1))
    for cell in kernel:
        lhs = native.add(native.bar_d((cell,), binary=False), {})
        hom = unary_log_homotopy(cell, q)
        b_hom = native.extend(hom, lambda w: native.bar_d(w, binary=False))
        hom_b = native.extend(lhs, lambda w: unary_log_homotopy(w[0], q))
        difference = native.add(native_unary_log(cell),
                                native.scale(native_log_transfer((cell,), q), -1))
        assert native.add(b_hom, native.scale(hom_b, -1)) == difference
    # Native action leaves K and uses actual cone enhancement at higher stages.
    word = (("f0", 1), ("c0", 0))
    out = native_log_transfer(word, q)
    identity_prefix = {}
    for target, c in native_log_transfer(word[1:], q).items():
        identity_prefix = native.add(identity_prefix,
            {((word[0],), target): native.koszul(native.word_degree(word[:1]))*c})
    assert native.coproduct(out) != identity_prefix
    return {"schema": "Theory328NativeAnchoredLogCompanion-v1",
            "gauge": str(q), "max_arity": max_arity,
            "native_words_checked": checked, "exhaustive_through_arity": min(3, max_arity),
            "arity4_scope": "64 deterministic crossed words, when requested",
            "native_receiver": "actual infinite Laurent Cech relative cone on (P1_Q,{0,infinity})",
            "chain_square_comparison_and_anchored_coproduct": True,
            "unary_compact_support_log_homotopy_cells": len(kernel),
            "large_Laurent_exponents_not_truncated": True,
            "identity_prefix_comodule_claim_rejected": True,
            "full_singular_Betti_multiplicative_map_constructed": False,
            "inherited_W_preservation_claimed": False,
            "all_arity_authority": "finite-series native coalgebra SDR and written composition proof",
            "automatic_promotions": 0}


def singular_integration_obstruction():
    """Actual interval f=t, omega=dt: de Rham integration is not strict AW."""
    return {"receiver": "smooth singular interval [0,1] with ordered AW cup",
            "de_Rham_integral_f_wedge_omega": "1/2",
            "AW_integrated_f_cup_omega": "0",
            "reversed_endpoint_variant": "1",
            "strict_multiplicative_integration": False,
            "cheapest_falsifier": "1/2 != 0 (and 1/2 != 1)",
            "not_an_obstruction_to_A_infinity_or_E_infinity_comparison": True}


def fixture(mode="relative"):
    common = {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
              "coefficient": "Q;analytic-geometric-comparison-over-C",
              "authority": "native written construction plus exact bounded companion; no automatic promotion"}
    if mode == "relative":
        return {**common, "receiver": "actual-Laurent-Cech-relative-cone",
                "comparison": "J-relative-anchored-bar;not-identity-prefix-or-singular-cup",
                "periods": ["1", "2*pi*i"], "gauge": "1/2", "max_arity": 3}
    if mode == "membrane":
        return {**common, "receiver": "fixed-Kummer-cut-Abel-lift-ruled-strip",
                "parameter_sector": "0<|a+1|<1/8;Im(a)>0",
                "membrane": "geometric-strip-plus-rational-and-exceptional-caps;not-triangulation-output",
                "normalization": "raw-KLM-holomorphic-test;Asakura-Tate-period-gauge-debt-retained"}
    raise ValueError("unknown literal mode")


def analysis(packet):
    if type(packet) is not dict:
        raise ValueError("literal native packet required")
    expected = fixture(packet.get("mode"))
    variable = {"gauge", "max_arity"} if packet["mode"] == "relative" else set()
    if set(packet) != set(expected) or any(packet[k] != v for k, v in expected.items() if k not in variable):
        raise ValueError("unknown field or changed native authority/receiver/period guard")
    if packet["mode"] == "relative":
        q = Q(packet["gauge"])
        if type(packet["gauge"]) is not str or str(q) != packet["gauge"] or abs(q.numerator)>64 or q.denominator>64:
            raise ValueError("canonical bounded rational gauge required")
        result = native_checks(packet["max_arity"], q)
    else:
        result = kummer_checks()
    return {"input": deepcopy(packet), "result": result,
            "singular_attempt": singular_integration_obstruction(),
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


def receive_packet(packet):
    try:
        return {"accepted": True, "analysis": analysis(packet)}
    except (ValueError, TypeError, ArithmeticError, AssertionError) as error:
        return {"accepted": False, "error": str(error), "automatic_promotions": 0}


def certificate():
    """Bounded default companions; not an evaluated analytic regulator."""
    return {"membrane": analysis(fixture("membrane")),
            "relative": analysis(fixture("relative")),
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), sort_keys=True))
