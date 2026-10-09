"""Bounded exact word normalizer for the native curved Ore subalgebra.

Authority is the written proof in theory304-native.md. Coefficients here are
Laurent Q[u] shadows, not an oracle for equality/nonzero in actual E. Native
word order, parity, and curvature are retained. This module writes no evidence
and never promotes an atlas claim.
"""
from fractions import Fraction
from math import comb
import re

import sympy as sp

from apoly.theory300_native import alternating_receiver
from apoly.theory301_native import U


MAX_TERMS = 4096
TOKENS = frozenset(("C", "e", "s", "u", "uinv"))


def clean(value):
    result = {}
    for key, coefficient in value.items():
        coefficient = sp.expand(coefficient)
        if coefficient != 0:
            result[key] = coefficient
    if len(result) > MAX_TERMS:
        raise ValueError("normal-form term budget exceeded; no nonexistence claim")
    return result


def add(*values):
    result = {}
    for value in values:
        for key, coefficient in value.items():
            result[key] = result.get(key, 0) + coefficient
    return clean(result)


def scale(value, coefficient):
    return clean({key: coefficient * entry for key, entry in value.items()})


def generator(token):
    if token == "C" or token == "e":
        return {((token,), 0): sp.Integer(1)}
    if token == "s":
        return {((), 1): sp.Integer(1)}
    if token == "u":
        return {((), 0): U}
    if token == "uinv":
        return {((), 0): 1 / U}
    raise ValueError("unknown native word token")


ONE = {((), 0): sp.Integer(1)}


def _derivative(base, precision):
    """Leibniz derivation on skew words; coefficients stay on the LEFT."""
    result = {}
    for word, coefficient in base.items():
        for index, token in enumerate(word):
            prefix, suffix = word[:index], word[index + 1:]
            scalar, replacement = ((-1 / U, ("e", "e")) if token == "C"
                                   else (-U, ("C", "e")))
            output = prefix + replacement + suffix
            if output.count("e") >= precision:
                continue
            scalar = scalar.xreplace({U: (-1) ** prefix.count("e") * U})
            result[output] = result.get(output, 0) + coefficient * scalar
    return clean(result)


def multiply(left, right, precision):
    """Ore product of normal forms w*s^j, modulo (e)^precision.

    Internal algebra primitive. Literal/untrusted packets enter via construct,
    not these dictionaries. The binomial derivation formula performs all
    s-word crossings, including the curvature term in s*C.
    """
    result = {}
    for (word_a, power_a), coefficient_a in left.items():
        for (word_b, power_b), coefficient_b in right.items():
            derivatives = {word_b: coefficient_b}
            for order in range(power_a + 1):
                for word_d, coefficient_d in derivatives.items():
                    word = word_a + word_d
                    if word.count("e") >= precision:
                        continue
                    coefficient_d = coefficient_d.xreplace(
                        {U: (-1) ** word_a.count("e") * U})
                    key = (word, power_a - order + power_b)
                    result[key] = result.get(key, 0) + (
                        coefficient_a * coefficient_d * comb(power_a, order))
                if order < power_a:
                    derivatives = _derivative(derivatives, precision)
                    if not derivatives:
                        break
            if len(result) > MAX_TERMS:
                raise ValueError("normal-form term budget exceeded; no nonexistence claim")
    return clean(result)


def commutator(left, right, precision):
    return add(multiply(left, right, precision),
               scale(multiply(right, left, precision), -1))


def inverse_one_plus(value, precision):
    if any(word.count("e") == 0 for word, _ in value):
        raise ValueError("geometric inverse needs positive e-adic order")
    result, power = ONE, ONE
    for _ in range(1, precision):
        power = multiply(power, scale(value, -1), precision)
        result = add(result, power)
    return result


def _rational(value):
    if type(value) is int:
        result = Fraction(value)
    elif type(value) is str and re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?", value):
        result = Fraction(value)
    else:
        raise ValueError("coefficients need exact integers or rational strings")
    if max(abs(result.numerator), result.denominator) > 10**6:
        raise ValueError("coefficient budget exceeded")
    return sp.Rational(result.numerator, result.denominator)


def _rows(value):
    return [{"coefficient": str(coefficient), "word": list(word), "s_power": power}
            for (word, power), coefficient in sorted(value.items())]


