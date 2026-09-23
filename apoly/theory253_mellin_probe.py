"""Exact finite atomic-spectrum data for a manually originated Mellin probe.

This computes rational moments/residue coefficients only.  The Mellin
integral and Gamma residue identity are supplied by an external analytic
argument, not verified by this finite Python module.
"""
from __future__ import annotations

from fractions import Fraction
from math import factorial


def finite_atomic_packet(atoms: list[tuple[str, int, Fraction]],
                         *, subtract_zero_mode: bool, through: int = 3) -> dict:
    if through < 0 or len({name for name, _, _ in atoms}) != len(atoms):
        raise ValueError("finite order and distinct occurrence addresses required")
    if any(lam < 0 or weight < 0 for _, lam, weight in atoms):
        raise ValueError("nonnegative spectrum and trace weights required")
    zero = sum((weight for _, lam, weight in atoms if lam == 0), Fraction(0))
    if zero and not subtract_zero_mode:
        raise ValueError("zero atom must be projected before positive Mellin transform")
    positive = [(name, lam, weight) for name, lam, weight in atoms if lam > 0]
    grouped = {}
    for name, lam, weight in positive:
        grouped.setdefault(lam, {"weight": Fraction(0), "addresses": []})
        grouped[lam]["weight"] += weight
        grouped[lam]["addresses"].append(name)
    moments = [sum((weight * lam**n for _, lam, weight in positive), Fraction(0))
               for n in range(through + 1)]
    residues = [(-1)**n * moment / factorial(n)
                for n, moment in enumerate(moments)]
    return {
        "positive_atoms": [(name, lam, str(weight)) for name, lam, weight in positive],
        "zero_mass": str(zero),
        "folded_positive_atoms": {str(lam): {"weight": str(row["weight"]),
                                              "addresses": row["addresses"]}
                                  for lam, row in sorted(grouped.items())},
        "moments": [str(value) for value in moments],
        "gamma_pole_residues": [str(value) for value in residues],
        # A zero positive measure has identically zero Mellin transform;
        # Gamma's formal poles are cancelled by zero coefficients.
        "gamma_pole_orders": [1 if moment else 0 for moment in moments],
        "authority": "exact finite coefficients; contour shift requires separate analytic guards",
        "automatic_promotions": 0,
    }
