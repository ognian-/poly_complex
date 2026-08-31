# Work 511 — clean-room reconstruction

Status: complete. Date: 2026-08-31.

## Independence boundary

One standard-library-only module reads exactly two runtime inputs:

- `evidence/relative-fold-relator-carrier-v1.json`;
- `evidence/relative-fold-relator-quotient-v1.json`.

It imports no campaign module.  Matrix algebra, rational rank, Smith
determinantal divisors, path reduction, right Fox derivatives, permutation
groups, and finite orbit enumeration are reconstructed locally.  This is a
clean derivation from the evidence object, not trust machinery around old
code.

## Reconstructed carrier

The source and quotient cell counts are

\[
(C_0,C_1,C_2,C_3)=(2,5,4,1),\qquad(1,4,4,1).
\]

Every face and shell whisker composes from its recorded base.  The source
shell expands as

\[
fxf^{-1}a^{-1}a f x^{-1}f^{-1},
\]

pushes before reduction to

\[
xa^{-1}ax^{-1},
\]

and both freely reduce to the empty word.

The ordinary ranks are

\[
(1,3,1)\quad\text{and}\quad(0,3,1),
\]

with common rational homology

\[
(H_3,H_2,H_1,H_0)=(0,0,1,1).
\]

The cycle-relation matrix on `a,t,x,z` has Smith invariants `(1,1,2)`, hence

\[
H_1(K;\mathbb Z)=\mathbb Z\oplus\mathbb Z/2,
\qquad
\pi_1K=\mathbb Z*\mathbb Z/2.
\]

The independently assembled \(q,i,h\) matrices satisfy all chain maps
through \(d_3\), retraction in every degree, and the special contraction in
degrees zero and one.

## Reconstructed twisted theory

The clean-room right-suffix Fox implementation tests six flat panels:

| panel | \((H_3,H_2,H_1,H_0)\) |
|---|---:|
| trivial scalar | `(0,0,1,1)` |
| free `z=2` | `(0,0,0,0)` |
| torsion sign | `(0,1,1,0)` |
| factor mixed | `(0,1,1,0)` |
| rank-two swap/free | `(0,1,1,0)` |
| ETP \(S_3\) | `(0,1,2,1)` |

Every source profile equals its quotient profile and both boundary squares
vanish.  For the noncommuting rank-two fold frame,

\[
d_3=(I,-F,I,0)^{\mathsf T};
\]

the `-I` and `-F^{-1}` alternatives both fail.

## Reconstructed adapters and moduli

The `t=(01), z=(012)` proof/root action generates transitive \(S_3\), has
no fixed state and one invariant-vector dimension.  Its \(H_2\) dimension
drops from four to one when the 3-cell is included.

Exhaustive additive counts for `Z/n`, `n=2,...,6`, are

\[
(4,3,8,5,12)=n\gcd(2,n).
\]

Independent permutation enumeration recovers:

| group | involutions | raw pairs | gauge orbits |
|---|---:|---:|---:|
| \(S_2\) | 2 | 4 | 4 |
| \(S_3\) | 4 | 24 | 7 |
| \(S_4\) | 10 | 240 | 23 |

The factor-unit and root-permutation face actions are both flat while
remaining different ontologies.  Symmetric root data forgets a root swap,
and ordinary signed \(d_3\) forgets a shell reordering that destroys literal
cancellation.

All decisive reconstruction clauses match, with zero mismatches.  The
theorem is therefore recoverable from the sealed carrier itself.

~~~text
report  Coh_poly/work511-relative-coherence-cleanroom/v1
digest  fb34b2254522494928b5a1c5a1c6eeabf28d4c04cdea8f6b5be52242b9601d9b
~~~

> **Freeze evidence, not ontology.**
