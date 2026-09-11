# Curved factorization on the seven-face incidence cube

Status: native finite theorem and explicit boundary controls.
Date: 2026-09-11.

## 1. Rank-one factors and the sign that matters

Let `S=Q[t,u,v]`. For `x` in `{t,u,v}`, define

\[
K_x:\quad S\mathop{\rightleftarrows}^{x}_{x}S.
\]

Both composites are multiplication by `x^2`, so

\[
d_x^2=x^2\operatorname{id}.                              \tag{119.1}
\]

More generally `(x,x^{a-1})` has curvature `x^a`. These are the Rank-one
factors used below.

For two curved complexes, use the Koszul sign

\[
d(e\otimes f)=d_Ee\otimes f+(-1)^{|e|}e\otimes d_Ff.     \tag{119.2}
\]

The two mixed composites cancel, giving

\[
d^2=(W_E+W_F)\operatorname{id}.                           \tag{119.3}
\]

Without the Koszul sign, the cross terms add to
`2 d_E tensor d_F`. The executable control has nonzero off-diagonal entries;
characteristic zero and the sign are load-bearing.

## 2. The rank-eight factorization

Take the signed tensor

\[
K=K_t\widehat\otimes K_u\widehat\otimes K_v.
\]

On the exterior basis indexed by subsets of `{t,u,v}`, `K` has rank eight,
with four even and four odd generators. Direct polynomial matrix
multiplication proves

\[
d_K^2=(t^2+u^2+v^2)\operatorname{id}_8.                  \tag{119.4}
\]

The same construction is checked for exponent tuples `(2,3)` and `(2,3,4)`;
the result is sum-of-potentials tensoring, not an intersection theorem.

## 3. Seven curved faces and their maps

Put `I_t=(t^2)`, `I_u=(u^2)`, and `I_v=(v^2)`. For every nonempty
`I subset {t,u,v}`, set

\[
S_I=S/(x^2:x\in I),\qquad
W_I=(t^2+u^2+v^2)|_{S_I},\qquad
K_I=S_I\otimes_S K.                                      \tag{119.5}
\]

There are exactly seven curved faces. Matrix reduction on each face verifies
`d_{K_I}^2=W_I id`. For `I subset J`, extension along the quotient
`q_{I,J}:S_I -> S_J` gives

\[
q_{I,J}^*K_I=K_J,
\qquad q_{I,J}(W_I)=W_J.                                 \tag{119.6}
\]

The full Boolean cube has twelve cover arrows; nine lie between its seven
nonempty faces. Its six square faces strictly commute because the two
iterated quotient maps have the same kernel sum. The ordered ports are
carried by the simultaneous `(t,u,v)` ordering of exterior generators,
ideals, potentials, and incidence signs.

## 4. Curved incidence totalization

Use the signed nonaugmented incidence complex

\[
\bigoplus_i K_i\longrightarrow
\bigoplus_{i<j}K_{ij}\longrightarrow K_{123}.             \tag{119.7}
\]

If `partial` is the incidence differential and a vector has factorization
parity `p`, the total differential is

\[
D=d_K+(-1)^p\partial.                                    \tag{119.8}
\]

Naturality of `d_K` under quotient makes the two summands anticommute, while
`partial^2=0`. Hence

\[
D^2=W\operatorname{id}.                                  \tag{119.9}
\]

This is checked exhaustively after the faithful finite truncation
`S/(t^3,u^3,v^3)`: all 784 face/parity/monomial states satisfy the equation.
The unsigned mutation fails on a nonempty population.

## 5. Curved Fubini and the augmentation cone

Reordering the finite direct-sum basis gives a literal Curved Fubini
isomorphism

\[
K\widehat\otimes\operatorname{Tot}_{\rm inc}(F)
\cong
\operatorname{Tot}_{\rm inc}(K\widehat\otimes F).        \tag{119.10}
\]

It is the Koszul permutation between factorization parity and incidence
degree, not a general continuity theorem.

Theory 118 proved exactness of the coordinate augmented sequence

\[
0\to S/(t^2u^2v^2)\to\bigoplus_i S/I_i
\to\bigoplus_{i<j}S/(I_i+I_j)\to S/(I_t+I_u+I_v)\to0.
\]

Tensoring with finite-flat `K` remains exact degreewise. Therefore the cone
of

\[
K\otimes S/(t^2u^2v^2)
\longrightarrow\operatorname{Tot}_{\rm inc}(K_I)          \tag{119.11}
\]

is the finite totalization of an exact sequence of curved objects and is
absolutely acyclic. This gives an equivalence in the absolute derived
factorization category. Literal contractibility over every quotient is not
claimed.

## 6. Coefficient shadow survives before Euler folding

Extend the finite-free resolutions of the hostile pair `Q13,Q22` from
`Q[t]` to `S`. On the `t^2` face their module elementary divisors are

\[
(1,2)\quad\text{and}\quad(2,2),                           \tag{119.12}
\]

and their ordered length-two word divisors are `(1,1,1,2)` and
`(2,2,2,2)`. Tensoring with rank-eight `K` repeats, rather than identifies,
these packets. The coefficient homological degree, factorization parity, and
incidence degree are three independent gradings. Finite permutation of their
totalization orders commutes exactly:

\[
\operatorname{Tot}_{\rm inc}(P\otimes K_I)
\cong P\otimes\operatorname{Tot}_{\rm inc}(K_I).          \tag{119.13}
\]

But `K` has even and odd ranks both four. Euler parity assigns weight zero to
both hostile packets. Thus the multigraded coefficient-curved object is
separating while its Euler scalarization collides; scalar parity is not
conservative.

## Theorem 119.A -- finite flat coordinate curved incidence

For three coordinate principal potentials and finite flat matrix
factorizations, signed tensor product, potential-preserving quotient
restriction, and finite incidence totalization form a coherent curved
diagram. Curved Fubini is a strict signed isomorphism; the augmented
coordinate comparison has an absolutely acyclic cone; and any bounded
finite-free coefficient resolution commutes with this comparison while its
full grading is retained.

The theorem is scoped to the coordinate distributive ideal lattice. It does
not imply descent for arbitrary arrangements, nonflat factors, unbounded
totalizations, or scalarized observers.

> **Freeze evidence, not ontology.**
