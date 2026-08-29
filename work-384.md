# Work 384 — Filtered Koszul Contractions

Status: complete. Date: 2026-08-29.

Four literal strong deformation retracts are now present:

```text
(Omega, df wedge)  <---->  Jac(f) dx dy
          h
```

They cover three diagonal Brieskorn–Pham germs and the genuinely
non-diagonal `D4` germ `x^3+x y^2`.  On 576 sampled polynomial forms they
satisfy

```text
delta^2 = 0,
delta h + h delta = id - i p,
p i = id,
h^2 = p h = h i = 0.
```

The formulas themselves act on arbitrary sparse monomials; the samples audit
those formulas and are not substituted for an infinite matrix theorem.  The
`D4` projection uses a tracked Gröbner reduction.  In particular, the extra
basis relation `y^3=0` is lifted back to the original derivatives, so the
homotopy is not inferred from the four-dimensional quotient.

Two legitimate diagonal contractions—reducing by `f_x` first or by `f_y`
first—have the same Jacobian projection but unequal homotopies on 25 overlap
monomials.  Every difference is the Koszul boundary of an explicit scalar.
Thus gauge dependence is real at representative level and already controlled
by a homotopy witness; it is neither erased nor promoted to semantic failure.

For the primary `E6` family, weights `(4,3)` put the leading polynomial in
degree 12 and `x^2 y^2` in degree 14.  The perturbation is also visibly in the
leading Jacobian ideal.  This freezes the formal-local, semiquasihomogeneous
interpretation before HPL.  The nonisolated control `x^2 y` correctly rejects
a finite contraction because every `y^n` survives.

```text
report  Coh_poly/work384-filtered-koszul-contractions/v1
digest  86424390dae1489102b6f289bb9c2a26d5a0b68f35850a00fcf9343e56171e4f
source  45d6b45fe56785298de2f7e9bf0f9f193ae802145a3b2c8b8aae216c632ff3ff
```

> **Freeze evidence, not ontology.**
