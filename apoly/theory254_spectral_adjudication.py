#!/usr/bin/env python3
"""Exact finite-atomic spectral controls for Theory254.

This checks rational arithmetic, not analytic continuation or a native
comparison between a group action and a subfactor tube algebra.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import json
import math


ROOT = Path(__file__).resolve().parents[1]


def atoms_from_packet(packet: dict) -> list[tuple[Fraction, Fraction]]:
    atoms = [
        (Fraction(atom["eigenvalue"]), Fraction(atom["weight"]))
        for atom in packet["atoms"]
    ]
    assert atoms and all(value >= 0 and weight > 0 for value, weight in atoms)
    return atoms


def positive_moment(atoms: list[tuple[Fraction, Fraction]], n: int) -> Fraction:
    assert n >= 0
    return sum((weight * value**n for value, weight in atoms if value > 0), Fraction())


def gamma_mellin_residue(atoms: list[tuple[Fraction, Fraction]], n: int) -> Fraction:
    """Residue at s=-n, using Res Gamma(s)=(-1)^n/n!."""
    return Fraction((-1) ** n, math.factorial(n)) * positive_moment(atoms, n)


def positive_zeta(atoms: list[tuple[Fraction, Fraction]], n: int) -> Fraction:
    assert n >= 0
    return sum((weight / value**n for value, weight in atoms if value > 0), Fraction())


def report(packet: dict) -> dict:
    atoms = atoms_from_packet(packet)
    positive = [(value, weight) for value, weight in atoms if value > 0]
    assert positive
    gap = min(value for value, _ in positive)
    zero_mass = sum((weight for value, weight in atoms if value == 0), Fraction())
    return {
        "id": packet["id"],
        "zero_mass": str(zero_mass),
        "positive_mass": str(positive_moment(atoms, 0)),
        "positive_gap": str(gap),
        "positive_cdf_below_gap": "0",
        "moments_0_to_3": [str(positive_moment(atoms, n)) for n in range(4)],
        "gamma_mellin_residues_0_to_3": [
            str(gamma_mellin_residue(atoms, n)) for n in range(4)
        ],
        "positive_zeta_at_1": str(positive_zeta(atoms, 1)),
    }


def main() -> None:
    source = json.loads((ROOT / "theory218-spectral.json").read_text())
    a, b = [atoms_from_packet(packet) for packet in source["packets"]]
    assert sum((w for _, w in a), Fraction()) == 1
    assert sum((w for _, w in b), Fraction()) == 1
    assert positive_moment(a, 0) == positive_moment(b, 0) == Fraction(5, 6)
    assert positive_moment(a, 1) == Fraction(7, 3)
    assert positive_moment(b, 1) == Fraction(5, 3)
    assert gamma_mellin_residue(a, 1) == -Fraction(7, 3)
    assert gamma_mellin_residue(b, 1) == -Fraction(5, 3)
    assert positive_zeta(a, 1) == Fraction(11, 24)
    assert positive_zeta(b, 1) == Fraction(5, 12)

    addressed_253 = [(Fraction(0), Fraction(5)), (Fraction(2), Fraction(1, 2)),
                     (Fraction(2), Fraction(3, 2)), (Fraction(3), Fraction(1))]
    assert [gamma_mellin_residue(addressed_253, n) for n in range(3)] == [
        Fraction(3), Fraction(-7), Fraction(17, 2)
    ]
    assert min(value for value, _ in addressed_253 if value > 0) == 2
    assert positive_moment(addressed_253, 0) == 3
    occurrence_count_at_two = sum(value == 2 for value, _ in addressed_253)
    gamma_pole_order_at_zero = 1 if gamma_mellin_residue(addressed_253, 0) else 0
    assert occurrence_count_at_two == 2 and gamma_pole_order_at_zero == 1

    # Hostile: an unprojected zero atom gives a nonzero constant heat term.
    # Its raw Mellin integral cannot converge at both t=0 and t=infinity.
    assert sum((w for value, w in addressed_253 if value == 0), Fraction()) == 5
    # Hostile: equal zero/positive masses do not imply trace-intertwining;
    # the first positive moments already distinguish A and B.
    assert positive_moment(a, 1) != positive_moment(b, 1)

    print(json.dumps({
        "source": "theory218-spectral.json",
        "authority": "exact rational finite control",
        "packets": [report(packet) for packet in source["packets"]],
        "theory253_addressed_residues_0_to_2": [
            str(gamma_mellin_residue(addressed_253, n)) for n in range(3)
        ],
        "hostiles_passed": ["zero-mode-leak", "equal-mass-isospectral-shortcut",
                            "spectral-multiplicity-is-pole-order"],
        "automatic_promotions": 0,
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
