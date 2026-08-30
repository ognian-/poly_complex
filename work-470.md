# Work 470 — finite history refinement consistency

Status: complete. Date: 2026-08-30.

## Outcome

A finite refinement is naturally an assignment

\[
\rho:E_{\rm coarse}\longrightarrow
\mathbb N\langle E_{\rm fine}\rangle
\]

sending each coarse edge to a finite polynomial of fine histories.  By the
free universal property, it extends uniquely to a semiring homomorphism on
all coarse history polynomials.

Exact refinement is the single equation

\[
\boxed{Z_{\rm fine}=\rho_*(Z_{\rm coarse}).}
\]

This includes deterministic subdivision and branching refinement.

## Subdivision and observer naturality

In the two-route fixture, replace

~~~text
sa -> sx xa,
bt -> bu ut.
~~~

Then

\[
sa\,at+sb\,bt
\longmapsto
sx\,xa\,at+sb\,bu\,ut,
\]

which is exactly the fine path polynomial.  Assigning multiplicative-unit
weights to `xa` and `ut` induces the original coarse weights.  The Boolean,
tropical, probability, and complex evaluation squares all commute exactly.

More generally, if fine weights are `w_f`, define

\[
w_c(e)=\operatorname{Eval}_{w_f}(\rho(e)).
\]

Then the universal property gives

\[
\operatorname{Eval}_{w_f}(\rho_*Z)
=
\operatorname{Eval}_{w_c}(Z).
\]

Thus observer consistency is derived rather than separately postulated four
times.

## Strict finite cylindrical composition

Two subdivision levels compose strictly.  The route

~~~text
e -> a b,
a -> x y,
b -> z
~~~

gives `e -> x y z`, equal to the direct refinement.  Hence finite refinement
levels form an honest compositional system before any limiting object is
introduced.

## Branching and multiplicity

The refinement

\[
e\longmapsto f+g
\]

has observer-dependent effective coarse weights:

~~~text
Boolean       true,
tropical      2,
probability   1,
complex       0.
~~~

If both fine histories are later renamed to the same coarse edge, the result
is `2e`, not `e`.  Multiplicity survives refinement and projection unless an
idempotent observer deliberately forgets it.

## State-splitting boundary

The `RS/SR` vertex-to-edge presentation change is not a based path refinement
of this kind.  Its trace words differ literally and agree only after cyclic
rotation.  It is therefore a cyclic closed-history adapter, not an ordinary
cylindrical equality.  This boundary prevents state splitting, edge
subdivision, and path projection from being silently identified.

Finite cylindrical consistency is proved.  No infinite projective limit,
measure, or continuum discretization theorem is claimed.

~~~text
report  Coh_poly/work470-history-refinement-consistency/v1
digest  4645555049bcadbf637417fc2332af89416f63879d2a963cff14de5e5b57778b
~~~

> **Freeze evidence, not ontology.**
