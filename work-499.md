# Work 499 — clean-room mathematical reconstruction

Status: complete. Date: 2026-08-31.

## Scope

This is a fresh derivation, not a trust replay.  One standard-library script
reads only the frozen carrier JSON.  It imports no campaign module and reads
no prior Work report.  From that common input it reconstructs the decisive
claims of Works 491–498.

## Ordinary carrier

The clean derivation obtains:

\[
(|K_0|,|K_1|,|K_2|)=(7,9,3),
\]

two graph components, graph cycle rank four, and the recorded nested
quotient

\[
7\longrightarrow3\longrightarrow2.
\]

The five fold edges are absent from every face word.  Directly constructed
integral boundary matrices have ranks

\[
(\operatorname{rank}d_1,\operatorname{rank}d_2)=(5,2),
\qquad d_1d_2=0.
\]

Rational Betti dimensions are `(H2,H1,H0)=(1,2,2)`.  GCDs of integral
minors independently give

\[
H_1\cong\mathbb Z^2\oplus\mathbb Z/2,
\qquad H_2\cong\mathbb Z.
\]

Reading the based words rather than merely their exponent columns gives

\[
\langle k,x,y,t\mid k,[x,y],t^2\rangle
\cong\mathbb Z^2*\mathbb Z/2.
\]

The commutator word again has length four and zero ordinary boundary.

## Independent representation census

Fresh enumeration of all triples satisfying

\[
AB=BA,\qquad S^2=1
\]

and their simultaneous-conjugacy orbits gives:

| group | raw normal forms | gauge classes |
|---|---:|---:|
| \(S_2\) | 8 | 8 |
| \(S_3\) | 72 | 19 |
| \(S_4\) | 1200 | 107 |

All orbit-size distributions partition their raw panels.  Independently
enumerated cyclic characters for \(n=2,3,4,5,6\) number

\[
(8,9,32,25,72)=\bigl(n^2\gcd(2,n)\bigr)_{n=2}^6.
\]

These computations recover both the nonabelian representation quotient and
the abelian coefficient-visibility law from scratch.

## Independent twisted and fold calculations

A new scalar right-Fox implementation constructs \(d_1,d_2\) from the
archived words.  Four flat characters give exact core homology:

| character | `(H2,H1,H0)` |
|---|---:|
| trivial | `(1,2,1)` |
| free `x=2,y=3` | `(0,0,0)` |
| sign `t=-1` | `(2,2,0)` |
| factor `x=2,y=3,t=-1` | `(1,1,0)` |

For the factor character, five independently selected nonzero rational
forest transports give full homology `(1,1,1)`: precisely the unchanged
core plus the detached release fiber.  A separate noncommuting permutation
calculation constructs vertex frames recursively and sends all five forest
transports to identity.  Reversing the choice/history factor order changes
the path, so the nested ordering remains visible before gauge reduction.

Finally, the proof permutations reconstruct a flat, nonabelian image of
order eight.  Thus the \(D_8\) ETP witness and the claim that `t` may interact
noncommutatively with the free commuting pair do not depend on any adapter
implementation.

## Review verdict

Every decisive finite value agrees:

- ordinary topology and integral torsion;
- the presentation and its word/boundary distinction;
- nested forest gauge and ordered paths;
- finite nonabelian representation moduli;
- cyclic coefficient visibility;
- scalar twisted homology and detached release;
- the flat nonabelian ETP image.

This is sufficient independent support for publication.  It does not add a
continuum theorem, a nonunit theorem, or unsupplied higher coherence.

~~~text
report  Coh_poly/work499-holonomy-intersection-cleanroom/v1
digest  ccb631727bc2cf48be6b2acaf677e8f947938b606d1fecb32dae289a03f95bef
~~~

> **Freeze evidence, not ontology.**
