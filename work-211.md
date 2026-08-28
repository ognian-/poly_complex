# Work 211 — COPY conormal geometry and modular factor separators

Status: complete.

Date: 2026-08-28.

Seventh work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 211 strengthens the factor lane in two deliberately incomplete ways.

First, it decorates Newton support by coefficient reductions.  Reduction
modulo (3) separates both collisions retained in Work 198; adding modulo
(5) gives a cheap further refinement.  Bounded search then finds new exact
collisions at coefficients (7) and (31), preventing either refinement
from being frozen as a complete factor observable.

Second, it upgrades the COPY defect from a factored error to a normal
direction.  The ideal

\[
I=(\delta),\qquad \delta=x_R-x_L,
\tag{211.1}
\]

is a coordinate prime, (I/I^2) is free of rank one, and the two projection
errors have exact conormal coefficients (z) and (-y).

## 2. Coefficient-residue Newton data

The new fingerprint records ordinary support together with the nonzero
coefficient-labelled support after the ring maps

\[
\mathbb Z[x,y,z]\longrightarrow\mathbb F_p[x,y,z].
\tag{211.2}
\]

For (p=3), it distinguishes

\[
x(y+z)\quad\text{from}\quad x(y+3z),
\tag{211.3}
\]

because the second (z)-coefficient vanishes after reduction.  It also
distinguishes

\[
(x+y)(x+2y)=x^2+3xy+2y^2
\quad\text{from}\quad
x^2+xy+y^2.
\tag{211.4}
\]

The observable comes from honest ring homomorphisms, so its addition and
multiplication checks pass rather than being a hand-crafted label.

## 3. Refinement moves collisions; it does not end them

Among odd positive coefficients through (12), the first polynomial with the
same coarse and mod-(3) fingerprint as (x(y+z)) is

\[
x(y+7z).
\tag{211.5}
\]

Adding reduction modulo (5) separates this pair.  Searching through (40)
then finds

\[
x(y+31z),
\tag{211.6}
\]

which agrees modulo both (3) and (5) while retaining a different linear
factor.  Thus

\[
\boxed{
\text{a richer observable can be strictly useful without becoming complete}.}
\tag{211.7}
\]

Both new collisions remain executable falsifiers.

## 4. COPY as a coordinate prime

The quotient is

\[
\mathbb Z[x_L,x_R,y,z]/(x_R-x_L)
\cong\mathbb Z[x,y,z],
\tag{211.8}
\]

an integral domain.  Hence (I) is prime; its generator is a non-zero
divisor, and

\[
I/I^2\cong\mathbb Z[x,y,z]\,[\delta]
\tag{211.9}
\]

is free of rank one.

For (p_f=x_Ly+x_Rz), the exact errors are

\[
E_L=p_f-x_L(y+z)=\delta z,
\qquad
E_R=p_f-x_R(y+z)=-\delta y.
\tag{211.10}
\]

Therefore their conormal classes are

\[
[E_L]=z[\delta],
\qquad
[E_R]=-y[\delta].
\tag{211.11}
\]

Both second normal derivatives vanish.  Work 206's subdivision map fixes
(\delta), so it fixes ([\delta]\) and both normal coefficients as well.

## 5. What the conormal response sees

Over \(\mathbb F_3\), the joint response is

\[
(z,-y)\in\mathbb F_3^2.
\tag{211.12}
\]

The 27 diagonal assignments give all nine response vectors, each with fiber
size three.  The response recovers (y,z), but the three possible shared
values (x) remain indistinguishable.  The left response alone vanishes on
nine assignments, as does the right; both vanish on three.

Across all 81 fresh assignments, each naive projection still fails 36 times,
and every error equals \(\delta\) times its normal coefficient.  This makes
the conormal exact for these two errors, not a complete boundary-state or
factorization invariant.

## 6. Consequence

The factor lane now has two distinct refinement mechanisms:

```text
coefficient reductions  -> better global polynomial separation;
COPY conormal response  -> exact local sensitivity to occurrence merging.
```

Neither subsumes the other.  Their retained collisions are useful evidence
for a typed field architecture rather than a single universal observable.

The report identifier is

```text
Coh_poly/work211-copy-conormal-factor-separator/v1
```

with digest

```text
f23fbdb89b86450d028c8574af3b00153f0421989460bce7450f179369879720
```

Work 212 will use one exact semantic certificate to compare target-specific
extraction under two declared cost algebras and a bounded term baseline.
