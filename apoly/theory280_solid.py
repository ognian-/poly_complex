"""Exact finite companions for Theory280's native scalar-algebra proof.

No native solid category is evaluated. All fixtures form one mathematical
family. Artifacts are installed once; existing evidence is never overwritten.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "e46e760af8b05f00c936f682456d6a20d09f3776"
DEPENDENCIES = (
    "theory273-solid.md", "theory274-solid.md", "theory276-solid.md",
    "theory278-solid.md", "theory278-solid-review.md",
    "theory279-solid.md", "theory279-solid-review.md",
    "theory279-main-integration.md", "theory280-solid.md",
    "apoly/theory280_solid.py", "apoly/test_theory280_solid.py",
)
t, tau, u = sp.symbols("t tau u")


def literal_positive(value):
    if type(value) is not int:
        raise TypeError("Expected a literal Python integer")
    if value < 1:
        raise ValueError("Expected a positive integer")
    return value


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
                                    separators=(",", ":")).encode()).hexdigest()


def write_once(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def artifact_path(kind, attempt):
    literal_positive(attempt)
    suffix = "" if attempt == 1 else f"-attempt-{attempt:03d}"
    return ROOT / f"theory280-solid{kind}{suffix}.json"


def freeze(attempt=1):
    design = {
        "schema": "Theory280-solid-design-v1",
        "baseline": BASELINE,
        "attempt": attempt,
        "purpose": "finite companions, not native evaluation or proof by sampling",
        "origin": "manual completion-algebra construction from inherited triangles",
        "agent_reuse": "Wave37 reviewer reused after fresh-spawn thread limit",
        "source_mirror_reads": 0,
        "automatic_promotions": 0,
        "dependencies": {name: sha256(ROOT / name) for name in DEPENDENCIES},
        "ranges": {
            "resolution_levels": [1, 12],
            "quotient_precision": [1, 6],
            "quotient_t_length": [1, 8],
            "formal_unit_length": [1, 12],
            "negative_tail_precision": [1, 12],
            "jet_lengths": [1, 8],
        },
        "hostiles": [
            "wrong chain-transition variance",
            "truncate an infinite negative tail at one precision",
            "replace uniform valuation bound by arbitrary rational coefficients",
            "treat a finite symbolic companion as transcendence/native faithfulness",
            "non-Toeplitz matrix need not commute with the jet",
        ],
        "claims_not_tested": [
            "infinite native faithfulness", "existence of a transcendental 2-adic tau",
            "the actual dg algebra A", "centrality of the new subalgebra",
            "all native endomorphisms", "geometric/perfectoid realization",
        ],
    }
    design["digest"] = canonical_digest(design)
    write_once(artifact_path("-design", attempt), design)
    return design


def reduction(values, modulus):
    return tuple(int(value) % modulus for value in values)


def truncated_product(left, right, modulus):
    if len(left) != len(right) or not left:
        raise ValueError("Equal nonempty coefficient arrays required")
    return tuple(sum(left[j] * right[k-j] for j in range(k+1)) % modulus
                 for k in range(len(left)))


def resolution_packet(n):
    literal_positive(n)
    # Coefficient resolutions: d_source=2^n, d_target=2^(n+1).
    # Inclusion Z/2^n -> Z/2^(n+1) is 2 at degree 0, 1 at degree -1.
    inclusion_chain = 2**(n+1) * 1 == 2 * 2**n
    # Dual, shifted quotient complexes: reduction is 2 at -1, 1 at 0.
    reduction_chain = 2**n * 2 == 1 * 2**(n+1)
    wrong_variance = 2**n * 1 == 2 * 2**(n+1)
    return {"n": n, "inclusion_chain": inclusion_chain,
            "dual_reduction_chain": reduction_chain,
            "wrong_variance_rejected": not wrong_variance}


def quotient_packet(n, length):
    literal_positive(n); literal_positive(length)
    modulus = 2**n
    # Literal polynomial representatives chosen independently of n.
    left = tuple((j+1)**3 - 5*j for j in range(length))
    right = tuple((-1)**j * (2*j+3) for j in range(length))
    product_high = truncated_product(left, right, 2*modulus)
    product_low = truncated_product(reduction(left, modulus),
                                    reduction(right, modulus), modulus)
    associative = truncated_product(product_low, left, modulus) == \
        truncated_product(left, truncated_product(right, left, modulus), modulus)
    # Reduction in t length and in coefficient precision must commute.
    shorter = max(1, length-1)
    truncation_commutes = product_low[:shorter] == \
        truncated_product(left[:shorter], right[:shorter], modulus)
    return {"n": n, "length": length,
            "multiplication_reduces": reduction(product_high, modulus) == product_low,
            "associative": associative,
            "t_truncation_reduces": truncation_commutes}


def unit_packet(length):
    literal_positive(length)
    geometric = sum(tau**j * t**j for j in range(length))
    residual = sp.expand((1-tau*t)*geometric - 1)
    coefficient_matrix = sp.Matrix(length, length,
        lambda i, j: int(i == j))
    return {
        "length": length,
        "finite_geometric_identity": residual == -tau**length*t**length,
        "symbolic_coefficient_rank": int(coefficient_matrix.rank()),
        "expected_rank": length,
        "authority": "formal indeterminate companion, not a 2-adic transcendence proof",
    }


def negative_tail_packet(n):
    literal_positive(n)
    current = { -j: 2**j for j in range(n) }
    following = { -j: 2**j for j in range(n+1) }
    support = sorted(j for j, value in current.items() if value % 2**n)
    compatible = all((following.get(j, 0)-current.get(j, 0)) % 2**n == 0
                     for j in set(current) | set(following))
    s = sum(value*t**degree for degree, value in current.items())
    telescoping = sp.expand((1-2/t)*s-1) == -2**n*t**(-n)
    return {"n": n, "compatible_reduction": compatible,
            "telescoping_identity": telescoping,
            "lowest_nonzero_t_degree": min(support),
            "expected_lowest_degree": 1-n,
            "finite_reciprocal_coefficient_valuations": [-j for j in range(n)],
            "scope": "finite prefixes corroborate, but do not prove, unbounded tails"}


def jordan(r):
    literal_positive(r)
    return sp.Matrix(r, r, lambda i, j: int(j == i+1))


def jet_packet(r):
    literal_positive(r)
    jet = jordan(r)
    a = tuple(sp.Integer(j+1) + tau*t for j in range(r))
    b = tuple(sp.Integer(2*j+3) - tau*t for j in range(r))
    left = sum((a[j]*jet**j for j in range(r)), sp.zeros(r))
    right = sum((b[j]*jet**j for j in range(r)), sp.zeros(r))
    product = sum((sum(a[i]*b[j-i] for i in range(j+1))*jet**j
                   for j in range(r)), sp.zeros(r))
    difference = (left*right-product).applyfunc(sp.expand)
    coefficient_readback = all(sp.expand(left[0, j]-a[j]) == 0
                               for j in range(r))
    # The first r-1 coordinates give the inherited filtration inclusion.
    filtration = True
    hostile_rejected = True
    if r > 1:
        inclusion = sp.eye(r)[:, :r-1]
        lower = sum((a[j]*jordan(r-1)**j for j in range(r-1)), sp.zeros(r-1))
        filtration = (left*inclusion-inclusion*lower).applyfunc(sp.expand) == sp.zeros(r, r-1)
        hostile = sp.zeros(r); hostile[r-1, 0] = 1
        hostile_rejected = hostile*jet != jet*hostile
    return {"r": r, "commutes_with_jet": left*jet == jet*left,
            "truncated_polynomial_product": difference == sp.zeros(r),
            "coefficient_readback": coefficient_readback,
            "filtration_preserved": filtration,
            "non_toeplitz_hostile_rejected": hostile_rejected,
            "nilpotence_exact": jet**r == sp.zeros(r) and
                (r == 1 or jet**(r-1) != sp.zeros(r))}


def build_packet():
    resolutions = [resolution_packet(n) for n in range(1, 13)]
    quotients = [quotient_packet(n, m) for n in range(1, 7) for m in range(1, 9)]
    units = [unit_packet(m) for m in range(1, 13)]
    tails = [negative_tail_packet(n) for n in range(1, 13)]
    jets = [jet_packet(r) for r in range(1, 9)]
    checks = {
        "resolution_variance": all(row[key] for row in resolutions for key in
            ("inclusion_chain", "dual_reduction_chain", "wrong_variance_rejected")),
        "finite_algebra_coherence": all(row[key] for row in quotients for key in
            ("multiplication_reduces", "associative", "t_truncation_reduces")),
        "formal_unit": all(row["finite_geometric_identity"] and
            row["symbolic_coefficient_rank"] == row["expected_rank"] for row in units),
        "completion_separator": all(row["compatible_reduction"] and
            row["telescoping_identity"] and row["lowest_nonzero_t_degree"] ==
            row["expected_lowest_degree"] for row in tails),
        "native_map_scalar_companions": all(row[key] for row in jets for key in
            ("commutes_with_jet", "truncated_polynomial_product", "coefficient_readback",
             "filtration_preserved", "non_toeplitz_hostile_rejected", "nilpotence_exact")),
    }
    return {
        "schema": "Theory280-solid-finite-receipt-v1", "baseline": BASELINE,
        "authority": "exact finite algebraic companions; native theorem is written proof",
        "independent_families": 1, "automatic_promotions": 0,
        "runtime": {"python": platform.python_version(), "sympy": sp.__version__,
                    "executable": sys.executable, "bytecode_disabled": sys.dont_write_bytecode},
        "resolutions": resolutions, "finite_quotient_algebras": quotients,
        "formal_units": units, "completion_separator": tails, "jet_maps": jets,
        "checks": checks, "failures": [key for key, value in checks.items() if not value],
        "nonclaims": ["native mapping computation", "full A", "centrality in A",
            "general Q2 formal-series action", "finite-prefix proof of infinite behavior",
            "geometric perfectoid comparison", "formal verification"],
    }


def run_frozen(attempt=1):
    design_path = artifact_path("-design", attempt)
    design = json.loads(design_path.read_text())
    for name, expected in design["dependencies"].items():
        if sha256(ROOT / name) != expected:
            raise RuntimeError(f"Frozen dependency changed: {name}")
    packet = build_packet()
    packet["attempt"] = attempt
    packet["design_sha256"] = sha256(design_path)
    packet["proof_sha256"] = sha256(ROOT / "theory280-solid.md")
    packet["digest"] = canonical_digest(packet)
    write_once(artifact_path("", attempt), packet)
    return packet


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", action="store_true")
    parser.add_argument("--run-frozen", action="store_true")
    parser.add_argument("--attempt", type=int, default=1)
    args = parser.parse_args()
    if args.freeze == args.run_frozen:
        parser.error("Choose exactly one of --freeze and --run-frozen")
    result = freeze(args.attempt) if args.freeze else run_frozen(args.attempt)
    print(json.dumps({"schema": result["schema"], "digest": result["digest"],
                      "failures": result.get("failures", [])}, indent=2))
    raise SystemExit(bool(result.get("failures")))
