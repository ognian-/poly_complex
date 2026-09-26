"""Exact finite companions to the native Theory281 scalar-field proof.

The CLI emits JSON only. Publication uses apply_patch, not an overwrite writer.
No native category, arbitrary 2-adic number, or infinite series is evaluated.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "72ab2b6acf701e90971006dad333dd08e0cc8ddf"
DEPENDENCIES = (
    "theory273-solid.md", "theory274-solid.md", "theory278-solid.md",
    "theory279-solid.md", "theory279-solid-review.md",
    "theory280-solid.md", "theory280-solid-review.md",
    "theory280-solid-validation.md", "theory280-main-integration.md",
    "theory281-solid.md", "apoly/theory281_solid.py",
    "test_theory281_solid.py",
)
t = sp.Symbol("t")


def positive(value):
    if type(value) is not int:
        raise TypeError("A literal integer is required")
    if value < 1:
        raise ValueError("A positive integer is required")
    return value


def nonnegative(value):
    if type(value) is not int:
        raise TypeError("A literal integer is required")
    if value < 0:
        raise ValueError("A nonnegative integer is required")
    return value


def v2(value):
    value = Fraction(value)
    if value == 0:
        return None
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % 2 == 0:
        numerator //= 2
        result += 1
    while denominator % 2 == 0:
        denominator //= 2
        result -= 1
    return result


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def integral_associate(coefficients):
    """Exact rational-input prefix of the all-index Z2 recurrence."""
    f = tuple(Fraction(value) for value in coefficients)
    if not f or not f[0]:
        raise ValueError("A nonzero constant coefficient is required")
    if any(value and v2(value) < 0 for value in f):
        raise ValueError("Every input coefficient must be 2-adically integral")
    exponent = v2(f[0])
    modulus = 2**exponent
    q = [Fraction(modulus, 1) / f[0]]
    c = [modulus]
    for n in range(1, len(f)):
        partial = sum((f[i] * q[n-i] for i in range(1, n+1)), Fraction(0))
        residue = 0 if modulus == 1 else \
            (partial.numerator * pow(partial.denominator, -1, modulus)) % modulus
        c.append(residue)
        q.append((residue-partial) / f[0])
    return tuple(c), tuple(q)


def convolution(left, right, length):
    positive(length)
    return tuple(sum((left[j] * right[n-j] for j in range(n+1)
                      if j < len(left) and n-j < len(right)), Fraction(0))
                 for n in range(length))


def multiplication_matrix(coefficients, length):
    positive(length)
    if not coefficients:
        raise ValueError("Nonempty coefficients required")
    return sp.Matrix(length, length, lambda i, j:
        coefficients[i-j] if 0 <= i-j < len(coefficients) else 0)


def associate_packet(exponent, length, seed):
    nonnegative(exponent); positive(length); positive(seed)
    f = (Fraction(2**exponent * (2*seed+1), 2*seed+3),) + tuple(
        Fraction((-1)**j * (seed+j*j+1), 2*j+1) for j in range(1, length))
    c, q = integral_associate(f)
    return {
        "v2_constant": exponent, "length": length, "seed": seed,
        "input": [str(value) for value in f],
        "integer_associate": list(c), "unit_prefix": [str(value) for value in q],
        "coefficient_identity": convolution(f, q, length) == c,
        "unit_constant": v2(q[0]) == 0,
        "integral_unit_coefficients": all(value == 0 or v2(value) >= 0 for value in q),
        "digit_bounds": c[0] == 2**exponent and
            all(0 <= value < 2**exponent for value in c[1:]),
        "prefix_compatible": all(integral_associate(f[:j]) == (c[:j], q[:j])
                                 for j in range(1, length+1)),
    }


def quotient_packet(exponent, length):
    nonnegative(exponent); positive(length)
    modulus = 2**exponent
    c = (modulus,) + tuple((j*j+3*j+1) % modulus for j in range(1, length))
    matrix = multiplication_matrix(c, length)
    determinant = 2**(exponent*length)
    adjugate = matrix.adjugate()
    smith = smith_normal_form(matrix, domain=sp.ZZ)
    factors = [abs(int(smith[j, j])) for j in range(length)]
    return {
        "v2_constant": exponent, "length": length, "coefficients": list(c),
        "determinant": int(matrix.det()), "expected_determinant": determinant,
        "injective": matrix.det() != 0,
        "adjugate_annihilator": matrix*adjugate == determinant*sp.eye(length),
        "smith_factors": factors,
        "only_2_primary": all(value and value & (value-1) == 0 for value in factors),
        "v0_zero_cokernel": exponent != 0 or factors == [1]*length,
    }


def completion_packet(exponent):
    positive(exponent)
    length = exponent+1
    shift = sp.Matrix(length, length, lambda i, j: int(j == i+1))
    scaled = 2*shift
    inverse = sum((scaled**j for j in range(exponent)), sp.zeros(length))
    identity = sp.eye(length)
    residual = ((identity-scaled)*inverse-identity).applyfunc(lambda x: x % 2**exponent)
    hostile_inverse = sum((shift**j for j in range(exponent)), sp.zeros(length))
    hostile = ((identity-shift)*hostile_inverse-identity).applyfunc(lambda x: x % 2**exponent)
    quotient = multiplication_matrix((2, -1), length)
    evaluation = sp.Matrix(1, length, lambda i, j: 2**j)
    smith = smith_normal_form(quotient, domain=sp.ZZ)
    factors = [abs(int(smith[j, j])) for j in range(length)]
    return {
        "annihilator_exponent": exponent, "length": length,
        "nilpotent_tower_inverse": residual == sp.zeros(length),
        "missing_2_factor_rejected": hostile != sp.zeros(length),
        "t_equals_2_evaluation_descends": all(value % 2**length == 0
                                              for value in evaluation*quotient),
        "evaluation_surjective": evaluation[0] == 1,
        "t_equals_2_quotient_order": abs(int(quotient.det())) == 2**length,
        "t_equals_2_cyclic": factors == [1]*(length-1)+[2**length],
    }


def jet_packet(length):
    positive(length)
    jet = sp.Matrix(length, length, lambda i, j: int(j == i+1))
    coefficients = [1/(2-t)] + [(j+1)*(1+t) for j in range(1, length)]
    operator = sum((coefficients[j]*jet**j for j in range(length)), sp.zeros(length))
    nilpotent = operator/coefficients[0]-sp.eye(length)
    inverse = sum(((-nilpotent)**j for j in range(length)), sp.zeros(length))/coefficients[0]
    basis = []
    for i in range(length):
        for j in range(length):
            unit = sp.zeros(length)
            unit[i, j] = 1
            basis.append(sp.Matrix(length*length, 1, list(unit*jet-jet*unit)))
    commutator = sp.Matrix.hstack(*basis)
    hostile = sp.zeros(length)
    hostile[length-1, 0] = 1
    return {
        "length": length,
        "two_sided_native_scalar_companion_inverse":
            (operator*inverse-sp.eye(length)).applyfunc(sp.cancel) == sp.zeros(length)
            and (inverse*operator-sp.eye(length)).applyfunc(sp.cancel) == sp.zeros(length),
        "commutes_with_jet": operator*jet == jet*operator,
        "centralizer_dimension": length*length-int(commutator.rank()),
        "expected_centralizer_dimension": length,
        "zero_constant_is_nilpotent": jet**length == sp.zeros(length),
        "object_identity_nonzero_companion": sp.eye(length) != sp.zeros(length),
        "non_toeplitz_hostile_rejected": length == 1 or hostile*jet != jet*hostile,
    }


def growth_packet(length):
    positive(length)
    geometric = sum(sp.Rational(1, 2**n)*t**n for n in range(length))
    return {
        "length": length,
        "missing_old_inverse_identity": sp.expand((1-t/2)*geometric-1) ==
            -sp.Rational(1, 2**length)*t**length,
        "old_inverse_valuations": [-n for n in range(length)],
        "superlinear_separator_valuations": [-n*n for n in range(length)],
        "scope": "finite companions only; all-index bounds are proved in the text",
    }


def design():
    packet = {
        "schema": "Theory281-solid-design-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "independent_mathematical_families": 1,
        "origin": "manual native finite-cell cofiber and integral-digit associate proof",
        "source_mirror_reads": 0,
        "dependencies": {name: file_digest(ROOT/name) for name in DEPENDENCIES},
        "bounds": {"associate_exponents": [0, 4], "associate_lengths": [1, 10],
                   "associate_seeds": [1, 3], "quotient_exponents": [0, 4],
                   "quotient_lengths": [1, 8], "completion_exponents": [1, 8],
                   "jet_lengths": [1, 6], "growth_prefix_lengths": [1, 12]},
        "hostiles": ["omit multiplication by 2 in completion tower",
                     "zero constant in associate input", "nonintegral 2-adic input",
                     "claim inverse already lies in D", "replace all maps by scalar matrices",
                     "promote affine valuation necessity to sufficiency"],
        "untested_claims": ["native category itself", "infinite coefficient quantifiers",
                            "all native endomorphisms", "scalar centrality",
                            "arbitrary Q2((t)) action", "geometric perfectoid realization"],
    }
    packet["digest"] = canonical_digest(packet)
    return packet


def run_frozen(design_path):
    path = Path(design_path)
    if not path.is_absolute():
        raise ValueError("The audited runner requires an absolute design path")
    frozen = json.loads(path.read_text())
    if frozen.get("schema") != "Theory281-solid-design-v1" or frozen.get("baseline") != BASELINE:
        raise ValueError("Wrong design schema or baseline")
    clean = {key: value for key, value in frozen.items() if key != "digest"}
    if canonical_digest(clean) != frozen.get("digest"):
        raise ValueError("Design digest mismatch")
    for name, expected in frozen["dependencies"].items():
        if file_digest(ROOT/name) != expected:
            raise RuntimeError(f"Frozen dependency changed: {name}")
    associates = [associate_packet(v, length, seed) for v in range(5)
                  for length in range(1, 11) for seed in range(1, 4)]
    quotients = [quotient_packet(v, length) for v in range(5) for length in range(1, 9)]
    completions = [completion_packet(n) for n in range(1, 9)]
    jets = [jet_packet(length) for length in range(1, 7)]
    growth = [growth_packet(length) for length in range(1, 13)]
    checks = {
        "integral_associate": all(row[key] for row in associates for key in
            ("coefficient_identity", "unit_constant", "integral_unit_coefficients",
             "digit_bounds", "prefix_compatible")),
        "finite_2_primary_cofibers": all(row["determinant"] == row["expected_determinant"]
            and all(row[key] for key in ("injective", "adjugate_annihilator",
                                        "only_2_primary", "v0_zero_cokernel")) for row in quotients),
        "completion_transition_and_native_quotient_companions": all(row[key]
            for row in completions for key in ("nilpotent_tower_inverse",
                "missing_2_factor_rejected", "t_equals_2_evaluation_descends",
                "evaluation_surjective", "t_equals_2_quotient_order", "t_equals_2_cyclic")),
        "jet_units_and_scalar_centralizers": all(
            row["centralizer_dimension"] == row["expected_centralizer_dimension"]
            and all(row[key] for key in ("two_sided_native_scalar_companion_inverse",
                "commutes_with_jet", "zero_constant_is_nilpotent",
                "object_identity_nonzero_companion", "non_toeplitz_hostile_rejected")) for row in jets),
        "formal_growth_companions": all(row["missing_old_inverse_identity"] for row in growth),
    }
    packet = {
        "schema": "Theory281-solid-finite-receipt-v1", "baseline": BASELINE,
        "design_sha256": file_digest(path), "automatic_promotions": 0,
        "authority": "exact finite companions; native theorem is the written proof",
        "independent_mathematical_families": 1,
        "runtime": {"python": platform.python_version(), "sympy": sp.__version__,
                    "executable": sys.executable, "bytecode_disabled": sys.dont_write_bytecode},
        "integral_associates": associates, "finite_quotients": quotients,
        "completion_companions": completions, "jet_maps": jets, "growth_companions": growth,
        "fixture_count": sum(map(len, (associates, quotients, completions, jets, growth))),
        "checks": checks, "failures": [name for name, result in checks.items() if not result],
    }
    packet["digest"] = canonical_digest(packet)
    return packet


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--design", action="store_true")
    mode.add_argument("--run-frozen", type=Path)
    options = parser.parse_args()
    result = design() if options.design else run_frozen(options.run_frozen)
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(bool(result.get("failures")))
