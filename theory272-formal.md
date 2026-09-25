# Theory272 — selective formal quadratic-response kernel

Five general-variable lemmas in `env-lean/EnvLean/Theory272Core.lean` compile
under the pinned Lean 4.33.0/Mathlib environment via:

```sh
./lean-env.sh lake env lean EnvLean/Theory272Core.lean
```

For the arbitrary quadratic `Q(x)=a*x^2+b*x+c` over any commutative ring,
the kernel proves the symmetric first difference and central second difference:

    Q(x+h)-Q(x-h) = 4*a*x*h+2*b*h
    Q(x+h)-2*Q(x)+Q(x-h) = 2*a*h^2.

It also proves both formulas for the shifted-square form
`a*((x+c)^2+d)`, and that a nonzero central difference prevents all three
values from being equal. The nonzero premise is explicit: in a general ring
it cannot be inferred from the notation or from nonzero parameters alone.

All five printed axiom reports contain only `propext` and `Quot.sound`;
there is no `sorry`. Compiler output and source/environment byte pins are in
`theory272-formal.json`. The named file was compiled directly; no claim of a
new full-repository Lean build is made.

This is a reusable algebraic kernel for Theory272's three-sheet transfer
calculation. The separate standard-library checker in
`apoly/theory272_geometry.py` specializes the step to `2*p*i` with
`i^2=-1` and coefficient to `g/2`, independently recovering first response
`4*p*i*g*(x+c)` and central response `-4*p^2*g`. Its eleven unit tests passed;
the execution receipt is `theory272-geometry-validation.json`.

The same finite checker verifies the two endpoint denominator-cleared
substitutions, the quotient-vertex discrepancy `1/4`, Riemann–Hurwitz
arithmetic `g=9` under supplied connected-cover/branch inputs, and 32 formal
signed surface labels. Neither labels nor coefficient sums imply Chow
independence, cycle cancellation, or divisor multiplicity.

The formal kernel does **not** construct complex logarithm sheets, Gamma
values, actual contours, residue maps, or Abel boundary limits. Nor does it
formalize endpoint geometry, Chow theory, source normalization, surface
multiplicity, or complete divisor exhaustion. Those remain the separate
reviewed mathematical arguments. `automatic_promotions = 0`.
