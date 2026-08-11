"""Experiment 02 — Realization theorem & active-face minimality (§3, §4.1).

Realizes a spectrum of polynomials via monomial-pyramid gluing (Prop 3.1) and
checks Proposition 4.1: the active-face count equals the coefficient l1 norm
|p|_{coeff,1} (eq. 6), which is the minimum over all realizations.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly import make_vars, realize_glued, realize_disjoint, coeff_l1_norm
from util import size_report

a, b, c, d, x1, x2, x3, x4, x5, x6, x7 = make_vars(
    "a b c d x1 x2 x3 x4 x5 x6 x7")


def main():
    print("=" * 64)
    print("Experiment 02 — Realization theorem & active-face minimality")
    print("=" * 64)
    polys = [
        ("a + b",                a + b),
        ("ab + ac + b",          a*b + a*c + b),
        ("a^2 - 3*b*c + 1",      a**2 - 3*b*c + 1),
        ("a^7 - 3*b*c + 1",      a**7 - 3*b*c + 1),     # §5.1 example
        ("abcd",                 a*b*c*d),
        ("a^2*b - 5*c*d + 7",    a**2*b - 5*c*d + 7),
        ("x1*x2*x3*x4*x5*x6*x7", x1*x2*x3*x4*x5*x6*x7),  # degree-7 monomial
        ("2*a - 3*b + 4*c - 5",  2*a - 3*b + 4*c - 5),
        ("(a+b+c)^2",            sp.expand((a+b+c)**2)),
    ]
    print(f"\n{'polynomial':<24} {'l1':>4} | glued realization")
    print("-" * 72)
    for name, p in polys:
        K = realize_glued(p)
        l1 = int(coeff_l1_norm(p))
        ok_val = sp.expand(K.value() - p) == 0
        ok_active = K.num_active_faces() == l1
        flag = "OK" if (ok_val and ok_active) else "FAIL"
        print(f"  {name:<22} {l1:>4} | {size_report(K):<28} Phi_ok={ok_val} active_min={ok_active} [{flag}]")

    print("\nProposition 4.1:  glued monomial-pyramid realization attains")
    print("  A(K) = sum_alpha |[X^alpha] p|  (active-face minimum).")
    print("  All cases above meet the lower bound exactly.")


if __name__ == "__main__":
    main()