def construct(packet):
    """Normalize a finite exact linear combination of native words.

    Required keys: precision in1..7 and terms, at most32 coefficient/word
    records, at most12 tokens per word and96 tokens total. No fraction-field
    inverse, commutative cast, coefficient-section or ontology request exists.
    """
    if type(packet) is not dict or set(packet) != {"precision", "terms"}:
        raise ValueError("packet needs exactly precision and terms")
    precision, terms = packet["precision"], packet["terms"]
    if type(precision) is not int or not 1 <= precision <= 7:
        raise ValueError("precision must be an exact integer in1..7")
    if type(terms) is not list or len(terms) > 32:
        raise ValueError("at most32 finite word terms are allowed")
    result, token_count = {}, 0
    for term in terms:
        if type(term) is not dict or set(term) != {"coefficient", "word"}:
            raise ValueError("a term needs exactly coefficient and word")
        coefficient, word = _rational(term["coefficient"]), term["word"]
        if (type(word) is not list or len(word) > 12
                or any(type(token) is not str or token not in TOKENS for token in word)):
            raise ValueError("a word needs at most12 declared native tokens")
        token_count += len(word)
        if token_count > 96:
            raise ValueError("total word-token budget exceeded")
        value = ONE
        for token in word:
            value = multiply(value, generator(token), precision)
        result = add(result, scale(value, coefficient))
    return {"schema": "Theory304NativeCurvedWords-v1", "automatic_promotions": 0,
            "precision": precision, "normal_terms": _rows(result),
            "native_scope": "V/(e)^p embeds in A/I^p; V=F<theta,s,B>",
            "coefficient_scope": "Laurent Q[u] shadow maps to actual E",
            "authority": "written native Ore presentation and strict filtration proof",
            "full_native_PBW": False, "commutative_K_section": False,
            "actual_E_nonzero_oracle": False}


def gauge_checks():
    """Changed theta lift, separable inner gauge, and surviving curvature."""
    precision = 3
    u, ui, s, c, e = (generator(token) for token in ("u", "uinv", "s", "C", "e"))
    h_tail = add(e, multiply(c, e, precision))
    h, hi = add(ONE, h_tail), inverse_one_plus(h_tail, precision)
    u_prime = multiply(multiply(h, u, precision), hi, precision)
    assert add(multiply(u_prime, u_prime, precision), scale(multiply(u, u, precision), -1)) == {}
    # g=(1+u' u^-1)/2 intertwines u and u', without choosing a gauge in advance.
    g = scale(add(ONE, multiply(u_prime, ui, precision)), sp.Rational(1, 2))
    gi = inverse_one_plus(add(g, scale(ONE, -1)), precision)
    assert multiply(multiply(gi, u_prime, precision), g, precision) == u
    sp_ = multiply(multiply(h, s, precision), hi, precision)
    cp_ = multiply(multiply(h, c, precision), hi, precision)
    assert commutator(u_prime, sp_, precision) == {}
    assert commutator(u_prime, cp_, precision) == {}
    curvature = commutator(sp_, cp_, precision)
    expected = scale(multiply(ui, multiply(e, e, precision), precision), -1)
    assert curvature == expected and curvature
    # Merely replacing theta by theta+e fails its quadratic relation at order2.
    false_u = add(u, scale(e, -2))
    quadratic_defect = add(multiply(false_u, false_u, precision),
                           scale(multiply(u, u, precision), -1))
    assert quadratic_defect == scale(multiply(e, e, precision), 4)
    return {"changed_E_lift": True, "inner_gauge_identity": True,
            "curvature_after_changed_lift": _rows(curvature),
            "theta_plus_e_quadratic_defect_for_u": _rows(quadratic_defect),
            "all_native_A_sections_excluded": False}


def matrix_checks():
    """The independent inherited native receiver reconstructs normal words."""
    receiver = alternating_receiver((2, -3, 5))
    u, s, b, e = (receiver[key] for key in ("U", "S", "B", "e"))
    matrices = {"u": u, "uinv": u.inv(), "s": s,
                "C": b + u.inv() * e, "e": e}
    words = (("s", "C"), ("s", "e"), ("s", "C", "e"),
             ("s", "s", "C"), ("e", "u", "C", "s"),
             ("s", "e", "C", "e"))
    for word in words:
        literal, normal = sp.eye(u.rows), ONE
        for token in word:
            literal = literal * matrices[token]
            normal = multiply(normal, generator(token), 4)
        reconstructed = sp.zeros(u.rows)
        for (base, power), coefficient in normal.items():
            # A left E coefficient acts through its actual alternating diagonal.
            term = sp.diag(*(coefficient.subs(U, u[j, j]) for j in range(u.rows)))
            for token in base:
                term = term * matrices[token]
            reconstructed += term * s ** power
        assert all(sp.cancel(entry) == 0 for entry in literal - reconstructed)
    return {"receiver_size": u.rows, "shifts": [2, -3, 5],
            "exact_normal_word_reconstructions": len(words)}


def checks():
    hostile = construct({"precision": 3, "terms": [
        {"coefficient": 1, "word": ["s", "C"]},
        {"coefficient": -1, "word": ["C", "s"]}]})
    assert hostile["normal_terms"] == [{"coefficient": "-1/u", "word": ["e", "e"], "s_power": 0}]
    return {"schema": "Theory304NativeChecks-v1", "automatic_promotions": 0,
            "curved_ore_relations": ["sC=Cs-u^-1 e²", "se=es-uCe", "eu=-ue", "Cu=uC"],
            "matrix_companion": matrix_checks(), "changed_theta_gauge": gauge_checks(),
            "native_presentation": "faithful on V=F<theta,s,B>, not all A",
            "strict_filtration": "V intersect I^n = (e)^n for all n",
            "section_obstruction": "no F-algebra section E[s,b] -> V/(e)^3",
            "full_native_PBW": False, "full_I_conormal_spanning": False}


if __name__ == "__main__":
    import json
    print(json.dumps(checks(), indent=2))
