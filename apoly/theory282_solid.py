"""Finite companions to the actual native dual and centralizer argument.

No native category, infinite series, or transcendental 2-adic input is run.
The CLI prints JSON; publication is append-only and performed by apply_patch.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "da1eb8ff9b0bdb38f0e3dd9560a8582b238d0802"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex"
DEPENDENCIES = (
    "theory273-solid.md", "theory278-solid.md", "theory279-solid.md",
    "theory279-solid-review.md", "theory280-solid.md",
    "theory281-solid.md", "theory281-solid-review.md",
    "theory282-solid.md", "apoly/theory282_solid.py", "test_theory282_solid.py",
)
t, x, y = sp.symbols("t x y")


def positive(value):
    if type(value) is not int:
        raise TypeError("literal integer required")
    if value < 1:
        raise ValueError("positive integer required")
    return value


def nonnegative(value):
    if type(value) is not int:
        raise TypeError("literal integer required")
    if value < 0:
        raise ValueError("nonnegative integer required")
    return value


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
        separators=(",", ":")).encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def relation_matrix(parameter, length):
    """Columns are parameter*e_j-e_(j-1), with e_(-1)=0."""
    positive(length)
    return sp.Matrix(length, length, lambda i, j:
        parameter if i == j else (-1 if i == j-1 else 0))


def relation_packet(t_length, two_length):
    a = relation_matrix(t, t_length)
    b = relation_matrix(2, two_length)
    ta = sp.kronecker_product(sp.eye(two_length), a)
    tb = sp.kronecker_product(b, sp.eye(t_length))
    down = sp.Matrix.vstack(-tb, ta)
    up = sp.Matrix.hstack(ta, tb)
    size = t_length * two_length
    return {
        "t_length": t_length, "two_length": two_length,
        "t_determinant": str(a.det()), "two_determinant": int(b.det()),
        "free_relation_injectivity_companion": a.det() == t**t_length
            and b.det() == 2**two_length,
        "tensor_resolution_d_squared": up * down == sp.zeros(size),
        "wrong_tensor_sign_detected": up * sp.Matrix.vstack(tb, ta) != sp.zeros(size),
    }


def reduction_packet(length, exponent):
    positive(length); positive(exponent)
    modulus = 2**exponent
    # f -> t^(-m-1)f uses reversed negative-power coordinates.
    polynomial = tuple((j*j+3*j+1) % modulus for j in range(length+1))
    negative = tuple(reversed(polynomial))
    times_t = negative[1:] + (0,)
    next_negative = times_t[:length]
    recovered = tuple(reversed(next_negative))
    expected = polynomial[:length]
    # e_0 at the deepest pole detects the forbidden identity transition.
    deepest = (0,)*length + (1,)
    correct_deepest = deepest[1:] + (0,)
    identity_drop = deepest[:length]
    return {
        "length": length, "modulus": modulus,
        "input_polynomial": list(polynomial),
        "actual_reduction": list(recovered),
        "t_kernel_variance": recovered == expected,
        "wrong_identity_transition_detected": correct_deepest[:length] != identity_drop,
    }


def transcendental_packet(bound):
    """Multiplication x-y into the NEXT polynomial degree, never a quotient."""
    nonnegative(bound)
    inputs = [x**i*y**j for i in range(bound+1) for j in range(bound+1)]
    outputs = [(i, j) for i in range(bound+2) for j in range(bound+2)]
    matrix = sp.Matrix(len(outputs), len(inputs), lambda row, col:
        sp.Poly((x-y)*inputs[col], x, y).coeff_monomial(
            x**outputs[row][0]*y**outputs[row][1]))
    rank = matrix.rank()
    truncated = matrix.extract([index for index, (i, j) in enumerate(outputs)
        if i <= bound and j <= bound], list(range(len(inputs))))
    return {
        "bound": bound, "domain_dimension": len(inputs), "rank": rank,
        "injective_with_degree_growth": rank == len(inputs),
        "truncated_quotient_rank": truncated.rank(),
        "finite_truncation_hostile_detected": truncated.rank() < len(inputs),
    }


def quadratic_packet():
    ideal = sp.groebner((x*x-x+4, y*y-y+4), x, y, domain=sp.QQ)
    reduce = lambda value: sp.expand(ideal.reduce(sp.expand(value))[1])
    projection = reduce((x+y-1)*(1-2*y)/15)
    difference = x-y
    diagonal = sp.rem(projection.subs(y, x), x*x-x+4, x)
    conjugate = sp.rem(projection.subs(y, 1-x), x*x-x+4, x)
    return {
        "projection": str(projection),
        "projection_nonzero": projection != 0,
        "difference_nonzero": reduce(difference) != 0,
        "idempotent": reduce(projection**2-projection) == 0,
        "commutator_annihilates_projection": reduce(difference*projection) == 0,
        "diagonal_projection": diagonal == 1,
        "conjugate_projection": conjugate == 0,
        "algebraic_hostile_to_injectivity": projection != 0
            and reduce(difference*projection) == 0,
        "denominator_inverse": reduce((2*y-1)*(1-2*y)/15) == 1,
    }


def growth_packet(slope, intercept):
    nonnegative(slope); nonnegative(intercept)
    index = slope + intercept + 2
    return {
        "slope": slope, "intercept": intercept, "index": index,
        "quadratic_valuation": -index*index,
        "affine_bound": -slope*index-intercept,
        "violates_given_affine_bound": -index*index < -slope*index-intercept,
    }


def shift_packet():
    # In A[-1] -> B[0] -> cone, A contributes to H^0(cone).
    return {
        "relative_dual_cohomological_degree": 1,
        "endomorphism_extension_degree": 0,
        "wrong_shift_would_change_degree": -1 != 1,
        "ordinary_localization_of_V_sections": "L != 0",
        "invisible_W_sections": "0",
        "quotient_before_mapping_localization_guard": True,
        "authority": "degree bookkeeping and type declarations, not native execution",
    }


def design():
    body = {
        "schema": "Theory282-solid-design-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "independent_mathematical_families": 1,
        "origin": "manual native synthetic-dual and cellular-counit proof",
        "bounds": {"relation_lengths": [1, 4], "kernel_lengths": [1, 8],
            "kernel_exponents": [1, 5], "tensor_degree_bounds": [0, 5],
            "growth_slopes": [0, 8], "growth_intercepts": [0, 8]},
        "dependencies": {name: file_digest(ROOT/name) for name in DEPENDENCIES},
        "source": {"path": str(SOURCE), "sha256": file_digest(SOURCE),
            "use": "fully faithful duality on bounded projective complexes; read only after blind freeze"},
        "hostiles": ["identity instead of t on cotensor kernel transition",
            "wrong total-complex tensor sign", "truncate polynomial output degree",
            "algebraic scalar passed as transcendental", "reverse relative-dual shift",
            "replace W by scalar localization of V", "assert full composition from bimodule extension"],
        "untested_claims": ["native category", "all-index derived duality",
            "existence of transcendental 2-adic scalar", "native nonscalar lift",
            "complete algebra multiplication", "geometric perfectoid realization"],
    }
    body["digest"] = digest(body)
    return body


def run_frozen(path):
    frozen = json.loads(path.read_text())
    asserted = frozen.pop("digest")
    if digest(frozen) != asserted:
        raise ValueError("frozen design digest mismatch")
    frozen["digest"] = asserted
    if frozen != design():
        raise ValueError("dependencies or frozen settings changed")
    relations = [relation_packet(i, j) for i in range(1, 5) for j in range(1, 5)]
    reductions = [reduction_packet(i, j) for i in range(1, 9) for j in range(1, 6)]
    transcendental = [transcendental_packet(i) for i in range(6)]
    growth = [growth_packet(i, j) for i in range(9) for j in range(9)]
    quadratic = quadratic_packet()
    checks = {
        "relations": all(row[key] for row in relations for key in
            ("free_relation_injectivity_companion", "tensor_resolution_d_squared", "wrong_tensor_sign_detected")),
        "reductions": all(row[key] for row in reductions for key in
            ("t_kernel_variance", "wrong_identity_transition_detected")),
        "transcendental_companions": all(row[key] for row in transcendental for key in
            ("injective_with_degree_growth", "finite_truncation_hostile_detected")),
        "quadratic_and_algebraic_hostile": all(value for key, value in quadratic.items() if key != "projection"),
        "growth": all(row["violates_given_affine_bound"] for row in growth),
    }
    result = {
        "schema": "Theory282-solid-receipt-v1", "design_digest": asserted,
        "baseline": BASELINE, "automatic_promotions": 0,
        "authority": "computational finite companions only",
        "independent_mathematical_families": 1,
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
        "counts": {"relations": len(relations), "reductions": len(reductions),
            "tensor_degree_companions": len(transcendental), "growth": len(growth),
            "quadratic_idempotent": 1},
        "checks": checks, "passed": all(checks.values()),
        "relations": relations, "reductions": reductions,
        "tensor_companions": transcendental, "quadratic": quadratic,
        "growth": growth, "shift_and_receiver_guards": shift_packet(),
    }
    result["digest"] = digest(result)
    return result


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--design", action="store_true")
    group.add_argument("--run-frozen", type=Path)
    args = parser.parse_args()
    print(json.dumps(design() if args.design else run_frozen(args.run_frozen),
        indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
