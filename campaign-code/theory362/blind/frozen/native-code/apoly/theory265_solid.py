"""Exact supplemental witnesses for the Theory265 solid-completion proof.

No finite array is treated as a solid object or as evidence of an infinite
exchange. Denominator classifiers concern only the typed affine-exponent
family proved in theory265-solid.md. Output is a receipt, never a promotion.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from math import comb
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "1bbe7a5a9f235593af666d335a37d8cd8a33eabe"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex"
SOURCE_SHA256 = "ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c"


def natural(value, name, maximum):
    if type(value) is not int or not 0 <= value <= maximum:
        raise ValueError(f"{name}: exact integer in 0..{maximum} required")
    return value


def precision(n):
    if type(n) is not int or not 1 <= n <= 64:
        raise ValueError("precision: exact integer in 1..64 required")
    return n


def multiply(left, right, n):
    """Polynomial multiplication modulo t^n with exact integer coefficients."""
    precision(n)
    if not all(type(x) is int for x in (*left, *right)):
        raise ValueError("integer polynomial coefficients required")
    out = [0] * n
    for i, a in enumerate(left[:n]):
        for j, b in enumerate(right[:n-i]):
            out[i+j] += a*b
    return out


def inverse_coefficients(n, power=1):
    """Explicit coefficients of (1+t)^(-power), not a numerical inversion."""
    precision(n)
    natural(power, "power", 8)
    if power == 0:
        return [1] + [0] * (n-1)
    return [(-1)**j * comb(power+j-1, j) for j in range(n)]


@dataclass(frozen=True)
class DenominatorFamily:
    """The whole family a[i,j] = p^(-(c + r*i + s*j)); indices are >=0."""
    p: int = 2
    c: int = 0
    r: int = 0
    s: int = 0

    def __post_init__(self):
        if type(self.p) is not int or self.p not in (2, 3, 5, 7):
            raise ValueError("p: supported exact prime required")
        for name in ("c", "r", "s"):
            natural(getattr(self, name), name, 8)

    def coefficient(self, i, j):
        natural(i, "row index", 1024)
        natural(j, "t index", 1024)
        return Fraction(1, self.p ** (self.c + self.r*i + self.s*j))

    def classification(self):
        # These iff conditions are proved for this explicit symbolic family.
        return {"X_one_global_bound": self.r == self.s == 0,
                "Y_bound_per_t_coefficient": self.r == 0,
                "Z_unrestricted": True}

    def global_falsifier(self, exponent):
        """Refute a proposed global p^exponent bound, or return None."""
        natural(exponent, "bound exponent", 64)
        if self.c > exponent:
            return (0, 0)
        if self.r:
            return (exponent+1, 0)
        if self.s:
            return (0, exponent+1)
        return None

    def column_falsifier(self, j, exponent):
        """Refute a proposed bound uniform across i at the given t degree."""
        natural(j, "t index", 64)
        natural(exponent, "bound exponent", 64)
        if self.c+self.s*j > exponent:
            return (0, j)
        if self.r:
            return (exponent+1, j)
        return None

    def rejects(self, exponent, coordinate):
        return (self.p**exponent * self.coefficient(*coordinate)).denominator != 1


def receipt_entry(encoded, row, col, n, shift):
    out = [Fraction(0)] * n
    for coefficient in encoded["coefficients"]:
        if coefficient["shift"] != shift or coefficient["t"] >= n:
            continue
        for r, c, value in coefficient["nonzero_entries"]:
            if (r, c) == (row, col):
                out[coefficient["t"]] += Fraction(value)
    return out


def inherited_witness_check(n=4):
    """Necessary input check, not an unchanged predecessor test-suite replay."""
    if n != 4:
        raise ValueError("the pinned predecessor receipt has precision four")
    predecessor = json.loads((ROOT / "theory264-transport.json").read_text())["fixture"]
    composition = predecessor["composed_operator_coherence"]
    geo = inverse_coefficients(n)
    probes = [
        ("alpha_u", composition["binary_filler"], 1, 2, 2,
         multiply([2, 8, 8], geo, n)),
        ("alpha_v", composition["binary_filler"], 2, 3, 2, [1, 1, 0, 0]),
        ("beta_u", composition["associator_filler"], 0, 2, 3, [6, 12, 0, 0]),
        ("d_alpha_u", composition["binary_nonmultiplicativity"], 2, 2, 2,
         [1, 3, 2, 0]),
        ("d_beta_u", composition["associator_defect"], 1, 2, 3, [6, 24, 24, 0]),
        ("KRI_v", predecessor["witnesses"]["inclusion_triangle_filler"],
         14, 3, 1, geo),
        ("PRK_f", predecessor["witnesses"]["projection_triangle_filler"],
         4, 9, 1, geo),
    ]
    out = {}
    for name, matrix, row, col, shift, expected in probes:
        actual = receipt_entry(matrix, row, col, n, shift)
        if actual != expected:
            raise ValueError(f"inherited witness coefficient mismatch: {name}")
        out[name] = {"coefficients": expected, "shift": shift, "match": True}
    return out


def integral_fixture_check():
    """Reauthenticate the exact input as needed for the NEW integral receiver."""
    from theory264_transport import exact_input, fixture
    raw = exact_input(fixture(1))
    for value in raw.values():
        for matrix in value.c.values():
            if any(entry.denominator != 1 for row in matrix.data for entry in row):
                raise ValueError("the claimed integral fixture has a rational denominator")
    return {"full_polynomial_guards": True, "all_input_coefficients_integral": True,
            "jet_not_used_for_integrality": True}


def build():
    if sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("source digest changed; explicit source audit required")
    inverse_checks = []
    for n in range(1, 9):
        a_inv = inverse_coefficients(n)
        if multiply([1, 1], a_inv, n) != [1]+[0]*(n-1):
            raise ValueError("finite quotient inverse failure")
        if n > 1 and a_inv[:-1] != inverse_coefficients(n-1):
            raise ValueError("quotient transition compatibility failure")
        inverse_checks.append({"precision": n, "inverse": a_inv, "verified": True})
    families = {"bounded_positive_control": DenominatorFamily(c=3),
                "Y_not_X": DenominatorFamily(s=1),
                "Z_not_Y": DenominatorFamily(r=1),
                "mixed_hostile": DenominatorFamily(r=1, s=1)}
    family_receipts = {}
    for name, family in families.items():
        falsifiers = []
        for exponent in (0, 1, 4, 16, 64):
            point = family.global_falsifier(exponent)
            if point is not None and not family.rejects(exponent, point):
                raise ValueError("invalid global denominator falsifier")
            falsifiers.append({"claimed_bound": exponent, "coordinate": point})
        family_receipts[name] = {"parameters": family.__dict__,
                                 "classification": family.classification(),
                                 "global_falsifiers": falsifiers}
    paths = ("theory265-solid.md", "apoly/theory265_solid.py",
             "apoly/test_theory265_solid.py", "theory264-transport.md",
             "theory264-transport.json", "theory264-transport-v2.json",
             "apoly/theory264_transport.py", "apoly/theory263_transport.py",
             "apoly/theory262_completed_roos.py")
    return {
        "schema": "Theory265-solid-completion-comparison-v1",
        "baseline_commit": BASELINE,
        "pins": {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
        "source": {"path": str(SOURCE), "sha256": SOURCE_SHA256,
                   "read_only": True, "whole_file_read": True},
        "comparison": {
            "B": "Z[t,(1+t)^-1]",
            "E_k": "solid lim_n iota(k[t]/t^n), n>=1",
            "Gamma": "external RHom_solid(B,-), with B action",
            "global_sections": "Gamma(product_solid E_k^r_i) = product_i k[[t]]^r_i",
            "k": ["Z", "Z[1/p]", "Q"],
            "integral_object_equivalence": "P tensor E_Z = product_solid E_Z; P=product_solid B",
            "stationary_completed_global_sections_realization": True,
            "specified_higher_coherence_retained": True,
            "uniform_t_adic_filtration_equipped_explicitly": True,
            "discrete_completion_solid_object_identified": False},
        "sharp_hostile": {
            "L": "iota(B[1/p])",
            "X": "L tensor P tensor E_Z; one denominator across i,j",
            "Y": "P tensor E_p; denominator may depend on j but is uniform across i",
            "Z": "product_solid E_p; no uniform denominator constraint",
            "both_comparison_maps_non_equivalences": True,
            "witness_X_to_Y": "x_i(t)=sum_j p^(-j)t^j, independent of i",
            "witness_Y_to_Z": "y_i(t)=p^(-i)",
            "finite_prefix_cannot_prove_uniform_denominator": True},
        "integral_input": integral_fixture_check(),
        "quotient_checks": inverse_checks,
        "inherited_nonzero_coherence_witnesses": inherited_witness_check(),
        "typed_denominator_families": family_receipts,
        "authority": "receiver-local proofs importing pinned solid foundations; finite supplemental checks",
        "native_solid_category_evaluator": False,
        "classifiers_apply_to_arbitrary_arrays": False,
        "scalar_extension_preserves_countable_products": False,
        "lean_verified": False,
        "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
