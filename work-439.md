# Work 439 — Pairing descends; the categorical gap becomes sharper

Status: complete. Date: 2026-08-30.

The six completed top-form cycles form a split rank-six summand of the
bar-length product.  Materializing only depths zero through two gives 1,782
distinct `(u power, bar word)` coordinates.  Factorial HKR followed by the
Jacobian quotient defines an augmentation

```text
q: V_1782 -> H_E6.
```

It has rank six.  The six completed cycle columns give a section at every
prefix depth `0,1,2`, and all 1,770 positive-depth coordinates lie in
`ker(q)`.  Pulling the Grothendieck residue form back along `q` therefore
gives

```text
rank       6,
radical    ker(q),
radical dimension 1776.
```

The cycle Gram matrix is the same exact nondegenerate residue matrix at all
three depths.  This is all-order, not a truncation guess: for a top form,
`I_n` has bar length `2+2n`, while factorial HKR vanishes above length two.
The finite factorial gauge is identity on all six modes.  Through Work 414,
the completed summand therefore also inherits the special-fibre
higher-residue identification and the established non-scalar adapter to the
E6 intersection form.

Normalization is genuinely structural.  Standard `1/2!` HKR sends the
antisymmetrized top section to itself.  Unscaled HKR sends it to twice itself
and would multiply the pairing by four; all six nonzero Gram entries change.

The categorical boundary is now more exact.  The four raw connection-trace
modes from Work 436 are

```text
y, y^2, xy, xy^2.
```

Their restricted residue form has rank two and radical

```text
<y^2, xy^2>.
```

The missing modes `x` and `1` are precisely the residue duals of those two
radical modes.  The unary socle trace is itself isotropic, with pairing rank
zero, whereas the full matrix-factorized diagonal port has pairing rank six.
Thus raw trace reach cannot be promoted into a categorical pairing.  What is
still required is a dg Hochschild/negative-cyclic Morita map together with a
compatible categorical trace normalization.

```text
report  Coh_poly/work439-e6-completed-pairing-descent/v1
digest  7d173491f6c57b681a5262c1e9333fb002084027417e3d8dc92e40ec6a878832
```

> **Freeze evidence, not ontology.**
