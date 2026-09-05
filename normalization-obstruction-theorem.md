# Finite-fibre normalization obstruction theorem

Status: proved over cyclic coefficient rings; categorical consequence scoped.
Date: 2026-09-05.

Let a uniform fibre of cardinality $c$ be pushed to one point with coefficient
$w$.  Unit pushforward asks for

\[
cw=1.
\tag{1}
\]

Over a ring this is an affine lifting problem for multiplication
$\mu_c:R\to R$.  A solution exists exactly when the class of $1$ vanishes in
$\operatorname{coker}\mu_c$; if it exists, its solution space is a torsor for
$\ker\mu_c$.  Over $\mathbb Z/n$, this says

\[
cw=a\text{ is soluble}\iff \gcd(c,n)\mid a,
\tag{2}
\]

and a nonempty fibre has $gcd(c,n)$ elements.  In particular, $cw=1$ is
soluble exactly when $c$ is a unit.

This separates two phenomena that look similar after taking cardinality.
If $p\mid c$, reduction modulo $p$ creates a homogeneous kernel/Tor direction
for $mu_c$, but it does not solve $cw=1$: the affine obstruction is still
nonzero.  Derived homology remembers the failure; it does not manufacture a
normalizer.

## Relation between the two fillers

Theory 75's $1/c$ coefficient-fibre filler and Theory 76's $q^{-e}$
trajectory filler remain instances of one finite-fibre ambidexterity law,
provided their weights live in a measure coefficient ring in which the
relevant positive cardinalities are invertible (for example $mathbb Q$ or
$\mathbb R$).  The $m$-way exponent $c^{-(m-1)}$ is forced by $m-1$
successive unit pushforwards.

They are not generally elements of the arithmetic value ring carried by the
underlying computation.  Confusing those two coefficient roles is precisely
what the modulo-$p$ hostile witness rejects.

> **Freeze evidence, not ontology.**
