# Work 931 — finite solid realization does not remove derived limits

Status: complete. Date: 2026-09-03.

The realization and limit probe are in
[apoly/comparison_inverse_solid.py](apoly/comparison_inverse_solid.py),
with evidence in
[evidence/comparison-inverse-solid-v1.json](evidence/comparison-inverse-solid-v1.json).

## An honest solid coefficient case

Scholze's solid-module theorem states that `Solid` is closed under limits,
colimits, and extensions and has compact projective generators given by
products of copies of `Z`; in particular, `Z` is solid.  Consequently every
finite free group `Z^n` and every integer boundary map used by the finite
ComparisonNerve is an actual solid object and morphism.

For fibres of sizes one through five, the integral augmented Cech chains and
the extra-degeneracy contraction were reconstructed through degree four.
All identities hold over `Z`.  This gives the finite integral codiscrete
ComparisonNerve an honest realization in chain complexes of solid abelian
groups—not merely a numerical analogy.

It is deliberately not identified with the solid measure object
`Z[S]^solid` of an infinite profinite witness space.

## A derived-limit obstruction invisible at every finite horizon

Let

\[
A_n=\bigoplus_{k\ge n}\mathbf F_2 e_k,
\]

with bonding inclusions.  Its ordinary inverse limit is zero.  In the
standard product description of `lim^1`, take `b_n=e_n`.  If

\[
b_n=a_n+a_{n+1},
\]

then `a_0` must contain `e_0,...,e_N` for every `N`, contradicting finite
support.  Hence `[b]` is a nonzero derived-limit class.

Every finite truncation nevertheless has the solution

\[
a_n=e_n+e_{n+1}+\cdots+e_N.
\]

Thirty-three horizons verify the equations while the required support grows
without bound.  This is the first explicit campaign witness that complete
finite ComparisonNerve data can leave an infinite residual.

Thus a stable/profinite realization needs a separate derived-limit receipt;
finite acyclicity cannot authorize totalization/inverse-limit commutation.

> **Freeze evidence, not ontology.**
