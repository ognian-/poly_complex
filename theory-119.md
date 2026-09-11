# Theory 119 -- Curved incidence and the spectral receiver boundary

Status: complete scoped mathematics; independent capstone pending.
Date: 2026-09-11. Works 3135--3190.

## Theorem 119.A -- finite-flat coordinate curved incidence

Let `S=Q[t,u,v]`, `W=t^2+u^2+v^2`, and let `K_x=(x,x)` be the rank-one
matrix factorization of `x^2`. The Koszul-signed tensor

\[
K=K_t\widehat\otimes K_u\widehat\otimes K_v
\]

has four even and four odd generators and differential `d_K^2=W id`. For
every nonempty `I subset {t,u,v}`, put

\[
S_I=S/(x^2:x\in I),\qquad K_I=K\otimes_S S_I.
\]

All seven restrictions satisfy `d_I^2=W_I id`; the twelve oriented face maps
preserve the restricted potential and their six square faces commute. With
the incidence differential `delta` and factor parity `epsilon`,

\[
D=d_K+(-1)^\epsilon\delta,
\qquad D^2=W\operatorname{id}.                         \tag{119.26}
\]

The cross terms cancel by the Koszul rule. The tensor-first and
incidence-first finite totalizations are identified by the same signed
permutation. Tensoring a perfect finite coefficient complex preserves the
comparison. The augmented coordinate incidence complex is finite absolutely
acyclic; literal contractibility is not claimed. Exact polynomial matrices,
all face squares, and an exhaustive 784-state truncated model witness the
statement.

## Theorem 119.B -- four independent boundary guards

Four failures are independent:

1. omitting Koszul signs leaves 24 mixed cross-curvature entries;
2. a closed map between potentials `W` and `V` satisfies `(V-W)f=0`, so the
   identity map fails when the difference is `v^2`;
3. nonflat coefficient compression loses `Tor_1`; and
4. arbitrary branch incidence need not be distributive.

For the fourth, in `A_N=Q[x,y]/(x,y)^N`, `N=2,3,4`, with
`I=(x), J=(y), K=(x+y)`, the incidence-complex dimensions, ranks, and homology
are respectively

\[
\begin{array}{c|c|c|c}
N&\dim C^\bullet&\operatorname{rank}d&\dim H^\bullet\\\hline
2&(3,6,3,1)&(3,2,1)&(0,1,0,0)\\
3&(6,9,3,1)&(6,2,1)&(0,1,0,0)\\
4&(9,12,3,1)&(9,2,1)&(0,1,0,0).
\end{array}
\]

That `H1` equals

\[
\frac{I\cap(J+K)}{(I\cap J)+(I\cap K)}.                \tag{119.27}
\]

Adjoining one representative repairs these three finite complexes, but no
canonical or general-arrangement complement has been constructed.

## Theorem 119.C -- Frobenius receiver theorem

There is no nonzero natural linear transformation
`V -> V tensor^p` on rational vector spaces: on `Q`, linearity and naturality
under scaling give `lambda c=lambda^p c`, and `p=lambda=2` forces `c=0`.
A basis-chosen diagonal has nontrivial `GL1` weight and a `GL2` shear defect,
so it descends only while the basis remains a port.

The stronger Nikolaus--Scholze no-go says the analogous natural algebraic
Tate transformation in `D(Z)` is homologically zero and cannot be lax
symmetric monoidal. The canonical Tate diagonal instead lives in spectra:

\[
X\longrightarrow (X^{\otimes p})^{tC_p},               \tag{119.28}
\]

where mixed words are induced and vanish under Tate. The characteristic-two
map `v |-> v^2` into `Sym^2(V)` is a useful semilinear finite shadow, but it is
not a Tate or cyclotomic structure. A coefficiented spectral lift remains
open with four named obligations: spectral enhancement, `C_p` action, cyclic
compatibility, and independent-port descent.

## Theorem 119.D -- reflection finds boundaries, not proofs

An answer-free search over the complete 1,928-rule parent grammar reaches its
typed fixed point through 88 dependency layers and scans the full parent
atlas. It emits 692 S0/S1/S2 contacts and freezes 48 before native results are
opened. Native adjudication resolves twenty: the old R20 becomes Theorem
119.A, the noncoordinate and Frobenius questions split, metric classification
is refuted, and EML copying is retyped as cartesian wiring rather than a
linear tensor diagonal. Twenty-eight shortlisted alternatives and every
unselected candidate survive with their authority and first separator.

## Theorem 119.E -- independent assurance separation

A standard-library clean-room implementation independently reconstructs the
Clifford signs, `D^2=W`, all three nondistributivity ranks, and the scaling
no-go. A warning-free Lean core proves the rank-one curvature, cross-term,
copy-projection, mismatch, and scaling identities. Seven hostile controls
agree on the first failures. This triangulates the finite algebraic spine; it
does not formalize spectral or arbitrary categorical claims.

## Verdict

Theory 119 is the first exact meeting of genuine curvature, multirank
incidence, coefficient words, relative attachment homology, and reflective
search. It is not a global curved-incidence theorem. Its durable advance is a
method: totalize only after typing potential and signs; when exactness fails,
store its homology at the failed relative rank; when naturality fails, change
receiver rather than disguising a chosen presentation.

> **Freeze evidence, not ontology.**
