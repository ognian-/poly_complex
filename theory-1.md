# Arithmetic Polyhedral Complexes

## An encoding of polynomial arithmetic, its topology, rewrite theory, and connections with incidence geometry, knots, ribbon categories, tensor networks, and discrete Morse theory

## Abstract

This document develops a formal version of a proposed encoding in which:

* vertices carry scalar or variable labels;
* each boundary (2)-cell evaluates to the product of the labels on its vertices;
* a (3)-dimensional carrier evaluates to the sum of its boundary-face products;
* arbitrarily many vertices may carry the constants (0), (1), and (-1).

## Current unified continuation: Theory 55

The original scalar face-sum theory now has a presentation-valued extension.
For a finite based family of attaching words, the exact object is the
cell-indexed residual section `(rho(r_i)-I)_i`; Fox differentiation resolves
it through adjacent generator residuals, and only its simultaneous zero locus
admits the corresponding twisted chain complex.  This links the polyhedral,
ETP, EML, Work2, factorization, object-per-dimension, fold, metric, and
reflective lines while retaining explicit losses between them.

The scoped theorem, formal boundary, and operational selector are
[theory-55.md](theory-55.md) and
[presentation-residual-transfer-atlas.md](presentation-residual-transfer-atlas.md).

The encoding naturally represents elements of the polynomial ring

[
R=\mathbb Z[X],
]

where (X={a,b,c,\ldots}) is the set of variable labels. Its essential invariant is not the ordinary topology of the carrier but a signed multiset of monomials contributed by its boundary faces. Ordinary homology and homotopy are therefore too coarse to classify algebraic equality. Algebraic equivalence can, however, be expressed as equality of a decorated top cohomology class, or as homotopy of maps into an Eilenberg–Mac Lane space.

Addition is realized by disjoint union or gluing through zero-valued ports. Multiplication is convolution of signed face-monomial data. The quotient of arithmetic complexes by equality of their evaluations is canonically the polynomial ring (\mathbb Z[X]). A local geometric replacement is valid precisely when it conserves its signed monomial contribution. This criterion shows why ordinary barycentric subdivision usually fails and suggests three remedies: semantic macrofaces, transferred face cochains, or correction complexes.

The theory then admits several extensions. Projective incidence configurations can implement addition and multiplication by join-and-intersection constructions. Embedded incidence or wiring graphs lead to braid groups and Reidemeister moves. Ribbon and hypergraph categories make copying, braiding, distributivity, and cancellation explicit. Tensor networks provide a factorized syntax and complexity measures. Discrete and algebraic Morse theory can remove geometric scaffolding while transferring the arithmetic decoration. Finally, higher-dimensional rewriting organizes rules, relations among rules, and relations among those relations.

---

## 1. The basic encoding

### 1.1 Formal labels

Let

[
X={a,b,c,\ldots}
]

be a set of indeterminates, and let

[
R=\mathbb Z[X]
]

be the free commutative polynomial ring on (X).

An **arithmetic polyhedral complex** consists of:

1. a finite regular polyhedral complex (K) of dimension at most (3);
2. a vertex-labeling map
   [
   \ell:K^{(0)}\longrightarrow X\sqcup{-1,0,1};
   ]
3. a specification of which (2)-cells are externally visible boundary faces.

For a manifold-like (3)-complex, the external faces are simply the cells in the topological boundary. More combinatorially, they may be taken to be the (2)-cells incident to exactly one (3)-cell.

Interpret the label of a vertex as the corresponding element of (R). For an external (2)-cell (F), define its monomial value by

[
m_\ell(F)=\prod_{v\in V(F)}\ell(v).
]

Distinct vertices carrying the same variable label count separately. Thus a face with two different vertices both labeled (a) contributes (a^2).

The value of the entire complex is

[
\boxed{
\Phi(K,\ell)=
\sum_{F\subseteq\partial K}
m_\ell(F)
}
\tag{1}
]

where the sum ranges over the external boundary (2)-cells.

When there is no risk of ambiguity, write simply (\Phi(K)).

---

### 1.2 Why the external-boundary convention matters

One could initially define the value of each (3)-cell (C) by

[
\operatorname{val}(C)
=====================

\sum_{F\subseteq\partial C}m(F).
]

This works for a single (3)-cell. For a complex containing several (3)-cells, however, summing (\operatorname{val}(C)) over all (C) counts every shared internal face twice.

There are therefore two distinct interpretations:

1. **Global state-sum semantics.**
   Only external boundary faces contribute. This is the convention in equation (1).

2. **Circuit semantics.**
   Each (3)-cell is an operation node with its own output, and shared (2)-cells act as internal wires or intermediate values. In that setting, one should retain the value of every (3)-cell rather than collapse the whole complex to one scalar.

The global convention is best for studying a polynomial invariant of a closed carrier. The circuit convention is better for retaining factorization and the syntax of expressions.

---

### 1.3 The pyramid for (a+b)

Take a square pyramid with apex labeled (1). Label the four base vertices cyclically by

[
a,\quad 0,\quad b,\quad 1,
]

so that (a) and (b) are opposite and (0) and (1) are opposite. Triangulate the square base along the diagonal joining the (0)-vertex to the (1)-vertex.

The six triangular boundary faces contribute:

[
\begin{array}{c|c}
\text{Vertex labels of face} & \text{Value}\
\hline
(1,a,0) & 0\
(1,0,b) & 0\
(1,b,1) & b\
(1,1,a) & a\
(a,0,1) & 0\
(b,0,1) & 0
\end{array}
]

and therefore

[
\Phi(K)=a+b.
]

Replacing the vertex labeled (b) by a vertex labeled (1) gives

[
\Phi(K)=a+1.
]

The (0)-vertices suppress unwanted faces, while the (1)-vertices permit geometric padding without changing active monomials.

---

### 1.4 The example (ab+ac+b)

In the proposed construction for

[
ab+ac+b,
]

the nonzero external faces are arranged to have label products

[
ab,\qquad ac,\qquad b,
]

while every other exposed face contains a (0)-vertex. Consequently,

[
\Phi(K)=ab+ac+b.
]

The detailed geometry is not algebraically essential. What matters is the signed multiset of monomials on the external faces.

---

## 2. The complete algebraic invariant

### 2.1 Exponent vectors and face signs

Let

[
\mathcal M=\mathbb N^{(X)}
]

be the free commutative monoid of finitely supported exponent vectors.

For every boundary face (F) that does not contain a (0)-vertex, define

[
\alpha_F(x)
===========

#{v\in V(F):\ell(v)=x},
\qquad x\in X.
]

Thus (\alpha_F) records the multiset of variable labels on (F).

Define its sign by

[
\varepsilon_F
=============

(-1)^{n_{-1}(F)},
]

where (n_{-1}(F)) is the number of vertices of (F) labeled (-1). Vertices labeled (1) do not affect either the sign or the exponent vector.

Now define the finite-support function

[
c_K:\mathcal M\longrightarrow\mathbb Z
]

by

[
c_K(\alpha)
===========

\sum_{\substack{
F\subseteq\partial K\
0\notin\ell(V(F))\
\alpha_F=\alpha
}}
\varepsilon_F.
\tag{2}
]

This is the **signed monomial signature** of (K).

---

### 2.2 Reconstruction of the polynomial

For an exponent vector (\alpha), write

[
X^\alpha=\prod_{x\in X}x^{\alpha(x)}.
]

Then

[
\boxed{
\Phi(K)=
\sum_{\alpha\in\mathcal M}
c_K(\alpha)X^\alpha.
}
\tag{3}
]

The monoid algebra of (\mathcal M) is naturally

[
\mathbb Z[\mathcal M]\cong\mathbb Z[X].
]

Therefore the signature and the polynomial contain exactly the same information.

### Proposition 2.1 — Completeness of the signature

For arithmetic complexes (K) and (L),

[
\boxed{
\Phi(K)=\Phi(L)
\quad\Longleftrightarrow\quad
c_K=c_L.
}
\tag{4}
]

#### Proof

The monomials (X^\alpha) form a (\mathbb Z)-basis of (\mathbb Z[X]). Two polynomials are equal precisely when the coefficient of every monomial agrees. Those coefficients are exactly the values (c_K(\alpha)). (\square)

Thus algebraic equivalence can be checked without studying the geometry of the carrier:

1. remove every face containing (0);
2. ignore every (1)-vertex;
3. reduce the number of (-1)-vertices modulo (2);
4. sort the remaining variable multiset;
5. collect identical monomials;
6. cancel opposite signs.

---

### 2.3 Universal property among signed face-local valuations

Let (A) be an abelian group.  Suppose an invariant (v) is additive under
disjoint union of signed face occurrences, changes sign under orientation
reversal, and the contribution of a positive face depends only on its exponent
vector (alpha).  If that contribution is (w(alpha)), then

[
v(K)=\sum_F\varepsilon_Fw(\alpha_F)
    =\sum_\alpha c_K(\alpha)w(\alpha).
]

Thus (v) factors uniquely through the signed signature
(c_K\in\mathbb Z^{(\mathcal M)}).  This is a theorem about additive,
sign-cancelling, face-local valuations only; incidence, gluing, ordering,
topology, and path data lie outside its hypotheses.  If a move system is
complete on every observed (\Phi)-fiber and an invariant is constant on every
move edge, then on that observed image it also factors through (\Phi).  A
candidate distinguishing equal-(\Phi) presentations must therefore violate
invariance, completeness, or face locality rather than evade the
factorization.

---

### 2.4 Three different notions of equality

The intended coefficient ring must be specified.

#### Formal polynomial equality

[
\Phi(K)=\Phi(L)\quad\text{in }\mathbb Z[X].
]

This means the identity holds universally for formal commuting variables.

#### Equality subject to relations

If the variables satisfy an ideal of relations (I\subseteq\mathbb Z[X]), define

[
K\sim_I L
\quad\Longleftrightarrow\quad
\Phi(K)-\Phi(L)\in I.
]

For example, Boolean variables may satisfy

[
x^2-x=0.
]

#### Equality under one numerical assignment

Given a commutative ring (A) and an assignment

[
\rho:X\longrightarrow A,
]

there is a unique ring homomorphism

[
\bar\rho:\mathbb Z[X]\longrightarrow A.
]

The numerical values agree when

[
\bar\rho(\Phi(K))=\bar\rho(\Phi(L)).
]

This is weaker than formal equality. Over finite rings, different polynomials can even define the same polynomial function.

---

## 3. Realizing arbitrary polynomials

### 3.1 A monomial pyramid

Let

[
M=\varepsilon x_1x_2\cdots x_d,
\qquad \varepsilon\in{1,-1}.
]

Construct a polygon whose cyclic vertex labels are

[
\varepsilon,\quad x_1,\ldots,x_d,\quad 1,\quad 1.
]

Cone this polygon to an apex labeled (0).

The base face contributes

[
\varepsilon x_1\cdots x_d=M.
]

Every lateral face contains the (0)-apex and hence contributes zero.

The adjacent pair of (1)-vertices gives a distinguished lateral triangular face labeled

[
(0,1,1).
]

This is a standard **zero port**.

For a constant monomial, pad the base with enough (1)-vertices to form a polygon.

---

### 3.2 Integer coefficients

If

[
p=\sum_\alpha c_\alpha X^\alpha,
]

use (|c_\alpha|) copies of the corresponding monomial pyramid, choosing the sign of the base according to the sign of (c_\alpha).

Disjoint union gives a realization of (p). A connected realization is obtained by gluing the monomial pyramids successively along their standard ((0,1,1)) ports. Gluing two (3)-balls along a boundary disk again gives a (3)-ball, and only zero-valued faces are removed.

### Proposition 3.1 — Realization theorem

Every polynomial

[
p\in\mathbb Z[X]
]

has a realization by a connected arithmetic polyhedral complex whose carrier is a PL (3)-ball.

This immediately shows that the encoding is algebraically universal for commutative integer-coefficient polynomial arithmetic.

---

## 4. Two structural consequences

### 4.1 Active-face minimality

Call a boundary face **active** when its product is nonzero. Let

[
A(K)
====

#{F\subseteq\partial K:m(F)\neq0}.
]

For each monomial (\alpha), let (n_+(\alpha)) and (n_-(\alpha)) count the positive and negative active faces carrying that monomial. Then

[
c_K(\alpha)=n_+(\alpha)-n_-(\alpha).
]

Therefore

[
n_+(\alpha)+n_-(\alpha)\geq |c_K(\alpha)|.
]

Summing over all monomials gives

[
\boxed{
A(K)\geq
\sum_\alpha |c_K(\alpha)|.
}
\tag{5}
]

The standard monomial-pyramid realization attains equality.

### Proposition 4.1 — Minimal number of active faces

For a fixed polynomial (p), the minimum possible number of active boundary faces among all literal face-sum realizations is

[
\boxed{
|p|_{\mathrm{coeff},1}
======================

\sum_\alpha |[X^\alpha]p|.
}
\tag{6}
]

Thus the expanded normal form is already optimal with respect to the number of active faces.

It may not be optimal with respect to:

* total number of vertices;
* zero-valued scaffolding faces;
* total (3)-cells;
* genus or embedding complexity;
* arithmetic-circuit size.

This is an important separation. Compression by factorization is impossible at the level of active face count because the face semantics is intrinsically an expanded sum of monomials. A separate circuit layer is required to represent (a(b+c)) more compactly than (ab+ac).

---

### 4.2 A simplicial degree obstruction

If every semantic (2)-cell is a triangle, an active face contains at most three variable-labeled vertices. Consequently, it can contribute only a monomial of total degree at most (3).

Therefore a literal simplicial version of the encoding cannot represent a monomial such as

[
abcd
]

using vertex products alone.

Arbitrary polynomial degree requires at least one of:

1. polygonal semantic faces of unbounded valence;
2. weighted triangles whose weights are not recomputed only from their vertices;
3. macrofaces consisting of several triangles but treated as one semantic cell;
4. a hierarchical multiplication circuit.

This issue is fundamental, not merely technical.

---

## 5. Why ordinary homology and homotopy do not classify algebra

### 5.1 Same topology, different polynomial

Every connected realization supplied by Proposition 3.1 is a (3)-ball. Thus complexes encoding

[
a+b,\qquad ab+ac+b,\qquad a^7-3bc+1
]

may all have contractible carriers with boundary (S^2).

Their ordinary homology is identical:

[
H_0(K)\cong\mathbb Z,
\qquad
\widetilde H_i(K)=0.
]

Their boundaries likewise have

[
H_0(S^2)\cong H_2(S^2)\cong\mathbb Z,
\qquad
H_1(S^2)=0.
]

Hence ordinary homotopy equivalence does not imply algebraic equality.

---

### 5.2 Same polynomial, different topology

Under external-boundary semantics, adjoining a closed (3)-complex contributes no boundary faces. Thus

[
\Phi(K\sqcup M)=\Phi(K)
]

for any closed (3)-complex (M), while the topology generally changes.

If nonmanifold carriers are allowed, one can make a connected example by attaching a closed complex at a vertex. If carriers are restricted to (3)-balls, all carriers are already homotopy equivalent, so ordinary topology becomes completely unable to distinguish terms.

Thus ordinary homotopy or homology is neither a sound nor a complete invariant of polynomial equality.

---

### 5.3 Exact carrier certificates and a finite-gauge separator

For a finite pure tetrahedral (3)-complex, local manifold structure can be
certified combinatorially rather than inferred from homology.  The implemented
certificate constructs every link and requires

* each vertex link to be a combinatorial (S^2) or (D^2);
* each edge link to be a combinatorial (S^1) or an interval;
* every triangle incidence to be one or two;
* the boundary types to agree with whether the complex is closed.

The surface tests use connectivity, edge incidence, all local graph links,
Euler characteristic, and boundary components.  They certify the boundary of
the (4)-simplex as closed and a tetrahedron as a manifold with boundary, while
rejecting three tetrahedra sharing one face.

Local links plus integral homology still do not recognize (S^3).  Sage's
(16)-vertex, (90)-tetrahedron Poincare homology sphere and the boundary of the
(4)-simplex both have

[
H_0=H_3=\mathbb Z,\qquad H_1=H_2=0,
]

with all vertex links (S^2) and all edge links (S^1).  Their fundamental
groups have orders (120) and (1), respectively.  Exhaustive substitution of
the actual Sage relators into (A_5) gives

[
|\operatorname{Hom}(\pi_1\Sigma,A_5)|=121,
\qquad
|\operatorname{Hom}(1,A_5)|=1.
]

Thus the connected trivial-cocycle finite-gauge invariant

[
Z_{A_5,1}(M)=\frac{|\operatorname{Hom}(\pi_1M,A_5)|}{60}
]

takes values (121/60) and (1/60) and separates this homology-sphere pair.
This is a detector, not an arbitrary (3)-sphere or (3)-ball recognition
algorithm.  Independently supplied (1\leftrightarrow4) and
(2\leftrightarrow3) histories can also be replayed as construction
certificates, but no search for such a history is claimed.

For the geometric-kernel problem, the carrier and the arithmetic boundary
are now separated more sharply.  An arithmetic macroball has the typed form

[
B=(S,\tau(S),T,c,\ell,\mathrm{cert}).
]

Here (S) is a finite connected oriented regular polygonal decomposition of
(S^2), (\ell) labels only its semantic vertices, (\tau(S)) is the
deterministic tagged face-centre refinement with inert mesh vertices, and
(T) is a triangulated carrier whose oriented boundary is literally
(\tau(S)).  The field (c) records that literal carrier identification and
orientation.  Arithmetic evaluation is performed on the macrofaces of (S),
not on the triangles of (\tau(S)).

Three carrier-result types remain disjoint:

* `RecognizedBall` records the pinned total backend decision but has no local
  proof transcript;
* `CertifiedBall` carries replayable finite evidence together with the named
  PL implication used to conclude that the carrier is a ball; and
* `RejectedCarrier` carries a replayable local, boundary, or finite-group
  obstruction.

The geometric results below quantify over the certified subtype.  Every
canonical cone has a direct construction certificate, and supplied shelling
or bistellar histories and simply-connected-boundary packages give further
certificate routes.  No coercion turns an opaque recognition Boolean,
homology screen, or local-link screen into a `CertifiedBall`.  The bounded
certificate search returns exactly `YES`, `NO`, or `UNKNOWN`; extensional
coverage of the positive and negative certificate languages and termination
of an unbounded dovetail remain open.

The punctured Poincare control used for this distinction has (16) vertices
and (89) tetrahedra.  It has a connected combinatorial-(S^2) boundary and
passes the local-link and integral-homology screens, but a replayed finite
permutation representation of its deterministic presentation separates a
generator.  This boundary control is distinct from the closed
(90)-tetrahedron homology sphere used in the finite-gauge comparison above.

---

## 6. A decorated cohomology class that does encode the polynomial

Let

[
S=\partial K
]

be a connected oriented closed surface. Orient every (2)-cell compatibly with the orientation of (S).

Define a cellular (2)-cochain

[
\mu_K\in C^2(S;R)
]

by

[
\mu_K(F)=m(F).
]

Because (S) has no (3)-cells,

[
\delta\mu_K=0,
]

so (\mu_K) defines a class

[
[\mu_K]\in H^2(S;R).
]

Let

[
[S]\in H_2(S;\mathbb Z)
]

be the fundamental class. Then

[
\boxed{
\langle[\mu_K],[S]\rangle
=========================

\Phi(K).
}
\tag{7}
]

For a connected oriented closed surface,

[
H^2(S;R)\cong R.
]

Under this isomorphism, the class ([\mu_K]) is determined exactly by the sum of its values on the oriented (2)-cells.

---

### 6.1 Sphere-boundary equivalence

Suppose (K) and (L) are (3)-balls, so that both boundaries are oriented (2)-spheres.

Define a decorated weak equivalence to be an orientation-preserving homotopy equivalence

[
h:\partial K\longrightarrow\partial L
]

such that

[
h^*[\mu_L]=[\mu_K].
]

Since

[
H^2(S^2;R)\cong R,
]

one obtains

[
\boxed{
(K,[\mu_K])\simeq (L,[\mu_L])
\quad\Longleftrightarrow\quad
\Phi(K)=\Phi(L).
}
\tag{8}
]

This is a genuine homotopical formulation, but the decoration is essential. The homotopy type of the carrier alone does not suffice.

---

### 6.2 Eilenberg–Mac Lane formulation

Since cohomology is represented by Eilenberg–Mac Lane spaces,

[
H^2(S;R)\cong [S,K(R,2)].
]

The decorated complex therefore determines a homotopy class of maps

[
f_K:S\longrightarrow K(R,2).
]

For sphere-boundary carriers,

[
\Phi(K)=\Phi(L)
]

if and only if, after identifying their oriented boundary spheres,

[
f_K\simeq f_L.
]

Thus algebraic equivalence is homotopy equivalence of the **decoration maps**, rather than of the underlying polyhedra.

---

### 6.3 Multiple boundary components

If

[
\partial K=S_1\sqcup\cdots\sqcup S_r,
]

then

[
H^2(\partial K;R)\cong R^r.
]

The cohomology class remembers the componentwise vector

[
\boldsymbol{\Phi}(K)
====================

\bigl(\Phi_{S_1}(K),\ldots,\Phi_{S_r}(K)\bigr).
]

The original scalar (\Phi(K)) is the sum of these components. The componentwise invariant is often more useful for gluing and compositional constructions.

---

## 7. Addition, negation, and multiplication

### 7.1 Addition by disjoint union

Define

[
K\oplus L=K\sqcup L.
]

Then

[
\boxed{
\Phi(K\oplus L)=\Phi(K)+\Phi(L).
}
\tag{9}
]

If a connected carrier is required, glue the complexes through standard zero ports. Since the removed port faces contribute zero, the value remains the sum.

---

### 7.2 The correction term for arbitrary gluing

Suppose (K) and (L) are glued along label-preserving isomorphic boundary patches (P_K) and (P_L), both having value (\Phi(P)). Those patches disappear from the external boundary. Hence

[
\boxed{
\Phi(K\cup_P L)
===============

\Phi(K)+\Phi(L)-2\Phi(P).
}
\tag{10}
]

This formula explains why zero ports are convenient: they make the correction term vanish.

---

### 7.3 A relative gluing invariant

For a complex regarded as a bordism

[
K:S_{\mathrm{in}}\longrightarrow S_{\mathrm{out}},
]

define

[
\Psi(K)
=======

## \Phi(S_{\mathrm{out}})

\Phi(S_{\mathrm{in}}).
\tag{11}
]

When two bordisms are composed along a common labeled interface, the intermediate contribution cancels:

[
\Psi(L\circ K)
==============

\Psi(K)+\Psi(L).
\tag{12}
]

This signed relative convention is more categorical than the unsigned external-boundary sum. It turns gluing into addition without requiring the interface value to be zero.

---

### 7.4 Negation

At the signature level, negation is simply

[
c_{-K}=-c_K.
]

A geometric representative can be obtained by replacing every standard positive monomial gadget by the corresponding negative one, or equivalently by multiplying by a standard complex representing (-1).

Then

[
\Phi(-K)=-\Phi(K).
]

Subtraction is

[
K\ominus L=K\oplus(-L).
]

---

### 7.5 Multiplication as convolution

For two signatures (c_K,c_L:\mathcal M\to\mathbb Z), define

[
(c_K*c_L)(\alpha)
=================

\sum_{\beta+\gamma=\alpha}
c_K(\beta)c_L(\gamma).
\tag{13}
]

This is convolution in the free commutative monoid (\mathcal M).

Because exponent vectors add under multiplication of monomials,

[
\sum_\alpha(c_K*c_L)(\alpha)X^\alpha
====================================

\left(\sum_\beta c_K(\beta)X^\beta\right)
\left(\sum_\gamma c_L(\gamma)X^\gamma\right).
]

Define (K\otimes L) to be any standard geometric realization of (c_K*c_L). Then

[
\boxed{
\Phi(K\otimes L)=\Phi(K)\Phi(L).
}
\tag{14}
]

A direct geometric construction is obtained by taking every pair of active boundary faces

[
F\subseteq\partial K,\qquad G\subseteq\partial L,
]

forming the product monomial

[
m(F)m(G),
]

realizing it by a monomial pyramid, and adding all such pairwise gadgets by zero-port gluing.

---

### 7.6 The quotient ring

Define

[
K\sim_{\mathrm{alg}}L
\quad\Longleftrightarrow\quad
\Phi(K)=\Phi(L).
]

Let (\mathfrak A) be the set of arithmetic complexes modulo this equivalence.

### Theorem 7.1 — Algebra of equivalence classes

With operations induced by (\oplus), (-), and (\otimes),

[
\boxed{
\mathfrak A\cong\mathbb Z[X]
}
\tag{15}
]

as commutative rings.

#### Reason

The evaluation map

[
[K]\longmapsto\Phi(K)
]

is well-defined and injective by definition of the equivalence relation. It is surjective by the realization theorem and respects addition, negation, and multiplication.

The geometric operations are not unique on raw complexes, but they are canonical on algebraic equivalence classes.

---

## 8. Distributivity and the loss of syntax

Let (A,B,C) be complexes representing (a,b,c). Then

[
A\otimes(B\oplus C)
]

has signature

[
c_A*(c_B+c_C).
]

By distributivity of convolution,

[
c_A*(c_B+c_C)
=============

c_A*c_B+c_A*c_C.
]

Therefore

[
\boxed{
A\otimes(B\oplus C)
\sim_{\mathrm{alg}}
(A\otimes B)\oplus(A\otimes C).
}
\tag{16}
]

Thus

[
a(b+c)\sim_{\mathrm{alg}}ab+ac.
]

The two raw complexes need not be:

* combinatorially isomorphic;
* PL-isomorphic;
* related by ordinary subdivision;
* related by any particular finite set of local moves.

They are equivalent because their signed monomial signatures agree.

---

### 8.1 Syntax versus semantics

The face-sum invariant remembers only the expanded polynomial. It forgets:

* parentheses;
* shared subexpressions;
* the distinction between (a(b+c)) and (ab+ac);
* the number of times a variable was computed before being reused;
* the order in which operations were performed.

To retain this information, introduce a separate **arithmetic circuit layer** with:

* input wires for variables;
* addition nodes;
* multiplication nodes;
* negation nodes;
* copy nodes;
* output wires.

There is then an evaluation map

[
\operatorname{eval}:
{\text{circuits}}
\longrightarrow
\mathbb Z[X].
]

Different circuits may lie in the same fiber of this map. Polynomial equality and circuit minimization become separate problems.

---

## 9. Classification of local geometric rules

### 9.1 Boundary patches

Let (P) and (Q) be two polyhedral patches filling the same labeled outer interface. For example, both may be cell decompositions of a disk with the same labeled boundary cycle.

Define their relative values by summing the monomials of their exposed (2)-cells:

[
\Phi_{\mathrm{rel}}(P),
\qquad
\Phi_{\mathrm{rel}}(Q).
]

### Theorem 9.1 — Context-independent local replacement

The replacement

[
P\longleftrightarrow Q
]

preserves (\Phi) in every surrounding complex if and only if

[
\boxed{
\Phi_{\mathrm{rel}}(P)
======================

\Phi_{\mathrm{rel}}(Q).
}
\tag{17}
]

Equivalently,

[
c_P=c_Q.
]

#### Proof

When (P) is replaced by (Q), every face outside the patch is unchanged. The change in the total value is precisely

[
\Phi_{\mathrm{rel}}(Q)-\Phi_{\mathrm{rel}}(P).
]

This vanishes in every context exactly when the two relative values agree. (\square)

This theorem classifies the semantic defect of an already meaningful
replacement.  It does not prove that either literal patch embeds in a closed
semantic sphere with the declared interface, nor that the replacement has a
ball-preserving carrier lift.  Those are additional geometric obligations;
the frozen Audit-4 candidates below show that they can fail even when the
defect is exactly zero.

Define the **defect** of a proposed move by

[
D_{P,Q}
=======

## \Phi_{\mathrm{rel}}(P)

\Phi_{\mathrm{rel}}(Q).
\tag{18}
]

Then:

* the rule is universally valid when (D_{P,Q}=0) in (\mathbb Z[X]);
* it is valid modulo relations (I) when (D_{P,Q}\in I);
* it is valid at one numerical assignment when that assignment annihilates (D_{P,Q}).

---

### 9.2 Finite rule discovery

For patches of bounded size, rules can be discovered algorithmically:

1. enumerate pairs of patches with the same outer interface;
2. label interface vertices by formal variables;
3. label auxiliary vertices by (0,\pm1), or by a chosen finite label set;
4. compute both signatures;
5. retain exactly the pairs whose signatures agree;
6. quotient by interface-preserving combinatorial isomorphism.

When auxiliary labels are restricted to a finite set, this is a finite search. If auxiliary labels are allowed to be unknown ring elements, the conservation condition becomes a system of polynomial equations.

For geometric generation, a finite schema must also have a uniformly bounded
changed incidence subcomplex, a finite outer interface and substitution
alphabet, and an effective match determined by the source and its bounded
context.  A target-aware guard, a call to a polynomial-equality oracle, or a
metavariable which rewrites an unbounded input is not a local schema.  Schema
generators and their ground occurrences are separate types.  Quotienting
occurrences by symmetry is valid only after retaining stabilizers and a
checked lift back to the free occurrence module.

---

### 9.3 Edgewise soundness, quotient soundness, and semantic debt

These are three different notions and must not be conflated.  For an oriented
move edge (e:K\to L), put

[
D(e)=\Phi(K)-\Phi(L).
]

* The edge is **edgewise sound** when (D(e)=0) in the declared coefficient
  ring.
* It is **quotient-sound modulo (I)** when (D(e)\in I), checked by an exact
  normal form for the specified ideal.
* A path may instead incur **semantic debt**.  If its edge defects are
  (D_1,\ldots,D_r), its debt profile is
  [
  h_j=\sum_{i=1}^jD_i.
  ]
  It is balanced when (h_r=0), even if some (D_i\neq0).

The identity

[
\sum_i D_i=\Phi(K)-\Phi(L)
]

is a telescope.  Thus equal endpoint values make every connecting path
balanced, but do not make its individual moves valid arithmetic rules.  The
three cases are represented explicitly in `apoly/semantics.py`; later
minimax-debt constructions use the whole profile rather than erasing it.

On any move graph this defect is the exact (1)-cochain (d\Phi): its integral
around every graph cycle is zero.  Given a norm on polynomials, the semantic
debt height of a path is the maximum norm of its partial sums.  For the
hexagon with labels ([1,a,b,1,1,1]), the two equal-signature triangulations
(T_0,T_9) have no zero-defect flip path, while exact bottleneck search gives
minimax debt height (2).  All six pentagonal and three commuting-square faces
have telescoping boundary sum zero.  Exactness is not a higher-coherence
theorem: it gives scalar cycle cancellation, not a filler cell.

---

### 9.4 Defect quotients

For a specified finite scalar rule family (\mathcal R) in a parameter ring
(P), let

[
I_{\mathcal R}=\langle D_r:r\in\mathcal R\rangle,
\qquad
A_{\mathcal R}=P/I_{\mathcal R}.
\tag{18a}
]

Every supplied rule is quotient-sound in (A_{\mathcal R}), and the residue
class ([\Phi(K)]) is the universal scalar value relative to precisely those
relations: any specialization annihilating all (D_r) factors through the
quotient.  This construction does not make the original rules sound in (P),
nor does it assert geometric completeness or higher coherence.

For a field (k), the (k)-points of
(\operatorname{Spec}(A_{\mathcal R}\otimes k)) are exactly the scalar
parameter specializations annihilating the supplied defects.  Local rings,
tangent spaces, and obstruction orders describe infinitesimal behavior only
when they are actually computed; Section 12.1 supplies one such complete
local-Artin calculation.  Selected defect syzygies and free resolutions have
also been computed for the labelled hexagon, but only in the explicitly typed
coordinate systems compared in Section 15.4.1.

For the complete 14-vertex hexagon flip graph with labels
([1,a,b,1,1,1]), its 21 oriented edges yield six distinct nonzero defects in
(\mathbb Q[a,b]).  Exact Groebner reduction gives

[
I_{\mathcal R}=\langle a-1,b-1\rangle,
\qquad
[\Phi(T)]=4\quad\text{for every one of the 14 triangulations}.
\tag{18b}
]

This is a classification of the scalar quotient for that selected finite
graph.  It is not a rule-scheme ideal for other polygons or contexts, and the
selected syzygy resolutions do not supply such a general classification.
The richer nonreduced pentagon quotient, its local Artin rings, and its
ideal-valued state sums are treated separately in Section 12.1.

### 9.5 Integral local gaps and the frozen geometric presentation

For one bounded interface type ((b,I)), let the exact free modules and maps be

```text
dPhi_(b,I) : Occurrence_(b,I) -> Evaluation_(b,I)
dM_(b,I)   : Move_(b,I)       -> Occurrence_(b,I).
```

Only after checking `dPhi_(b,I) * dM_(b,I) = 0` entry by entry do we form

```text
Gap_(b,I)(M) = ker_Z(dPhi_(b,I)) / im_Z(dM_(b,I)).
```

This is an integral quotient with Smith/Hermite witnesses, not a rational-rank
surrogate.  At each of three declared one-label interface bounds, the exact
comparison is

| move columns | integral gap |
|---|---:|
| the two Work-83 seed columns | (\mathbb Z\oplus\mathbb Z/2) |
| all thirteen exact finite-panel columns | (0) |
| the final geometric horizontal family (M_h=\varnothing) | (\mathbb Z^3) |

The all-exact row is a finite algebraic ceiling, not a geometric move
presentation.  The gap coordinates, compressed polynomial defects,
flip-graph cycles, and minimal Koszul coordinates remain four distinct types.

The subsequent finite semantic registry contained (28) directed rows:
(18) exact candidates, two quotient-only candidates, two balanced-debt
candidates, and six rejected rows.  Exact scalar soundness did not suffice for
a geometric lift.  Every literal exact endpoint exposed a semantic edge while
its frozen interface contained only vertices.  The closed-surface interface
condition therefore obstructed all (18) candidates as globally parametric
local replacements.  Sixteen were excluded outright; the two
correction-wallet directions survived only as conditional, structural-only
whole-sphere transports.  Consequently the reviewed presentation is

```text
M_h     = empty,
M_total = M_v,
```

where (M_v) consists of the four guarded interior bistellar schemata and the
two orientation-preserving whole-sphere reindexings remain a separate
equation theory (E_{\mathrm{geom}}).

This exact presentation is not complete for its certified arithmetic-
macroball class.  Let (K_0) be the canonical cone on the all-zero tetrahedral
semantic sphere, and let (G(\varnothing)) be the canonical connected zero
constructed by the occurrence section.  Both have empty raw occurrence bag,
value (\Phi=0), and shape ((V,E,F)=(4,6,4)), but their preserved constant
face-incidence profiles are respectively

```text
K0:       (0,0,12)
G(empty): (0,6,6)
```

in the order ((-1),1,0).  Every occurrence of the frozen presentation
preserves the full label/face-incidence profile, hence no path of arbitrary
finite length joins these certified endpoints.  For every (n\geq0), the same
invariant separates (G([+x^n,-x^n])) from (G(\varnothing)); the zero fibre
therefore has infinitely many components for this one presentation.

The exact verdict is `negative_for_M_total`.  It is not
`negative_for_all_finite_locality`, and the inherited unrestricted
evaluation-connectivity question remains open.  The proof-producing endpoint
API correspondingly returns exactly

```text
Path | Obstruction | ScopedUnknown.
```

Detector discrepancies give search-free all-finite-path obstructions for the
frozen presentation; equal-detector requests outside named induced coverage
remain unknown.  Exact nonidentity shortest paths are asserted only in the
complete named `ONE_FOUR` universe with (468) states and (432) undirected
edges, never among paths allowed to leave that universe.

---

## 10. Why ordinary subdivision usually fails

### 10.1 Stellar subdivision of a polygon

Suppose an (n)-gon has cyclic vertex labels

[
x_1,\ldots,x_n
]

and therefore contributes

[
M=x_1x_2\cdots x_n.
]

Insert a central vertex labeled (t) and replace the polygon by triangles

[
(t,x_i,x_{i+1}),
\qquad x_{n+1}=x_1.
]

The new contribution is

[
t\sum_{i=1}^n x_ix_{i+1}.
\tag{19}
]

For the subdivision to preserve the value, one needs

[
\boxed{
x_1x_2\cdots x_n
================

t\sum_{i=1}^n x_ix_{i+1}.
}
\tag{20}
]

For algebraically independent labels and

[
t\in{-1,0,1},
]

this is generically impossible.

---

### 10.2 Degree obstruction

Suppose an old active face contains (d) variable-labeled vertices. Its monomial has total variable degree (d).

Assume that, after subdivision:

* every new vertex has label in ({-1,0,1});
* every child face contains at most (q) variable-labeled old vertices.

Then every new face monomial has degree at most (q), so their sum also has degree at most (q).

### Proposition 10.1 — Degree obstruction

If

[
d>q,
]

the subdivision cannot preserve the old face value as a formal polynomial.

Consequences:

* in a central stellar triangulation, (q\leq2);
* in a true barycentric subdivision of a polygon, every small triangle contains at most one original vertex, so (q\leq1);
* a generic face carrying a product of several variables cannot be barycentrically subdivided while labels on all new vertices remain in ({-1,0,1}).

Strategic constant placement can suppress or negate terms, but it cannot recreate missing variable degree.

---

### 10.3 Exact local conservation law

If an old face (F) is replaced by a patch (\mathcal P), the necessary and sufficient condition is simply

[
\boxed{
m(F)
====

\sum_{G\in\mathcal P}m(G).
}
\tag{21}
]

This is the local arithmetic analogue of a conservation law.

Valid examples include:

* subdividing a zero face into faces that all contain a (0)-vertex;
* inserting a (1)-vertex along the boundary of a face without splitting its semantic identity;
* inserting two (-1)-vertices into a face boundary;
* allowing one child face to retain the complete monomial while every other child is zero;
* adding pairs of identical child monomials with opposite signs.

---

### 10.4 All-degree oriented stellar weights

There is a complete answer for a different enrichment: a strictly alternating
polynomial weight (m(a,b,c)) on an oriented triangle satisfying

[
m(a,b,c)=m(v,a,b)+m(v,b,c)+m(v,c,a).
]

Setting (v=0) gives (m=\delta g) with (g(x,y)=m(0,x,y)); conversely every
strictly alternating edge polynomial (g) satisfies the stellar identity after
the six new-vertex terms cancel.  In total degree at most (D), a basis is

[
m_{p,q}(a,b,c)=
\det\begin{pmatrix}1&1&1\\a^p&b^p&c^p\\a^q&b^q&c^q\end{pmatrix},
\qquad p>q\geq1,\quad p+q\leq D,
]

and

[
\dim S_{\leq D}=\left\lfloor\frac{(D-1)^2}{4}\right\rfloor.
]

No division is used, so the theorem holds in every characteristic when
strict diagonal vanishing is included in “alternating.”  In characteristic
two the sign of orientation reversal is invisible, although the diagonal
condition remains essential.  Since every such (m) is a coboundary, its sum
on every closed oriented simplicial boundary is zero by cochain Stokes.  The
degree-three Vandermonde is merely the first basis vector (m_{2,1}).

---

## 11. Three robust ways to make subdivision compatible

### 11.1 Semantic macrofaces

Maintain two cell structures:

[
\partial T=\tau(S)\xrightarrow{\pi}S.
]

Here:

* (S) is the coarse oriented semantic polygonal sphere;
* (\tau(S)) is its deterministic tagged face-centre boundary refinement;
* (T) is a triangulated certified (3)-ball whose boundary is literally
  (\tau(S)); and
* every triangle of (\tau(S)) is tagged by the semantic face of (S) to which
  it belongs.

The arithmetic evaluation is performed on the faces of (S), not independently on every triangle of (T).

Mesh-only face centres and interior vertices are inert and cannot enter a
semantic monomial.  Thus a permitted retriangulation changes (T) over fixed
(S), while leaving (S) and (\Phi) unchanged.  The separately named
`Phi_mesh` is only a diagnostic and cannot replace `Phi_semantic`.

This is the cleanest solution when triangulations are needed for geometric or computational purposes.

The raw occurrence functor (U) retains every signed nonzero semantic-face
occurrence without cancellation, and collection is the separate map to the
coefficient vector:

```text
Phi = collect . U.
```

For every finite occurrence tuple, the executable connected constructor (G)
uses zero-labelled scaffolding and satisfies `U(G(a)) = a` up to occurrence
order.  This is a section of occurrence data, not a path from an arbitrary
(B) to (G(U(B))).  Python constructs this section for every exact finite
tuple.  The formal zero-port construction remains conditional on the named
`FormalZeroPortSectionImplementation` record.  Likewise, `pack` and `erase`
commute with (\Phi) only on their literal canonical-cone common domain; their
coextensive coverage is neither proved nor refuted.

---

### 11.2 Independent face weights

Assign each semantic face an explicit weight

[
\mu(F)\in R.
]

Initially one may set

[
\mu(F)=\prod_{v\in V(F)}\ell(v).
]

After subdividing (F) into (F_1,\ldots,F_r), require only

[
\mu(F)=\sum_{i=1}^r\mu(F_i).
\tag{22}
]

The new weights need not be recomputed solely from the new vertex sets.

For a disk face, this is preservation of a relative top cohomology class in

[
H^2(D^2,S^1;R)\cong R.
]

---

### 11.3 Correction complexes

Suppose a geometric subdivision changes a face contribution from (M) to (S). Attach a zero-port complex representing

[
M-S.
]

Then the combined contribution is again (M).

Because every polynomial has a monomial-pyramid realization, every subdivision defect can be corrected in principle. The drawback is geometric growth: a simple mesh refinement may require many compensating cells.

Here “in principle” is a scalar realization statement.  It does not produce a
bounded local patch with a closed-surface interface or a certified-ball lift.
In the frozen eighteen-candidate lift campaign, no exact semantic candidate
had a globally parametric local lift.  Sixteen rows were obstructed and two
correction-wallet directions admitted only conditional whole-sphere
transports.  A zero-labelled collar is still semantic geometry and cannot be
hidden in the carrier while keeping the same schema digest.

---

### 11.4 First tensorial boundary escape

The face-only scalar no-go does not apply to a boundary state space with
nontrivial multiplication and coproduct.  For
(A=k[x]/(x^2-\alpha x-\beta)), the unique nondegenerate normalized-special
rank-two Frobenius counit is the regular trace:

[
\epsilon(1)=2,\qquad \epsilon(x)=\alpha,
\qquad \alpha^2+4\beta\neq0.
]

The inverse Frobenius pairing defines the adjoint coproduct; unit,
associativity, both counit equations, coassociativity, both Frobenius
identities, and (\mu\Delta=\operatorname{id}) then hold.  In characteristic
two this reads (\epsilon(1)=0) and (\alpha\neq0).  This is a rigorous
tensorial escape from independent face scalars, but no observable map from
(\Phi) to this state space and no Turaev--Viro boundary condition is presently
implied.

---

## 12. Pachner moves and topological state sums

Pachner moves relate triangulations of the same PL manifold. In dimension (3), the elementary interior moves are the (1\leftrightarrow4) and (2\leftrightarrow3) moves. Pachner’s theorem concerns the PL topology of triangulations, not arbitrary label-dependent arithmetic evaluations. ([ScienceDirect][1])

For the present external-boundary invariant:

* an interior Pachner move is automatically harmless if it leaves the external boundary unchanged;
* a boundary Pachner move must additionally satisfy the local conservation law (21).

A more advanced state-sum theory assigns labels to internal cells, sums over those labels, and chooses tetrahedral and lower-dimensional weights so that the state sum is invariant under all Pachner moves. Turaev–Viro invariants and their spherical-category generalizations follow exactly this pattern: their algebraic weights satisfy identities corresponding to retriangulation moves. ([PDMI][2])

This suggests a major extension:

[
\boxed{
\text{Replace arbitrary strategic constants by local categorical weights
that solve the Pachner equations.}
}
]

The present face polynomial could appear as a boundary specialization or
decategorified sector only after an explicit boundary observable, state, and
verified pairing have been constructed.  None is implied merely by solving
the bulk Pachner equations.

The computations currently available have a narrower scope.  For binary edge
labels, a geometric-(S_4)-constant scalar tetrahedron weight and an unweighted
internal-label sum give a zero-dimensional but **nonreduced** pentagon scheme:
its scheme length is (113), while its reduced support consists of (20)
rational points.  This is not the moduli problem of spherical or fusion
categories: branching, quantum dimensions, units, bubbles, pivotal data,
gauge, and the (1\leftrightarrow4) normalization must also be supplied.  In
particular, a raw fixed-gauge (F)-table is not automatically a spherical
(6j)-symbol.  The convention-correct tetrahedral action has order (24) and is
the geometric action of vertex permutations on the six edges; the historical
order-(12) action and the resulting one-point "projection" claim are
withdrawn.

Separately, the ordered pentagon equations have been solved for the two fixed
multiplicity-free rules (X^2=1) and (X^2=1+X), in a stated unit normalization
and multiplicity-free gauge.  They give the two pointed cocycles and the
Fibonacci/Yang--Lee associator roots.  On the nonpointed branch, writing

[
F^{XXX}_X=\begin{pmatrix}a&b\\c&d\end{pmatrix},
]

the remaining basis change acts by
((b,c)\mapsto(rb,r^{-1}c)) and fixes (a,d,bc).  The equations give

[
d=-a,\qquad bc=a,\qquad e_0=1,\qquad a^2+a-1=0,
]

so the gauge-invariant quotient is
(\mathbb C[a]/(a^2+a-1)).  The slice (b=c) has four coordinate points, with
its residual (\mathbb Z/2) identifying them into the two Fibonacci and
Yang--Lee gauge orbits.  This agrees with the two declared fixed rules; it
does not itself exclude all rules (X^2=1+nX) or supply rigid, pivotal,
spherical, braided, or ribbon structure.

### 12.1 Scheme-theoretic pentagon and ideal state sums

Let

[
A=\mathbb Q[c_0,\ldots,c_{10}]/I_{\mathrm{pent}}
]

be the restricted binary, unweighted pentagon algebra above.  Its length is
(113), while its reduced quotient has length (20).  The complete local Artin
types, grouped by local Hilbert function, are

[
\begin{array}{c|ccccc}
H& (1,11,20,9,1)&(1,7,6,1)&(1,3,1)&(1,1)&(1)\\
\text{number of support points}&1&2&5&4&8.
\end{array}
]

Their lengths sum to (42+2\cdot15+5\cdot5+4\cdot2+8=113).
After centering at a support point, every primary component is a
square-free-face basis with the squares of its degree-one generators killed.
Thus its tangent cone, nilpotency index, socle and complete multiplication
law are read from one finite simplicial face set.

The nilpotents contain information invisible at every reduced point.  For the
one-tetrahedron boundary amplitude (W=c_1), the class

[
\xi=W^2-\frac12W
]

has nonzero normal form (c_9c_{10}-c_1/2) in (A), satisfies (\xi^2=0), and
evaluates to zero at all twenty reduced support points.  Hence reduced point
evaluation is not faithful on the ideal-valued theory.

The normalized (1\leftrightarrow4) equations must be imposed without dividing
by a possibly zero boundary amplitude.  If (Z_1(b)) and (Z_4(b)) denote the
one- and four-tetrahedron contractions for a boundary coloring
(b\in\{0,1\}^6), the exact polynomial cut is

[
K=I_{\mathrm{pent}}\mathbb Q[\nu]
  +\langle\nu Z_1(b)-Z_4(b):b\in\{0,1\}^6\rangle.
]

The sixty-four equations reduce by tetrahedral symmetry to eleven, but the
zero-amplitude equations remain part of the ideal.  The unsaturated cut has a
zero-tensor line and a length-(42) embedded component at its origin.  After
saturation by the irrelevant ideal ((c_0,\ldots,c_{10})), the nonzero cut is
radical of length (15): three points have (\nu=1), twelve have (\nu=2), and
the four other nonzero pentagon points fail the full cut.  In particular, the
full normalized nonzero ansatz kills all the nilpotent directions detected by
(\xi); their survival belongs to the pentagon-only ideal theory.

The fifteen surviving coordinate points collapse further when classified by
closed partition functions.  For a closed combinatorial 3-manifold (M), put
(b_0=|\pi_0M|) and (h(M)=|H^1(M;\mathbb F_2)|).  Their induced functions are

[
1\quad(6\text{ points}),\qquad
2^{b_0}\quad(1\text{ point}),\qquad
2^{-b_0}h(M)\quad(4\text{ points}),\qquad
h(M)\quad(4\text{ points}).
]

Thus local tensor coordinates substantially overcount the four invariants in
this restricted full-Pachner cut.  These functions still do not constitute a
classification of spherical fusion categories: branching, dimensions,
bubbles, pivotal data and gauge are absent from this ansatz.

### 12.2 A genuine rank-two spherical projection

For the positive Fibonacci spherical datum, let the simples be (0,\tau), with

[
\tau^2=0+\tau,qquad d_0=1,qquad d_\tau=\varphi,qquad
D^2=1+\varphi^2=\varphi+2.
]

Both objects are self-dual and the canonical positive Fibonacci pivotal
structure is supplied as input (not reconstructed here from pivotal axioms).
In the
unit-normalized symmetric trivalent gauge, the nontrivial associator block is

[
F^{\tau\tau\tau}_{\tau}=
\begin{pmatrix}
\varphi^{-1}&\varphi^{-1/2}\\
\varphi^{-1/2}&-\varphi^{-1}
\end{pmatrix}.
]

With the project convention
((a,b,c,d,e,f)=(g_{01},g_{12},g_{23},g_{03},g_{02},g_{13})), the spherical
tetrahedral tensor is

[
\operatorname{Tet}(a,b,c,d,e,f)
=\frac{(F^{abc}_d)_{ef}}{\sqrt{d_e d_f}}.
]

This relation is invertible on every admissible channel.  Unlike the raw
fixed-gauge (F)-table, the resulting tensor is invariant under all (24)
geometric tetrahedral transformations.  It satisfies the dimension-weighted
(2\leftrightarrow3) identity on all (2^9) binary boundary labelings, the
bubble relation

[
\sum_f d_f\operatorname{Tet}(e,f)\operatorname{Tet}(e',f)
=\frac{\delta_{e,e'}}{d_e},
]

and the (D^{-2})-normalized (1\leftrightarrow4) identity on all (2^6)
tetrahedron boundaries.  Forgetting the internal factor (d_x) breaks (40) of
the (512) bipyramid equations.  Fibonacci therefore solves the enlarged
spherical equations but is not a point of the restricted unweighted scheme
of Section 12.1.

The two pointed (\mathbb Z/2) theories require a different, branched
description.  Their normalized cocycles are

[
\omega_\epsilon(a,b,c)=(-1)^{\epsilon abc},qquad \epsilon\in\{0,1\}.
]

They satisfy the normalized cocycle equation and the oriented
(2\leftrightarrow3) and (1\leftrightarrow4) identities; reversing a
tetrahedron uses the inverse weight.  The nontrivial cocycle is not required
to be constant under unbranched geometric (S_4).  Normalized 2-cochain gauge
does not change (\omega(1,1,1)), so the two signs give the two pointed
cohomology classes.

For a connected closed oriented 3-manifold, their induced partition
functions are

[
Z_\epsilon(M)=\frac12\sum_{\alpha\in H^1(M;\mathbb F_2)}
(-1)^{\epsilon\langle\alpha^3,[M]\rangle}.
]

The profiles agree on (S^3), (S^2\times S^1), (T^3), and an integral
homology sphere, but (\mathbb{RP}^3) separates them: the values are (1) and
(0).  This classifies the two pointed local data by an induced invariant, not
by coordinates.

The displayed Fibonacci value on (T^3) uses the standard external theorem
that Fibonacci is modular and that its Drinfeld center is
(\mathrm{Fib}\boxtimes\mathrm{Fib}^{\mathrm{rev}}); the braiding and center are
not constructed in this stage.

No observable (O_\ell), TV boundary vector, or verified pairing
((\Phi(K)=\langle O_\ell,Z(M)\rangle)) has been constructed.  The spherical
projection and Pachner identities do not supply that boundary map
automatically.

### 12.3 The exact fixed-boundary carrier fibre

For one semantic sphere (S), let `Carrier(S)` contain the locally certified
triangulated balls whose oriented boundary is literally the tagged mesh
(\tau(S)).  The frozen vertical family has exactly the four guarded interior
schemata

```text
1->4, 4->1, 2->3, 3->2.
```

Each occurrence carries its changed star, inverse occurrence, link guard,
literal before/after boundary, and inert-decoration transport.  Boundary
Pachner moves are not admitted.  The resulting relative-connectivity theorem
is conditional on the named Casali/Pachner source adapters, the PL-ball and
PL-homeomorphism hypotheses, literal equality of the boundary, exact
translation to these four moves, and the inert decoration policy.  It gives
existence of some finite vertical path within one fixed semantic fibre; it
does not produce a transcript, an effective enumeration radius, a numerical
bound, or any horizontal semantic move.

One path potential is nevertheless uniform on every path which does exist.
If (V_T(B)) is the number of oriented carrier tetrahedra, the four vertical
schemata change it by (+3,-3,+1,-1), while the structural reindexings preserve
it.  Hence every frozen path (p:s\to t) satisfies

[
|V_T(t)-V_T(s)|\leq3\,\operatorname{length}(p),
\qquad
\left\lceil\frac{|V_T(t)-V_T(s)|}{3}\right\rceil
\leq\operatorname{length}(p).
]

This is a conditional lower bound on an existing path, not a distance for a
disconnected pair.  Indeed no valid total path-length, intermediate-size, or
proof-DAG bound specification covers all equal-(\Phi) pairs of the frozen
presentation, because (K_0) and (G(\varnothing)) are disconnected.  This is
not an unbounded-distance or asymptotic-complexity theorem.  Casali supplies
no effective bound in this adapter, and the available Mijatovic bound has
closed-(S^3) scope with no discharged transfer to decorated balls with fixed
boundary.

---

## 13. Normal forms and simplification

A complete expanded normal form is obtained as follows:

1. delete all zero-valued faces;
2. remove all (1)-labels from monomial records;
3. reduce the number of (-1)-labels modulo (2);
4. sort variable labels on each face;
5. collect equal monomials;
6. cancel opposite copies;
7. realize the remaining coefficient list by ordered standard monomial pyramids.

Call the result (N(K)). Then

[
\boxed{
N(K)=N(L)
\quad\Longleftrightarrow\quad
\Phi(K)=\Phi(L).
}
\tag{23}
]

This gives a terminating and confluent semantic normalization procedure.  It
is an equality procedure on signed occurrence data; it does not assert that
the original carriers are connected by a chosen geometric move presentation.

The exact occurrence-level implementation uses four finite local rule kinds:
adjacent factor swap, adjacent occurrence swap, opposite-pair cancellation,
and opposite-pair birth.  For all finite ordered signed occurrence words it
proves

```text
OccurrenceConnected(a,b) iff collect(a) = collect(b).
```

The normalizer sorts factors, sorts signed occurrences, and cancels adjacent
opposites, with every elementary source and target retained.  It handles
arbitrary finite degree and multiplicity; neither a whole-list permutation
nor a whole-monomial equality macro is a generating step.

Geometric normalization fails for the exact frozen presentation.  Its
classification ladder is

```text
frozen-M_total connectivity
  => same literal semantic boundary up to permitted reindexing
  => same U
  => same Phi.
```

The converse from equal (U) fails for (K_0) and (G(\varnothing)), which both
have empty occurrence data but different preserved boundary profiles.  The
converse from equal (\Phi) to equal (U) fails for
(G([+x^n,-x^n])) and (G(\varnothing)).  Thus the complete algebraic
occurrence normal form and the refuted geometric normal form are two exact,
noninterchangeable results.

---

### 13.1 Equality versus optimization

The expanded normal form is canonical and active-face minimal, but it may be poor with respect to circuit complexity.

For example, as a circuit,

[
a(b+c)
]

uses one multiplication, one addition, and one occurrence of the (a)-input before copying is considered. Its expanded form

[
ab+ac
]

uses two multiplication nodes.

Thus one should distinguish:

[
\textbf{Equality problem:}\quad
\Phi(K)=\Phi(L),
]

from

[
\textbf{Optimization problem:}\quad
\text{find a low-cost representation of }\Phi(K).
]

Possible costs include:

* total cell count;
* active-face count;
* number of multiplication nodes;
* number of copy nodes;
* number of repeated variable occurrences;
* maximum face valence;
* tensor-network contraction width;
* embedding or knot complexity.

Reverse distributivity and factorization are optimization rules, not necessary equality-testing rules.

---

## 14. Higher-dimensional rewrite theory

Construct a rewrite complex or higher category whose:

* (0)-cells are arithmetic complexes or circuits;
* (1)-cells are elementary value-preserving moves;
* (2)-cells identify parallel rewrite sequences, such as commuting squares, associativity pentagons, or Reidemeister relations;
* (3)-cells encode relations among those (2)-dimensional coherences;
* higher cells encode higher syzygies.

Then:

[
\pi_0
]

classifies terms modulo the chosen moves,

[
\pi_1
]

records loops of rewrites or inequivalent proofs of equality, and higher homotopy groups record coherence among those proofs.

If the rule system is sound and complete, the connected components are indexed by elements of

[
\mathbb Z[X].
]

Polygraphs provide a formal setting in which generators, rewrite rules, critical branchings, identities among relations, and higher coherence cells are treated uniformly. ([arXiv][3])

The current implementation establishes only selected layers of this program.
Rule soundness and the cellular identities
(\partial_1\partial_2=0) and (\partial_2\partial_3=0) do not by themselves
prove termination, confluence, simple connectivity, or finite derivation
type.  The formal (\pi_0) capstone is conditional on well-foundedness and
local confluence.  Likewise, vanishing (H_1) over sampled fields does not imply
(\pi_1=1), and equal cellular boundaries do not justify deleting one of two
distinct (2)-cells unless an explicit (3)-cell relates them.  The historical
redex-subset simplices are ambient incidence complexes, not an Anick
resolution of the evaluation fiber.  Genuine occurrence-level polygraphic
fibers and their critical branchings therefore remain a separate
construction.

There is a second, definition-level issue in the work-21/work-23 chain
models.  Their formal (2)-generator stores two arbitrary (1)-chains with equal
cellular boundary; it does not store ordered, composable paths or an
occurrence-typed branching.  Hence any (1)-cycle (z) is admitted as the first
chain against the zero chain at a constant endpoint.  The Lean declarations
`universalCycleFiller` and `universalCycleFillerO` expose this directly.  Thus
(`\operatorname{im}\partial_2=\ker\partial_1`) for those oversized generator types is true by
construction and has no FDT or finite-homotopy-basis content.

### 14.1 A genuine finite polygraphic fiber

There is now one exact occurrence-level replacement for those ambient
models.  Let (U_{4,3}) be the AC quotient of expressions over
({x,0,1}) with constructors (\mathrm{ADD},\mathrm{MUL}), at most four leaves,
and at most three constructor nodes.  Direct bidegree enumeration and an
independent binary-grafting closure give the same (383) AC classes.  Exactly
(50) evaluate to (x).

For the four oriented zero, unit, absorbing-zero, and distributivity laws,
the induced fiber contains (111) occurrence-typed internal edges.  They lie
over only (81) endpoint pairs, so endpoint deduplication would erase (30)
genuine occurrences.  A further (24) sound distributivity steps leave the
declared bounds; they are recorded as exits and are not silently included in
the finite theorem.

Every unordered pair of internal outgoing occurrences is enumerated.  The
(83) branchings consist of (77) overlapping joins and six disjoint commuting
squares.  Each attached 2-cell stores two composable directed rewrite paths
with the same endpoint; no cell is manufactured from an arbitrary cycle or
deleted merely because another cell has the same cellular boundary.

For the resulting finite 2-complex (X_x), two different maximal-tree
presentations both Tietze-reduce to the trivial group, while Smith normal form
gives

[
H_0(X_x;\mathbb Z)=\mathbb Z,\qquad
H_1(X_x;\mathbb Z)=0,\qquad
H_2(X_x;\mathbb Z)=\mathbb Z^{21}.
]

All (83) relative cell attachments satisfy their exact integral long
sequences.  On the actual 82-cell subcomplex selected by a nontrivial sign
character, ordinary ranks are ((1,1,21)) and the twisted rational dimensions
are ((0,0,21)).  Thus the local-coefficient calculation is performed on a
genuine intermediate complex, not on an ambient filler.

The deterministic paths (\eta_c:c\to x) reach the unique internal normal
object, and all (111) loops

[
e;\eta_{\mathrm{target}(e)};\eta_{\mathrm{source}(e)}^{-1}
]

are nullhomotopic in (X_x).  This is not a coherent contraction: no chosen
2-morphisms or higher coherences are supplied, and the nonzero (H_2) already
obstructs contractibility.  Nor does the finite calculation prove global AC
critical-pair completeness, termination, confluence, or finite derivation
type.  It instead fixes the exact object on which the reported invariants are
valid.

### 14.2 A proof-producing AC-modulo presentation

The later proof-level presentation is

```text
P_AC = (R,E,S).
```

It retains four separately typed primary rewrite schemata (R), four forward
equation schemata (E), and selected steps (S) with checked
(E^\top-R-E^\top) decompositions.  The groupoidal closure (E^\top) presents
exactly the four legacy AC equations, and every symbolic (S) step decreases a
well-founded weight.  The forward equation system itself is not terminating:
forward commutativity has the exact two-step cycle
((a+b)\to(b+a)\to(a+b)).

The literal raw-generator cut has five strict and (22) mixed branchings.  The
complete historical transport retains all (814) ordered
rule/occurrence/unifier provenance rows, (190) endpoint schemes, and (1,016)
transported join steps.  It has (798) raw images and sixteen two-element
fibres.  The joins store both raw paths but have `filler_cell=None`.  Neither
of the two finite-Tietze interfaces has the inverse comparison homotopies
needed for a transfer theorem.

### 14.3 Boundary atlases are not coherent completions

For (P_{AC}), the finite candidate atlas has family counts

```text
strict / mixed / internal-E / sibling-Peiffer / equation-action / Work72
   5   /   22  /     12     /        32         /       20        /    1
```

and attached-filler counts

```text
0 / 0 / 0 / 0 / 0 / 1.
```

The sibling rows split into (16) ADD and (16) MUL contexts.  All twenty
(E\rtimes\Gamma) equation-action shells remain unclosed, and three further
Peiffer residual families remain unconstructed.  The sole attached cell is
the bounded primitive Work-72 repair.  It kills that one ground
(H_1\cong\mathbb Z) class; the doubled control leaves (\mathbb Z/2).  This
does not show that the class persists naturally over labels and contexts.

For the geometric presentation, exact emptiness of (M_h) makes the
horizontal/horizontal and vertical/horizontal families vacuous.  Among the
(16) vertical schema pairs there is one certified bounded boundary and no
filler.  The remaining census contains eight structural/move pairs, one
bounded Peiffer/interchange boundary among sixteen pairs, and two ground
equation-coherence round trips, again with no filler.  These are typed
boundaries and residual families, not an occurrence-complete coherent atlas.
No object or generator map relates (P_{AC}) to (G_{\mathrm{total}}).

### 14.4 Six exact open dispositions

The theorem adapters distinguish double coherence modulo equations, its
globular quotient, and finite derivation type.  Their exact dispositions are

| presentation | double coherence | globular coherence | finite derivation type |
|---|---|---|---|
| (P_{AC}) | `OPEN` | `OPEN` | `OPEN` |
| (G_{\mathrm{total}}) | `OPEN` | `OPEN` | `OPEN` |

For (P_{AC}), the finite registry and finite presentation do not provide a
checked source-compatible finite computad.  For (G_{\mathrm{total}}), exact
finite indexing has profile

```text
vertical / horizontal / equations / labels / contexts / substitutions / whiskers
    4    /      0     /     2     /   3    /    0     /       0       /    1,
```

so it is a finite computad.  Finite indexing does not supply convergence or a
finite homotopy basis.  The failed forward-(E) convergence premise, missing
equation actions, missing globular comparison homotopies, and incomplete
finite-Tietze interfaces are named blockers for sufficient theorems.  Failure
of those sufficient criteria is neither noncoherence nor non-FDT.  The
inherited broad `rewrite.fdt` and four-rule convergence/FDT records remain
open because no quantifier-preserving identification with either new
presentation exists.

### 14.5 Integral linearization and honest pointed labels

The desuspended finite occurrence cuts retain the following exact counts:

```text
P_AC:    248/248/72/1
G_total: 6/6/3/0
```

| presentation | (C_0) | (C_1) | checked shells | attached (C_2) |
|---|---:|---:|---:|---:|
| (P_{AC}) | 248 | 248 | 72 | 1 |
| (G_{\mathrm{total}}) | 6 | 6 | 3 | 0 |

Exactly eight AC shell columns abelianize to zero.  They are degenerate
diagonal self-branchings whose left and right raw words are equal and
nonempty; their eight typed shell identifiers and relation digests remain
distinct.

For each presentation, the degreewise map to its signed occurrence-defect
presentation has (F_0) and (F_1) equal to the identity and (F_2) equal to the
selector of actually attached shells.  The two degree-two split cokernels are
(\mathbb Z^{71}) and (\mathbb Z^3).  Rational candidate-boundary ranks and
nullities are ((60,12)) and ((2,1)), while the attached matrices have
rank/nullity ((1,0)) and ((0,0)).  The candidate nullities are dependencies
among proposed boundaries, not four-cells, and no relation among attached
coherence generators is produced.

Three cross-lane comparisons stop at their first missing typed datum: there
is no map from the (P_{AC}) occurrence cut to the labelled hexagon/Koszul
complex, no encoder from the geometric cut to the local integral gap, and no
object/generator comparison from (P_{AC}) to (G_{\mathrm{total}}).  Equal
dimensions, scalar zero, or an arbitrary zero homomorphism cannot supply any
of these maps.

Separately, finite pointed objects and basepoint-preserving injections act by
relabeling independent copies of the repaired Work-72 chain complex.  Generic
identity, composition, and both chain-naturality laws hold, with the
basepoint inert.  This honest `FI_*^str` construction does not upgrade the
Work-73 three-bound tower: its smallest attempted transposition still has
degree-one residual `((10,1),(48,-1))`.  No finite-generation, stable-range,
or representation-stability theorem follows.

A central research question is therefore not merely whether two complexes have the same polynomial, but whether the kernel congruence

[
\ker\Phi
========

{(K,L):\Phi(K)=\Phi(L)}
]

is generated by a manageable finite family of local geometric moves.

---

## 15. Point-incidence geometry

### 15.1 Projective arithmetic

Fix a projective line with distinguished points representing

[
0,\qquad 1,\qquad \infty.
]

A scalar (x) is represented by another point (P_x) on the line. Classical von Staudt constructions use only:

* joining two points by a line;
* intersecting two lines;

to produce points representing

[
x+y
\qquad\text{and}\qquad
xy.
]

These gadgets can be composed to realize arbitrary integer-coefficient polynomials by point-line incidences. Explicit functional-arrangement formulations show that every integer polynomial can be represented in this way. ([arXiv][4])

This gives a second semantics for arithmetic complexes:

* a label (x) refers to a projective point (P_x);
* multiplication cells are replaced by incidence multiplication gadgets;
* addition cells are replaced by incidence addition gadgets;
* equality means coincidence of output points.

In that formulation,

[
a(b+c)=ab+ac
]

can become a projective incidence theorem rather than an imposed polynomial rewrite.

Skew-linear versions of von Staudt constructions also exist, allowing incidence geometry over division rings and therefore suggesting noncommutative arithmetic variants. ([arXiv][5])

---

### 15.2 Bracket coordinates and incidence ideals

Represent projective points by nonzero vectors

[
v_i\in k^3.
]

Define the bracket

[
[ijk]=\det(v_i,v_j,v_k).
]

Then

[
[ijk]=0
]

means that the corresponding three projective points are collinear.

All brackets satisfy Grassmann–Plücker relations. If certain incidences are imposed, form an ideal

[
J_{\mathrm{inc}}
================

\left\langle
\text{Plücker relations},
\text{ required vanishing brackets}
\right\rangle.
]

Two arithmetic complexes may then be declared incidence-equivalent when

[
\Phi(K)-\Phi(L)\in J_{\mathrm{inc}}.
\tag{24}
]

This discovers identities that are not universally true for arbitrary independent scalars but become true on the chosen geometric realization space.

---

### 15.3 Oriented-matroid circuits as candidate rules

A circuit of a point configuration is a minimally supported signed affine dependence. Schematically,

[
\sum_{i\in C^+}\lambda_i p_i
============================

\sum_{j\in C^-}\mu_j p_j,
\qquad
\lambda_i,\mu_j>0.
]

Such a circuit supports two alternative local triangulations. Replacing one by the other is a geometric bistellar flip.

For a circuit (C), define the arithmetic defect

[
D_C
===

\Phi(P_C^+)-\Phi(P_C^-).
\tag{25}
]

Then:

[
D_C=0
]

means the circuit flip is universally arithmetic-preserving, while

[
D_C\in J_{\mathrm{inc}}
]

means it is valid under the chosen incidence constraints.

Geometric bistellar flips and secondary polytopes provide a systematic organization of triangulations and their elementary transitions. Cycles around (2)-faces of an associated secondary polytope can be interpreted as relations among flip sequences. ([arXiv][6])

---

### 15.4 Incidence-sensitive cohomology

For a hyperplane arrangement, the Orlik–Solomon algebra is generated by symbols for the hyperplanes, with relations derived from dependent sets and circuit boundaries. For a complex hyperplane arrangement, it computes the cohomology ring of the arrangement complement. ([EuDML][7])

This suggests a second invariant alongside (\Phi):

* (\Phi) records products of scalar labels;
* an Orlik–Solomon-type invariant records dependencies among the incidence constraints that support those labels.

This is more relevant than the ordinary homology of the polyhedral carrier when the geometry of point-line dependence is part of the semantics.

For the represented circuit matroid, the implemented computation now uses
no-broken-circuit sets.  Its exact test cases are

[
U_{2,3}: (1,3,2),\qquad
U_{2,4}: (1,4,3),\qquad
A_3: (1,6,11,6).
]

Here the first Betti number of a simple central arrangement is the number of
hyperplanes, not the number of circuits.  These vectors are finite exact
matroid computations; coefficient-sensitive reciprocal-linear relations
require the separate Orlik--Terao layer.

For an exact represented circuit relation
(\sum_{i\in C}\lambda_i a_i=0), that layer uses the coefficient-sensitive
polynomial

[
D_\lambda=\sum_{i\in C}\lambda_i
\prod_{j\in C\setminus\{i\}}x_j.
]

On the algebraic torus,
(D_\lambda=(\prod_jx_j)\sum_i\lambda_i/x_i), so simultaneous circuit
vanishing is equivalent to the reciprocal vector ((1/x_i)) lying in the row
space of the representation matrix.  For the represented four-column example
in work 40, the NBC initial complex has Hilbert series
((1+2t)/(1-t)^2) and degree counts (1,4,7,10,13,16,19).  The equations and
torus locus depend on the circuit coefficients; the NBC complex and Hilbert
series depend only on the ordered underlying matroid supports.  Exact subset
ranks identify that support matroid as (U_{2,4}), with

[
T_M(x,y)=x^2+2x+2y+y^2,
\qquad
\chi_M(q)=q^2-4q+3.
]

### 15.4.1 The bounded associahedral comparison gap

The hexagon calculations admit one exact associahedral dictionary, provided
the primal and dual objects are not conflated.  The primal GKZ associahedron
has

[
(f_0,f_1,f_2)=(14,21,9),
]

with six pentagonal and three square facets.  Its polar boundary, equivalently
the type-(A_3) cluster complex, has ordered face counts ((9,21,14)).  The 14
hexagon triangulations, the 14 noncrossing type-(A_3) clusters, and the 14
cyclic-planar six-leaf tree split systems are in explicit mutually inverse
bijection, and their 21 flips give the same cubic exchange graph.  These 14
tree cones form the checked positive tropical subfan.  They are a strict
subset of the 105 full tropical tree cones and are not the full
nine-dimensional quotient ambient Gröbner fan.

For the rooted evaluation word ((1,a,b,1,1,1)), the cellular facet boundaries
span the complete rank-eight flip-graph cycle lattice.  Exact integral
comparison maps have profiles

| comparison | source to target | rank | kernel | free cokernel |
|---|---:|---:|---:|---:|
| facet boundaries to graph cycles | (9\to8) | 8 | 1 | 0 |
| graph cycles to occurrence syzygies | (8\to20) | 8 | 0 | 12 |
| graph cycles to six-generator syzygies | (8\to5) | 3 | 5 | 2 |
| graph cycles to the minimal Koszul coordinate | (8\to1) | 0 | 8 | 1 |

Thus squares and pentagons generate every graph cycle but map to zero in the
sole minimal polynomial Koszul direction.  This is a finite comparison-gap
theorem for one labelled and oriented presentation; it is not a statement
about the linear strand of the Plücker ideal or its Betti numbers.

At ((n=5,6,7)), two generic evaluation variants give the same bounded
tetrahedral-boundary coefficient pattern, and graph cycles surject onto the
saturated constant-relation lattice while still missing every displayed
minimal-generator direction.  With an insertion site included as data, each
((n))-gon associahedron maps cellularly onto the chosen-ear facet of the
((n+1))-gon associahedron, and all flip defects are preserved up to a
triangulation-independent ear term.  These 72 checked maps stop at
((5\to6\to7)); they do not prove an all-((n)) family theorem.

Finally, all fifteen complex retain-four maps from the fixed six-point chart
to (M_{0,4}) are explicit, and one real associahedral chamber has the stated
45-face poset.  No Work-55 potential factors through any one selected cross
ratio in the declared ((a=u,b=v)) trial: all 210 Jacobian screens have a
nonzero minor.  A single contractible real chamber also cannot witness the
nontrivial global Work-65 monodromy.  These obstructions leave open a
differently structured pullback over the full complex forgetful map.

The Audit-4 integral local-gap construction does not identify any of these
historical modules with a geometric patch module.  In particular, no encoder
maps the labelled cellular occurrence module to
(`Gap_(b,I)`), and neither the (P_{AC}) nor (G_{\mathrm{total}}) finite
occurrence cut has an object-and-generator map to the hexagon/Koszul complex.
The ranks ((8,3,0)) therefore remain a theorem about the original labelled
comparison only.

One adjacent-polygon rescue survives after its choices are kept explicit.
For a rooted pentagon with marked edge and a chosen insertion site, the map to
the corresponding fixed-diagonal hexagon facet has degreewise ranks
((5,5,1)); its cellular square, potential shift, and defect-naturality square
all commute.  Changing the root changes the rooted word, and changing the
site changes the diagonal and relabelling.  Hence this is a chosen-root/site
map, not an unchosen family and not a map to the integral local gap.

---

### 15.5 Realization complexity

Point-incidence realizability can be dramatically harder than polynomial normalization. Von Staudt gadgets allow arbitrary polynomial constraints to be embedded into realization problems, and real matroid representability is known to have (\exists\mathbb R)-complete formulations. ([DMTCS][8])

Thus there are at least three different computational problems:

1. compute (\Phi(K));
2. decide whether two (\Phi)-values are equal;
3. decide whether a prescribed incidence realization exists.

The first two are ordinary symbolic algebra. The third may inherit the full complexity of real algebraic feasibility.

---

## 16. Configuration spaces and braid groups

Suppose the projective or affine points used to realize the labels are allowed to move continuously while forbidden coincidences and incidences are avoided.

For (n) unordered distinct points in the plane, the fundamental group of the configuration space is the braid group (B_n). The corresponding ordered configuration space gives the pure braid group. This configuration-space interpretation is classical. ([Nick Salter][9])

Let (\mathcal R_K) be a realization space of a given arithmetic incidence structure. Then:

[
\pi_0(\mathcal R_K)
]

records disconnected realization families, while

[
\pi_1(\mathcal R_K)
]

records loops of realizations, including possible braiding.

If the evaluation data vary in a local system, one can seek a monodromy representation

[
\pi_1(\mathcal R_K)
\longrightarrow
\operatorname{Aut}(Z(K)).
\tag{26}
]

Two complexes may therefore encode the same polynomial while having different realization-space topology or monodromy.

---

### 16.1 Colored braid action groupoids

The exponent vector of a monomial fixes color multiplicities but not an order
of its colored strands.  For a positive multiplicity vector
(
\alpha=(\alpha_c)_c
) of total arity (n), let (O_\alpha) be the set of color words with that
content.  The fixed-arity braid action gives the transitive action groupoid

[
O_\alpha // B_n.
]

For the block-ordered base word, the isotropy group is the inverse image of
the Young subgroup.  Thus, with (P_n) the pure braid group,

[
B_\alpha=\pi^{-1}\!\left(\prod_c S_{\alpha_c}\right),
\qquad
1\longrightarrow P_n\longrightarrow B_\alpha
\longrightarrow\prod_cS_{\alpha_c}\longrightarrow1.
\tag{26a}
]

This classifies the stabilizer for every finite multiplicity vector: it is
(B_n) in the monochromatic case, (P_n) when all colors are distinct, and the
displayed intermediate preimage otherwise.  The proof uses adjacent
transposition lifts in a fixed (B_n); no strand is deleted or merged.

A signed face can consequently be refined from the scalar monomial
to a colored-groupoid term

[
\epsilon_F[\beta_F]X^{\alpha_F}.
]

Coefficientwise forgetting of the braid arrow recovers (\Phi) exactly.  It
is linear, and it is multiplicative for the separate external block tensor;
it is not claimed to be multiplicative for internal groupoid composition.
This refinement is genuinely finer: on the color word ((x,x,y)), the identity
and the pure braid (\sigma_1^2) both forget to (x^2y), while their labeled pure
linking vectors are respectively ((0,0,0)) and ((1,0,0)).  The separator is
based and component-labeled; forgetting those labels requires the usual
additional quotient.

---

## 17. Knot theory and Reidemeister moves

### 17.1 An abstract complex has no knot type

A polyhedral complex does not acquire knot-theoretic information merely from its incidence structure. One must specify an embedded (1)-dimensional object, such as:

* the dual graph of the cell decomposition;
* strands connecting repeated occurrences of a variable;
* defect lines through the (3)-cells;
* the Levi graph of a point-face incidence structure;
* an explicit arithmetic circuit embedded in the carrier.

Let

[
\iota:G\hookrightarrow |K|
\quad\text{or}\quad
\iota:G\hookrightarrow\mathbb R^3
]

be such an embedding.

A generic plane projection of (G) produces crossings. Knot or tangle invariance then requires relations corresponding to the Reidemeister moves.

---

### 17.2 Crossing operators

Let (R) denote the operator assigned to a positive crossing.

Schematically:

[
\text{Reidemeister II:}\qquad
R^{-1}R=I,
\tag{27}
]

[
\text{Reidemeister III:}\qquad
R_{12}R_{23}R_{12}
==================

R_{23}R_{12}R_{23}.
\tag{28}
]

Equation (28) is the Yang–Baxter equation.

Reidemeister I requires a compatible twist or framing operator.

Consequently, (\sigma_i^2\neq1) in the braid group distinguishes genuine
braiding from its symmetric-group quotient; it is not a failure of
Reidemeister I.  Braid words also have a fixed arity.  Deleting or merging a
strand generator-by-generator does not in general define a homomorphism
(B_n\to B_{n-1}); the Yang--Baxter relation already gives a counterexample.
Arity-changing copy, merge, unit, and deletion operations must instead be
typed nodes in a braided PROP/PROB, with braid naturality equations.

#### Fixed-arity Alexander specialization

One exact link specialization is already available without constructing a
ribbon category.  For a fixed-arity braid (\beta\in B_n), (n\ge2), let
(\overline B_{\mathrm{red}}(\beta)) be its reduced Burau matrix and set

[
\widehat\Delta_\beta(t)
=
\frac{1-t}{1-t^n}
\det\!\left(I-\overline B_{\mathrm{red}}(\beta)\right).
\tag{28a}
]

After normalization only by Laurent units (\pm t^k), exact computation gives
the unknot from (\sigma_1\in B_2), the trefoil polynomial
(t^2-t+1) from (\sigma_1^3), and the unknot from either
(\sigma_1\sigma_2) or (\sigma_2\sigma_1) in (B_3).  Split braid closures
remain zero.  Artin relations, conjugation, and five examples under each sign
of Markov stabilization have been checked exactly.  This is a convention-fixed
finite verification of the displayed specialization, not a classification of
colored links.  Writhe supplies a useful negative control: it changes by
(+1) or (-1) under the two Markov stabilizations and hence is not an unframed
oriented-link invariant.

---

### 17.3 Why the original scalar semantics is knot-blind

In the original theory, all labels lie in a commutative ring and crossing two scalar strands merely exchanges their order:

[
ab=ba.
]

Thus the crossing has no nontrivial effect on (\Phi). Knotting cannot be detected by the commutative boundary polynomial alone.

To obtain knot-sensitive data, one may replace the scalar labels by:

* objects in a non-symmetric braided category;
* modules carrying an (R)-matrix;
* elements of a noncommutative or (q)-commutative algebra;
* representations of a ribbon Hopf algebra.

For example, a crossing may impose

[
ab=q_{ab},ba.
]

The commutative theory is recovered when all (q_{ab}=1).

---

### 17.4 A noncommutative face variant

For an oriented, based polygonal face with cyclically ordered vertices

[
(v_1,\ldots,v_n),
]

one may define

[
m_{\mathrm{nc}}(F)
==================

\ell(v_1)\ell(v_2)\cdots\ell(v_n)
]

in the free associative algebra

[
\mathbb Z\langle X\rangle.
]

If no basepoint is chosen, the result may instead be regarded as a cyclic word or evaluated through a trace.

This variant retains order around the face and therefore gives braidings and crossings something nontrivial on which to act.

---

### 17.5 Skein extensions

A crossing may be assigned a local resolution rule

[
Z(\text{crossing})
==================

\alpha,Z(\text{first smoothing})
+
\beta,Z(\text{second smoothing}).
\tag{29}
]

The Reidemeister conditions become polynomial equations in:

* (\alpha);
* (\beta);
* the value of a closed loop;
* the twist factor.

This turns the theory into a state sum over all crossing resolutions.

---

### 17.6 An arithmetic categorification

A possible categorification would assign a chain complex

[
\mathsf C(K)
]

to an arithmetic complex or embedded arithmetic diagram, with

[
\chi_q(\mathsf C(K))=\Phi(K)
]

or a specialization of (\Phi(K)).

A proposed construction is:

1. choose binary resolutions for crossings, distributive expansions, or ambiguous triangulations;
2. form the cube of all resolutions;
3. attach a module generated by the monomial states to every vertex of the cube;
4. define differentials using elementary local transitions;
5. choose signs so that each square anticommutes and (d^2=0);
6. prove that allowed geometric moves induce chain-homotopy equivalences.

Khovanov’s construction is the main precedent: it assigns a bigraded cohomology theory to links whose graded Euler characteristic recovers the Jones polynomial and whose invariance is proved through Reidemeister moves. ([arXiv][10])

An arithmetic version could distinguish complexes with the same (\Phi) but different resolution or factorization structures.

A graded table with zero differential and Euler characteristic (\Phi) is only
presentation data.  Opposite-sign generators can be introduced or cancelled
without preserving its homology.  Calling such a table a move-invariant
categorification requires explicit chain maps and homotopies for the chosen
generating moves; those maps are an additional theorem, not a consequence of
the Euler characteristic identity.

### 17.7 The minimal coefficientwise cancellation complex

One exact repair is available for the smallest explicitly named move family.
For a monomial degree (q), let (P_q) and (N_q) count the even- and odd-parity
generators of the historical table, and put (r_q=\min(P_q,N_q)).  Define

[
C_1(q)=\mathbb Z^{N_q}
\xrightarrow{\operatorname{diag}(I_{r_q},0)}
C_0(q)=\mathbb Z^{P_q}.
]

The direct sum over (q) has

[
\chi_q=P_q-N_q=[X^q]\Phi,
]

[
H_0(q)=\mathbb Z^{\max(P_q-N_q,0)},
\qquad
H_1(q)=\mathbb Z^{\max(N_q-P_q,0)}.
\tag{29a}
]

Adding one opposite-sign pair is literally stabilization by the contractible
block (\mathbb Z\xrightarrow{1}\mathbb Z).  Integral inclusion (i),
projection (p), and homotopy (h) satisfy

[
pi=\operatorname{id},
\qquad
dh+hd=\operatorname{id}-ip.
]

Degree-preserving basis reorderings are explicit chain isomorphisms obtained
by conjugating each differential.  Consequently pair insertion/removal and
such reorderings preserve the complex up to displayed chain homotopy.

This minimal complex factors through the coefficients of (\Phi), so it cannot
also distinguish equal-(\Phi) presentations.  It supplies no chain maps for
arbitrary face rewrites, braids, or Pachner moves.  A geometric refinement
would require an additional filtration or differential and a separately
certified generating move relation.

---

## 18. Ribbon categories and categorical arithmetic

### 18.1 A category of arithmetic complexes

Define a category

[
\mathsf{APoly}
]

whose:

* objects are labeled boundary interfaces;
* morphisms are decorated polyhedral complexes between interfaces;
* composition is gluing;
* monoidal product is disjoint union.

Because arbitrary gluing changes the unsigned value by equation (10), one may either:

* restrict composition to zero ports;
* use the signed relative invariant (\Psi);
* retain complete boundary states rather than a single scalar.

An evaluation theory is then a monoidal functor

[
Z:\mathsf{APoly}\longrightarrow\mathcal C
]

into an additive symmetric, braided, or ribbon monoidal category (\mathcal C).

A local rule is valid when its two patches have the same image under (Z).

---

### 18.2 An internal arithmetic object

Let (A\in\mathcal C) represent scalar values. Introduce morphisms

[
m_+:A\otimes A\longrightarrow A,
\qquad
\eta_0:\mathbf1\longrightarrow A,
]

[
m_\times:A\otimes A\longrightarrow A,
\qquad
\eta_1:\mathbf1\longrightarrow A,
]

and

[
S:A\longrightarrow A
]

for addition, zero, multiplication, one, and negation.

Associativity and unit laws become commutative diagrams in (\mathcal C). If the operations are commutative, the braiding appears in the commutativity equations.

---

### 18.3 Repeated variables require copying

The expression

[
ab+ac
]

uses (a) twice. In the vertex-label formalism this duplication is implicit: two different vertices are simply given the same label.

In a general monoidal category, however, there is no canonical operation that copies an arbitrary object. One must specify

[
\Delta:A\longrightarrow A\otimes A
]

and usually a deletion map

[
\epsilon:A\longrightarrow\mathbf1.
]

Thus repeated labels hide a major structural assumption:

[
\boxed{
\text{Variable reuse implicitly assumes a chosen copying operation.}
}
]

Hypergraph categories make this explicit by equipping each object with a special commutative Frobenius structure. Such structures support graphical copy, merge, create, and delete operations and admit strong connected-diagram normal forms. ([arXiv][11])

---

### 18.4 Distributivity as a categorical equation

On input

[
a\otimes b\otimes c,
]

the left side of distributivity is represented by

[
m_\times\circ
(\operatorname{id}\otimes m_+).
]

The expanded right side first copies (a), reorders the factors using the braiding, performs two multiplications, and adds the results:

[
\boxed{
m_\times\circ
(\operatorname{id}\otimes m_+)
==============================

m_+\circ
(m_\times\otimes m_\times)
\circ
(\operatorname{id}\otimes c_{A,A}\otimes\operatorname{id})
\circ
(\Delta\otimes\operatorname{id}\otimes\operatorname{id}).
}
\tag{30}
]

This is the precise categorical form of

[
a(b+c)=ab+ac.
]

It also explains why distributivity cannot even be stated correctly in a generic linear monoidal category without addressing copying.

---

### 18.5 Negation and zero

An antipode-like cancellation equation is

[
m_+\circ
(\operatorname{id}\otimes S)
\circ\Delta
===========

\eta_0\circ\epsilon.
\tag{31}
]

It expresses

[
a+(-a)=0.
]

Multiplicative annihilation by zero becomes

[
m_\times\circ
(\eta_0\otimes\operatorname{id})
================================

\eta_0\circ\epsilon,
\tag{32}
]

and the multiplicative unit law is

[
m_\times\circ
(\eta_1\otimes\operatorname{id})
================================

\operatorname{id}.
\tag{33}
]

The strategic (0), (1), and (-1) vertices in the original encoding are decategorified versions of these unit, counit, annihilation, and inverse equations.

---

### 18.6 Ribbon structure

A ribbon category supplies:

* a braiding
  [
  c_{A,B}:A\otimes B\to B\otimes A;
  ]
* dual objects, represented by cups and caps;
* a twist
  [
  \theta_A:A\to A;
  ]
* a graphical calculus for framed ribbons and tangles.

Braided tensor categories provide the algebraic setting for braid relations, while tortile or ribbon categories incorporate twists and duality. The free ribbon category on one object is modeled by framed oriented tangles, and Reshetikhin–Turaev constructions use ribbon-category data to define invariants of embedded ribbon graphs. ([Macquarie University][12])

Thus:

* Reidemeister II corresponds to invertibility of the braiding;
* Reidemeister III corresponds to braided coherence or Yang–Baxter;
* framed Reidemeister I is controlled by the twist.

---

### 18.7 Rig or bimonoidal categories

There is another categorical model in which addition and multiplication are not two operations on one object but two monoidal products:

[
\oplus
\qquad\text{and}\qquad
\otimes.
]

A bimonoidal or rig category includes distributivity isomorphisms between them. Sheet-diagram calculi have been developed precisely for these two interacting monoidal structures. ([arXiv][13])

This may be a better syntax for polynomial expressions:

* (\oplus) represents formal addition;
* (\otimes) represents multiplication;
* distributivity is categorical coherence;
* a separate copying structure handles repeated variables.

### 18.8 An executed typed arithmetic fragment

The required arity changes can be represented without projecting braid words
between different groups.  Take the natural numbers as wire objects and use
typed generators

[
\mu_+,\mu_\times:2\to1,
\qquad
\Delta:1\to2,
\qquad
\epsilon:1\to0,
\qquad
S:1\to1,
\qquad
c^{\pm1}:2\to2,
\qquad
\theta:1\to1.
]

Tensor adds arities and composition requires an exactly matching interface.
Fixed-arity braid diagrams are compared by Garside normal form.  A separate
cartesian evaluator lands in the polynomial-map target

[
\operatorname{Hom}(n,m)=\mathbb Z[x_0,\ldots,x_{n-1}]^m
]

and interprets the generators as addition, multiplication, copying, deletion,
negation, exchange, and the identity twist.  Under this evaluator the
implemented ring/copy equations hold, while the braid equations remain
imposed in their fixed-arity quotient.

There are no nullary (0\to1) constant generators in this syntax.  Hence its
kernel quotient is only the generated nonunital polynomial image, not the
whole Lawvere theory of unital commutative rings.  The displayed target is a
known scalar semantics, not a universality or surjectivity theorem.

For example, distributivity is the complete typed path

[
3\xrightarrow{\Delta\otimes1\otimes1}4
\xrightarrow{1\otimes c\otimes1}4
\xrightarrow{\mu_\times\otimes\mu_\times}2
\xrightarrow{\mu_+}1,
]

equal in the cartesian quotient to
(3\xrightarrow{1\otimes\mu_+}2\xrightarrow{\mu_\times}1).
No generator is silently deleted during that comparison.  This establishes a
type-safe signature and the declared semantic quotients; it does not establish
a complete PROP word problem, special Frobenius or ribbon coherence, or a
universal categorical characterization.

---

## 19. Tensor-network interpretation

### 19.1 The incidence formula

Let (B_{Fx}) count the number of vertices on face (F) carrying variable (x). Let

[
\sigma_F=
\begin{cases}
0,&F\text{ contains a }0\text{-vertex},\
(-1)^{n_{-1}(F)},&\text{otherwise}.
\end{cases}
]

Then

[
\boxed{
\Phi(K)
=======

\sum_F
\sigma_F
\prod_{x\in X}x^{B_{Fx}}.
}
\tag{34}
]

This is a sparse factor-hypergraph expression:

* variable nodes carry the values (x);
* face nodes multiply incident values;
* a final node sums the face outputs.

The bipartite point-face incidence graph is therefore a canonical tensor-network skeleton.

---

### 19.2 Tensor-network moves

Several transformations preserve the contracted value.

#### Reassociation

The order in which a tensor network is contracted can change without changing the final scalar.

#### Gauge transformations

On an internal bond, insert

[
GG^{-1}.
]

Absorb (G) into one adjacent tensor and (G^{-1}) into the other. The local tensors change, but the global contraction does not.

#### Exact factorization

A high-valence tensor may be factored into several smaller tensors, or a subnetwork may be contracted into a macro-tensor.

#### Copy tensors

Repeated variables can be represented explicitly by diagonal tensors such as

[
\Delta_{ijk}
============

\begin{cases}
1,&i=j=k,\
0,&\text{otherwise}.
\end{cases}
]

This is the finite-dimensional tensor form of a Frobenius copy operation.

#### Yang–Baxter and (F)-moves

Special tensors may satisfy local identities corresponding to:

* Reidemeister III;
* braid relations;
* fusion (F)-moves;
* pentagon equations;
* star–triangle transformations.

These generate equivalences that need not arise from ordinary subdivision of the carrier.

---

### 19.3 Factorized and expanded networks

The network for

[
a(b+c)
]

contains:

* one (a)-input;
* one addition node;
* one multiplication node.

The network for

[
ab+ac
]

contains:

* a copy node for (a);
* two multiplication nodes;
* one addition node.

The networks are equal only when equation (30) is imposed. In a generic monoidal category, they may represent genuinely different morphisms.

Tensor networks therefore retain factorization information that the scalar face polynomial erases.

---

### 19.4 Complexity invariants

For a polynomial (p), one may minimize over all networks (N) satisfying (Z(N)=p):

[
\operatorname{width}(p)
=======================

\min_{Z(N)=p}
{\text{contraction width of }N},
]

or minimize:

* tensor rank;
* bond dimension;
* treewidth;
* number of multiplication tensors;
* number of copy tensors;
* maximum tensor valence;
* total arithmetic-circuit size.

These are invariants of efficient representation, not merely of polynomial equality.

### 19.5 Flat output, shared syntax, and the PIT boundary

The positive family

[
p_n=\prod_{i=1}^n(1+x_i)
]

separates the unchanged flat semantic-face syntax from a shared arithmetic
DAG.  The displayed circuit has (3n) reachable records and (2n-1) operations
for (n>0), whereas every flat macroball with the same positive polynomial has
at least (2^n) active semantic faces.  For every fixed natural (C,d), the
exponential count eventually exceeds (C(3n)^d).  Thus no encoder commuting
with evaluation has polynomial active-face output in the unchanged flat
syntax for this family.

This is not a general arithmetic-circuit lower bound, operation minimality,
an extension-complexity theorem, or a geometric move-distance bound.  The
recursive Balas/Minkowski formulation and circuit operations use different
size conventions, and a naive shared projection already loses vertices in
the retained fanout control.

There is nevertheless an exact, non-size-preserving forgetful map

```text
CircuitMacroball
  -> charged unit occurrences
  -> Work80.G
  -> ordinary Macroball.
```

Its evaluator and raw-occurrence squares commute.  For the (p_3) control,
nine reachable records and five operations expand to eight active faces.
This comparison does not identify circuit size, proof-DAG size, extended-
formulation size, or geometric path length.

Circuit PIT is linearly interreducible with equality in the scalar evaluator
kernel.  A transfer to succinct geometric connectivity remains conditional
on six separate premises: a typed polynomial-size succinct encoding,
evaluator commutation, sound circuit moves, sound geometric lifts,
target-kernel completeness, and polynomially bounded, polynomially verifiable
path certificates.  The present construction supplies no complete set of
those premises and therefore no unconditional PIT reduction, hardness result,
or PIT algorithm.

---

## 20. The signed lattice-measure and Newton-polytope viewpoints

### 20.1 A signed atomic measure

The signature (c_K) can be viewed as a signed atomic measure on the exponent lattice:

[
c_K
===

\sum_F\varepsilon_F,\delta_{\alpha_F}.
]

Then:

* addition of complexes is addition of measures;
* negation changes the sign of the measure;
* multiplication is convolution of measures;
* (\Phi(K)) is the multivariate generating function of the measure.

This is the exact algebraic core of the encoding.

---

### 20.2 Newton polytopes

Define

[
\operatorname{supp}(K)
======================

{\alpha:c_K(\alpha)\neq0}
]

and

[
\operatorname{Newt}(K)
======================

\operatorname{conv}\bigl(\operatorname{supp}(K)\bigr).
]

For nonzero polynomials,

[
\boxed{
\operatorname{Newt}(K\otimes L)
===============================

\operatorname{Newt}(K)
+
\operatorname{Newt}(L),
}
\tag{35}
]

where the right side is Minkowski sum.

For addition,

[
\operatorname{Newt}(K\oplus L)
\subseteq
\operatorname{conv}
\bigl(
\operatorname{Newt}(K)\cup
\operatorname{Newt}(L)
\bigr),
\tag{36}
]

with strict containment possible because of coefficient cancellation.

Consequences include:

* a nontrivial polynomial factorization forces a Minkowski decomposition of its Newton polytope;
* Minkowski indecomposability can obstruct certain factorizations;
* geometric properties of exponent vectors can provide lower bounds on circuit or face structure;
* tropicalization replaces multiplication of monomials by addition of exponent vectors and addition by a minimum or maximum operation.

This gives a direct bridge from the polyhedral carrier to a second, algebraic polytope attached to its polynomial.

---

### 20.3 Signed-signature toric fibers

Choose a finite list of oriented candidate faces and put their signed monomial
signatures into the columns of an integer matrix (B_\ell).  Nonnegative
integer presentations with a fixed signature (b) form the toric fiber

[
\{u\in\mathbb N^N:B_\ell u=b\}.
]

When every column has a single entry (+1) or (-1), the primitive conformal
kernel moves are exactly support-two swaps: (e_i-e_j) between columns of the
same sign and row, and (e_i+e_j) between opposite signs in one row.  These are
the Graver basis up to sign.  A smaller Markov basis is obtained from spanning
trees inside the signed row classes.

For all positive triangles of the labeled hexagon ([1,a,b,1,1,1]),
(B_\ell) has shape (4\times20), rank (4), and kernel rank (16).  The fiber of
the signature (1,1,1,1) has (576) algebraic points, connected by a 16-move
Markov basis, but only two points are actual polygon triangulations.  Their
difference decomposes into four Graver swaps, and every proper intermediate
is non-geometric.  Thus toric-fiber connectivity is an algebraic
classification tool, not a realization theorem.

### 20.4 Typed potentials and the detector sieve

Five proposed geometric path potentials were tested against the frozen
presentation.  Torsion/gap coordinates have no natural global endpoint map;
face-isolation depth has no schema-uniform marking; zero-port distance is
constructor-relative; and Newton/support statistics are functions of the
conserved scalar value and hence have step constant zero.  Only carrier
tetrahedron count produced the nontrivial uniform bounded-change theorem of
Section 12.3.

The bounded detector campaign completed all fifteen preregistered units.  Its
six-way disposition histogram is compactly `2/5/1/1/3/3` in the displayed
order:

```text
proved map / computed map / finite evidence / conditional bridge /
exact obstruction / rejected type mismatch
     2     /      5       /       1         /          1         /
     3     /              3.
```

Exactly seven units constructed typed diagnostic maps:
`assoc-1`, `assoc-2`, `share-1`, `fi-1`, `mono-1`, `kz-1`, and
`matroid-2`.  The sole new detector affecting the central vocabulary is
`matroid-2`.  There are zero theorem/ledger promotions, zero prior-verdict
updates, no reopened earlier Work, and no discharge of the geometric-kernel
hypothesis.

The unsuccessful units retain exact reusable boundaries.  The admitted
Work-72 filler kills the tested primitive ground Squier class; realization
and hypergeometric local systems lack generator naturality into
(M_{\mathrm{total}}); the spatial lane lacks its attaching object; there is
no degree-preserving presentation-to-Hochschild cochain map and the displayed
(HH^3) obstruction class is zero; and the original matroid-rigidity encoder
remains ill-typed.  These are scoped obstructions or type mismatches, not
universal no-go theorems for modified constructions.

For each semantic face (f), the successful detector assigns the represented
column

[
c(f)=(1,\#\{\text{ONE-labelled vertices incident to }f\}).
]

This multiset factors through the full Work-87 oriented face-label profile.
Every vertical occurrence fixes it literally and every structural occurrence
transports it by a total label- and face-preserving isomorphism.  For the
decisive endpoints, the matrices are

```text
K0:             G(empty):
[1 1 1 1]       [1 1 1 1]
[0 0 0 0]       [2 2 1 1]
rank_Q = 1       rank_Q = 2.
```

This is a compact shadow of the already established profile separator.  It
is not the Work-77 Hodge/rigidity construction, a classification of
represented matroids, or a new proof of kernel incompleteness.

---

## 21. Discrete Morse theory

### 21.1 Ordinary Morse reduction is not automatically semantic

Discrete Morse theory reduces a cell complex to a homotopy-equivalent complex with fewer cells by means of acyclic matchings. ([ScienceDirect][14])

A Morse cancellation preserves the homotopy type of the carrier, but it need not preserve the face polynomial. Removing or merging an active boundary face can change (\Phi).

Two safe approaches are available.

---

### 21.2 Relative Morse reduction

Freeze all active semantic boundary faces and apply a Morse matching only to:

* interior cells;
* zero-valued boundary scaffolding;
* auxiliary structures known to cancel locally;
* subdivisions inside a fixed macroface.

Then (\Phi) is visibly unchanged.

This is the simplest approach when the main objective is to remove unnecessary (0)-scaffolding.

---

### 21.3 Algebraic Morse transfer

Let

[
S=\partial K,
]

let

[
\mu\in C^2(S;R)
]

be the arithmetic cochain, and let

[
z\in C_2(S;R)
]

be the fundamental cycle. Then

[
\Phi(K)=\langle\mu,z\rangle.
]

Suppose a Morse matching gives a smaller chain complex (M_*(S)) and chain maps

[
C_*(S)
\underset{i}{\stackrel{p}{\rightleftarrows}}
M_*(S)
]

with

[
pi=\operatorname{id},
\qquad
ip\simeq\operatorname{id}.
]

Transfer the cycle and cochain by

[
z_M=p(z),
\qquad
\mu_M=i^*(\mu)=\mu\circ i.
]

Then

[
\boxed{
\langle\mu_M,z_M\rangle
=======================

\langle\mu,z\rangle.
}
\tag{37}
]

Indeed, if

[
ip-\operatorname{id}=dh+hd,
]

then for a cycle (z),

[
ip(z)-z=dh(z),
]

and a cocycle (\mu) vanishes on this boundary.

Algebraic Morse theory generalizes this contraction principle to chain complexes of modules and constructs smaller chain-homotopy-equivalent complexes. ([School of Mathematics][15])

---

### 21.4 Consequence of transfer

After Morse reduction, a surviving critical (2)-cell may carry an arbitrary polynomial weight

[
\mu_M(F)\in R,
]

not necessarily the product of its remaining vertex labels.

Thus semantic Morse reduction naturally leads from:

[
\text{vertex-product complexes}
]

to

[
\text{polynomially weighted cell complexes}.
]

To return to the original syntax, re-realize each polynomial critical weight using monomial pyramids.

---

### 21.5 Morse theory on the rewrite complex

Discrete Morse theory may also be applied to the higher rewrite complex rather than to one term carrier.

Then:

[
\begin{array}{ccl}
\text{critical }0\text{-cells}
&=&
\text{essential normal forms},\
\text{critical }1\text{-cells}
&=&
\text{independent rewrite loops or ambiguities},\
\text{critical }2\text{-cells}
&=&
\text{essential coherence relations},\
\text{higher critical cells}
&=&
\text{higher syzygies among rules}.
\end{array}
]

A critical loop may signal:

* a missing confluence relation;
* a genuine braid-group action;
* nontrivial monodromy of a realization space;
* an unavoidable ambiguity in simplification.

---

## 22. A unified hierarchy

The different theories address different layers of the construction.

| Layer | Main object | Natural equivalence | What it detects |
|---|---|---|---|
| Carrier topology | Polyhedral or simplicial space (K) | homotopy or PL equivalence | holes, manifold type, local links and (\pi_1) |
| Arithmetic semantics | signed monomial signature (c_K) | equality in (\mathbb Z[X]) | the scalar polynomial value |
| Occurrence semantics | ordered signed monomial occurrences | adjacent swaps and opposite-pair birth/death | the exact coefficient normal form before geometric lifting |
| Certified geometric syntax | arithmetic macroballs with replayable carriers | paths in the declared (M_{\mathrm{total}}) | components inside one scalar fibre and frozen-presentation obstructions |
| Defect algebra | rule ideal (I_{\mathcal R}) and quotient (A_{\mathcal R}) | equality modulo supplied defects | universal scalar specializations, components and infinitesimal structure when computed |
| Toric semantics | signature matrix and nonnegative fiber | Markov/Graver connectivity | algebraic presentations of one signature and geometric-lift obstructions |
| Decorated topology | ((\partial K,[\mu_K])) | homotopy preserving the cohomology class | topology together with the arithmetic class |
| Incidence geometry | represented matroid and realization space | projective or oriented-matroid equivalence | dependencies, reciprocal equations and realization monodromy |
| Circuit syntax | operation graph | semiring or ring rewrites | factorization and variable reuse |
| Colored wiring | action groupoid (O_\alpha//B_n) | fixed-arity Garside equality | isotropy, pure linking and braid information lost by (\Phi) |
| Typed scalar semantics | arity-typed diagrams and polynomial-map evaluator | declared braid and evaluator-kernel quotients | safe arity change and displayed ring/copy identities |
| State-sum semantics | spherical tensors or branched cocycles | gauge plus Pachner identities | closed-manifold partition functions |
| Rewrite homotopy | genuine polygraphic complex | paths, 2-cells and higher homotopies | proofs, nonabelian invariants and coherence obstructions |
| Categorified semantics | chain or filtered complex | explicit chain homotopy for named moves | coefficient homology and, in future refinements, presentation geometry |

The main lesson is that these equivalences should not be conflated.

Across the algebraic rows there is a recurring classification passage

[
\boxed{
\text{presentation}
\longrightarrow
\text{defect or toric ideal}
\longrightarrow
\text{quotient scheme or groupoid}
\longrightarrow
\text{local rings, syzygies, or induced invariants}.
}
]

Each arrow requires its own evidence.  A computed support is not a local
scheme, algebraic fiber connectivity is not geometric connectivity, and a
coordinate gauge slice is not the quotient until its residual action is
accounted for.

In particular:

[
\boxed{
\text{same polynomial}
\not\Rightarrow
\text{same geometry},
}
]

[
\boxed{
\text{same geometry}
\not\Rightarrow
\text{same polynomial},
}
]

and

[
\boxed{
\text{same polynomial}
\not\Rightarrow
\text{same factorization, knotting, or proof structure}.
}
]

For the exact certified macroball class and frozen presentation, semantic
soundness descends to a set-level map

```text
GBall  --Phi-->  im(Phi)
  | q             ^
  v               | barPhi
pi0(M_total) ------+
```

The map (\bar\Phi([B])=\Phi(B)) is well defined and surjective onto its
chosen image, but it is not injective: the distinct component classes of
(K_0) and (G(\varnothing)) both map to zero.  This direct all-finite-path
counterexample concerns the exact (M_{\mathrm{total}}), not every finite
local presentation.

The scalar `UAPoly` quotient is different.  Its relation is evaluator equality
itself, so its induced map to polynomial maps is an equivalence by
construction.  That scalar result supplies no reflection from equal values to
geometric paths.  Conversely, component noninjectivity supplies no statement
about identities among parallel proof paths.  The geometric double-
coherence, globular-coherence, and finite-derivation-type dispositions remain
the three independent `OPEN` rows of Section 14.4.

---

## 23. A practical development sequence

A manageable research program can proceed in stages.

### Stage I — Scalar face theory

Implement:

* the signed monomial signature;
* polynomial evaluation;
* standard monomial realizations;
* zero-port gluing;
* convolution multiplication;
* expanded normal forms;
* automatic verification of local conservation laws.

This stage is fully algebraic and should be comparatively straightforward.

### Stage II — Geometric rewrite theory

Enumerate bounded-size local patches and search for:

* zero moves;
* unit insertion and deletion;
* cancellation moves;
* face fusion and splitting;
* circuit-supported flips;
* ball-preserving normalizations.

Construct the rewrite graph and study connectedness of each polynomial fiber.

### Stage III — Circuit and hypergraph syntax

Introduce explicit:

* addition and multiplication nodes;
* copy and delete nodes;
* input and output interfaces;
* distributive and Frobenius rewrites.

This stage distinguishes compact factorizations from expanded boundary states. Hypergraph-category rewriting offers an established formal language for this kind of diagrammatic rewriting. ([arXiv][16])

### Stage IV — Incidence realizations

Replace formal labels by projective points and study:

* von Staudt arithmetic gadgets;
* incidence ideals;
* oriented-matroid circuits;
* realization spaces;
* geometric monodromy.

### Stage V — Braided and ribbon refinements

Embed the circuit or incidence graph, assign nontrivial crossings, and impose:

* Yang–Baxter equations;
* twists;
* duality;
* skein relations;
* ribbon-category coherence.

### Stage VI — Homological and state-sum refinements

Construct:

* categorified invariants;
* decorated Morse reductions;
* Pachner-invariant local weight systems;
* higher rewrite complexes;
* coherence and syzygy calculations.

### Audit-4 branch reached

The return campaign has now executed the geometric stage on one exact typed
presentation.  It supplies two-level semantic macroballs and replayable
carrier certificates, a conditional relative carrier reduction inside each
fixed semantic fibre, a complete occurrence normalizer, and an exact finite
semantic-schema census.  The frozen lift audit selected no horizontal
generator, so the resulting (M_{\mathrm{total}}=M_v) is incomplete on the
certified class.  Proof-producing paths and invariant obstructions are
available on their declared domains, while total path bounds and all six
global coherence/FDT properties retain their exact `OPEN` exits.

The next stage must version the move presentation rather than mutate the
reviewed one.  In a declared finite candidate universe, it should classify
the smallest additional horizontal generator---or the weakest explicit
relaxation of the frozen locality convention---which reconnects (K_0) and
(G(\varnothing)) while preserving (\Phi) and certified-carrier soundness.
Minimality must be proved in that universe.  The new version must then reopen
and review the semantic presentation, lift, reduction, falsifier, and kernel
classification stages corresponding to Works 84--88 before rerunning the
path compiler, coherence obligations, and component map corresponding to
Works 89, 94, and 97.

---

## 24. Selected foundational connections

The main external mathematical precedents are:

* von Staudt functional arrangements for encoding polynomial arithmetic by point-line incidence; ([arXiv][4])
* Pachner moves for relating PL triangulations; ([ScienceDirect][1])
* geometric bistellar flips and secondary-polytope structures; ([arXiv][6])
* the Orlik–Solomon algebra for incidence-dependent cohomology; ([EuDML][7])
* configuration-space interpretations of braid groups; ([Nick Salter][9])
* braided and ribbon tensor categories and ribbon-graph invariants; ([Macquarie University][12])
* Turaev–Viro and Barrett–Westbury state-sum invariants; ([PDMI][2])
* Khovanov’s categorification of a polynomial link invariant; ([arXiv][10])
* Forman’s discrete Morse theory and Sköldberg’s algebraic Morse theory; ([ScienceDirect][14])
* hypergraph categories and rewriting modulo Frobenius structure; ([arXiv][11])
* higher-dimensional rewriting and identities among relations. ([arXiv][3])

Audit 4 uses the relevant external theorems only through source-scoped
adapters:

| source | permitted use | retained boundary |
|---|---|---|
| Casali | qualitative relative bistellar connectivity | finite PL manifolds whose triangulations agree on the boundary; no decorated path or effective bound |
| Pachner | ambient PL move and shelling theory | PL-homeomorphism and source move hypotheses, not semantic labels |
| Squier--Otto--Kobayashi | finite complete presentation implies FDT | finite string-rewriting/monoid scope, not the present first-order term presentation modulo equations |
| Dupont--Malbos | coherent completion modulo equations | convergence modulo, raw squares, and equation-action fillers; the first fails for forward commutativity and the latter are absent |
| Guiraud--Malbos | finite-Tietze and critical-branching transfer | source-compatible finite computad, convergence, and comparison homotopies; finite indexing alone is insufficient |
| Mijatovic | possible quantitative simplification input | closed-(S^3) scope, with no current decorated fixed-boundary-ball transfer |

Each is a sufficient-only route at the point where it is used.  A name,
citation, failed premise, or failed sufficient criterion supplies neither the
missing adapter nor a negative theorem.

---

# 25. Open questions and research directions

## 25.1 Finite generation of algebraic equivalence

Fix a class of connected (3)-ball arithmetic complexes with sphere boundary.

Does there exist a finite family of bounded local moves such that

[
\Phi(K)=\Phi(L)
]

if and only if (K) and (L) are connected by those moves?

The semantic equality problem is decidable by coefficient comparison, but it is not clear whether its geometric kernel admits a finite local presentation.

There is now one exact algebraic benchmark.  For every signed-unit signature
matrix, support-two swaps form the Graver basis and a spanning tree in each
signed row gives a finite Markov basis.  In the selected hexagon fiber this
connects all (576) nonnegative lattice points, while the two realizable
triangulations are disconnected by the atomic moves.  Thus finite algebraic
generation is solved for that matrix class; finite generation by moves that
remain inside the geometric realization subspace is still open.

One exact finite geometric presentation has now been classified negatively.
For the reviewed four-vertical-generator presentation with empty horizontal
family, the certified pair (K_0,G(\varnothing)) has equal (\Phi) and no path
of arbitrary finite length, and its zero fibre has infinitely many components.
This refutes completeness of that frozen (M_{\mathrm{total}}) only.  It does
not refute a revised finite presentation, every finite locality convention,
or the inherited unrestricted-connectivity question.

---

## 25.2 Ball-preserving completeness

The standard normalization process may temporarily use disjoint unions or large correction gadgets.

Can every equality

[
\Phi(K)=\Phi(L)
]

between (3)-ball complexes be realized by a sequence of local moves for which every intermediate carrier remains a (3)-ball?

A stronger version asks whether the size of intermediate complexes can be bounded polynomially in the input sizes.

The existing computation explores only the part of the guarded move graph
reachable by a breadth-first search from one seed under fixed vertex and
tetrahedron budgets.  Its stored connectedness is therefore true by
construction; it is not an enumeration of all ball complexes within those
budgets.  Independently constructed targets inside the component are useful
positive witnesses, and the measured path sizes are finite data, not a
completeness theorem or a polynomial bound.  Moreover, the carrier predicate
used there is an incidence/homology screen: a punctured non-simply-connected
homology sphere can pass it.  Link, fundamental-group, recognition, or
certified-history evidence must be stated separately.

Those evidence types are now separated in one exact panel: local links and
the supplied inverse Pachner histories are certified, and the Poincare
homology sphere is distinguished from the standard sphere by (\pi_1) and the
(A_5) finite-gauge count.  This repairs the old predicate's diagnostic scope;
it does not answer ball-preserving completeness.  A later total recognizer is
available only relative to its pinned backend and imported PL capping results;
it remains different from the locally replayable certified subtype.

Within one literal semantic fibre, the four interior bistellar schemata give
a conditional relative-connectivity theorem.  Across semantic fibres, the
frozen presentation is disconnected.  The endpoint API therefore returns
typed paths, search-free invariant obstructions, or scoped unknowns rather
than a global Boolean decision.  Because one certified equal-(\Phi) pair has
no path, no valid total all-pairs path-length or intermediate-size bound
specification exists for this presentation.  This gives no growth theorem for
the pairs which are connected.

---

## 25.3 Classification of subdivision-invariant enrichments

Classify all local weight systems extending

[
m(F)=\prod_{v\in V(F)}\ell(v)
]

that are invariant under:

* stellar subdivision;
* barycentric subdivision;
* boundary bistellar moves;
* all (3)-dimensional Pachner moves.

One approach is to solve the associated local polynomial or tensor equations. Another is to characterize the relevant categorical structures, perhaps as special cases of spherical or fusion-category state sums.

Any classification must record whether it concerns a reduced support, a
nonreduced scheme, a gauge quotient, or the invariant induced on closed
manifolds.  Counting coordinate solutions alone does not classify the
resulting topological invariants.  The current binary symmetric computation is
the restricted length-(113) scheme with (20) support points described in
Section 12.  The convention-fixed Fibonacci datum and the two branched
(\mathbb Z/2) theories of Section 12.2 solve their own enlarged local axioms,
but remain separate from that restricted scheme because no common gauge-moduli
map or boundary pairing has been established.

At the face-combinatorial level, semantic macrofaces with inert tagged
refinements solve the subdivision ambiguity by definition.  That does not
classify subdivision-invariant enrichments or produce local horizontal moves:
the complete frozen eighteen-candidate lift audit had no globally parametric
survivor, with only two conditional whole-sphere wallet transports retained.

---

## 25.4 Minimal geometry

The minimum number of active faces is already determined by the coefficient (\ell^1)-norm. The harder optimization problems remain:

* minimum total number of faces;
* minimum number of vertices;
* minimum zero-valued scaffolding;
* minimum maximum face valence;
* minimum number of (3)-cells;
* minimum genus among allowed carriers;
* minimum embedded crossing number.

Which of these admit canonical forms, effective lower bounds, or efficient algorithms?

---

## 25.5 Arithmetic-circuit complexity

Once a circuit layer is added, how is the minimum circuit size related to the minimum geometric size of a polyhedral realization?

Can decorated discrete Morse theory recover:

* common-subexpression elimination;
* polynomial factorization;
* arithmetic-circuit minimization;
* tensor-network contraction optimization?

Does the number of Morse-critical cells provide lower or upper bounds for arithmetic complexity?

The unchanged flat semantic-face syntax already has one exact limitation.
For (p_n=\prod_i(1+x_i)), a shared circuit has (3n) reachable records and
(2n-1) operations, while every flat positive output has (2^n) active faces.
Hence no polynomial-output encoder into that unchanged syntax exists for this
family.  The separately typed succinct `CircuitMacroball` retains evaluator
and charged-expansion maps, but a reduction from PIT to geometric connectivity
still requires all six soundness, lift, completeness, and certificate
premises of Section 19.5.

---

## 25.6 Incidence-generated moves

For a fixed point configuration, are all geometrically natural value-preserving rules generated by:

[
\text{oriented-matroid circuit flips}
+
\text{zero/unit moves}
+
\text{signed cancellation pairs}?
]

If not, what additional incidence structures are needed?

A related question is whether the (2)-faces of a secondary polytope generate all coherence relations among regular flip sequences relevant to the arithmetic evaluation.

The selected hexagon makes the obstruction concrete: its equal-signature
endpoint difference decomposes into four Graver swaps, but every proper
intermediate vector fails the exact triangulation filter.  The needed new
object is therefore a geometric lift gadget for an algebraic Markov move, not
another proof of connectivity of the ambient toric fiber.

The interface-graded integral quotient `Gap_(b,I)` now gives a finite exact
instrument for ranking missing occurrence relations, but no encoder relates
its coordinates to the associahedral cycle or minimal-Koszul modules.  A
smaller incidence detector does survive: the represented columns
((1,\#\mathrm{ONE})) are conserved by every frozen move and have ranks (1)
and (2) on (K_0) and (G(\varnothing)).  This factors through the already
proved boundary profile; it is not the rejected Work-77 rigidity map and does
not classify incidence-generated moves.

---

## 25.7 Realization-space monodromy

Given an arithmetic incidence configuration with realization space (\mathcal R_K), construct and classify representations

[
\pi_1(\mathcal R_K)
\longrightarrow
\operatorname{Aut}(Z(K)).
]

Can nontrivial braid monodromy occur while the scalar polynomial (\Phi(K)) remains constant?

Can such monodromy distinguish different geometric implementations of the same arithmetic identity?

The existing realization-fibre local system and its Legendre
Gauss--Manin/hypergeometric realization are genuine computed maps on their
own typed sources.  No functor natural on every (M_{\mathrm{total}})
generator, common realization object, or KZ tensor functor was constructed,
so they currently do not obstruct geometric move paths.

---

## 25.8 Noncommutative and braided arithmetic

Replace the commutative polynomial ring by:

* a free associative algebra;
* a skew-polynomial ring;
* a quantum plane;
* a braided Hopf algebra;
* a trace algebra of cyclic words.

Which face-ordering conventions and crossing operators yield a coherent extension of the polyhedral encoding?

Which ribbon categories have a decategorification equal to the original commutative (\Phi) while still distinguishing embedded or braided realizations?

At the fixed-arity level, the colored action groupoid already gives such a
strictly finer intermediate object: the identity and (\sigma_1^2) on
((x,x,y)) both forget to (x^2y) and are separated by labeled pure linking.
The typed diagram fragment also prevents the old generatorwise arity deletion
error.  What remains open here is a noncommutative/ribbon semantic functor with
balancing, duality and a complete set of coherence relations, not the basic
colored stabilizer classification.

---

## 25.9 Categorification

Construct a chain complex or higher object (\mathsf C(K)) satisfying

[
\chi(\mathsf C(K))=\Phi(K)
]

and invariant up to chain homotopy under a chosen complete family of arithmetic moves.

Possible resolution directions include:

* crossings;
* distributive expansions;
* bistellar alternatives;
* factorization choices;
* incidence circuit resolutions.

Can the resulting homology distinguish complexes with equal polynomials but different rewrite, incidence, or knot structures?

The coefficientwise cancellation complex of Section 17.7 answers the
move-invariance prerequisite for pair insertion/removal and basis reordering,
but also proves a limitation: its homology is determined by the absolute
coefficients of (\Phi).  It therefore cannot distinguish equal-(\Phi)
presentations.  The open categorification problem is now specifically to add
filtered geometric data and certify chain equivalences for a richer, explicitly
chosen move family.

The spatial-refinement audit stops earlier still: the current data contain
chain complexes and homology profiles but no flow-category moduli spaces,
boundary decompositions, embeddings, framings, Burnside correspondences, or
coherent attaching maps.  This is an exact current-input obstruction, not a
universal no-go theorem for a future spatial refinement.

---

## 25.10 Coherence of the rewrite system

For a fixed polynomial (p), consider the fiber

[
\mathcal F_p
============

{K:\Phi(K)=p}
]

with edges given by elementary valid moves.

Questions include:

* Is (\mathcal F_p) connected?
* Is it simply connected after adjoining natural (2)-cells?
* Does it have finite derivation type?
* Which critical loops represent missing coherence laws?
* Which loops instead encode genuine braid or realization-space monodromy?

For the complete finite grammar (U_{(4,3)}) and its (x)-fiber, these questions
have one exact answer: the genuine (50)-object, (111)-edge, (83)-cell complex
has trivial (\pi_1) and integral homology
((\mathbb Z,0,\mathbb Z^{21})); every normal-section edge loop is
nullhomotopic, but the nonzero (H_2) obstructs contractibility.  This finite
theorem supplies neither unrestricted fiber connectivity nor finite
derivation type, so the questions remain open globally.

The proof-producing Audit-4 presentation sharpens the remaining hypotheses.
Its selected (S) relation terminates, but forward (E) does not; its exact raw
critical and transport inventories store joins without converting them to
fillers.  The finite candidate atlases attach only the bounded Work-72 cell
and retain every equation-action, Peiffer, structural, and geometric residual
family explicitly.  For each of (P_{AC}) and (G_{\mathrm{total}}), double
coherence, globular coherence, and FDT remain separately `OPEN`.  The finite
integral linearizations and generic pointed-label functor laws neither close
those rows nor provide a finite four-dimensional homotopy basis.

---

## 25.11 Newton polytopes and tropical bounds

Use

[
\operatorname{Newt}(\Phi(K))
]

to study geometric and circuit complexity.

Potential directions include:

* deriving lower bounds on possible factorizations from Minkowski indecomposability;
* relating face valence to lattice width;
* tropicalizing the evaluation to obtain piecewise-linear invariants;
* connecting secondary polytopes of geometric triangulations with Newton polytopes of arithmetic evaluations;
* identifying whether minimal polyhedral realizations correspond to distinguished subdivisions of the Newton polytope.

For the frozen geometric presentation, Newton and support statistics are
conserved functions of (\Phi), so they have zero step variation and cannot
lower-bound nonzero path length.  Carrier tetrahedron count supplies the only
current all-schema bounded-change potential.  A useful tropical or Newton
lower bound for a revised horizontal family must therefore use data not
already determined by the conserved scalar value.

---

## 25.12 A universal categorical characterization

The scalar target is no longer mysterious: typed diagrams have an exact
evaluator into polynomial maps, and fixed-arity braids have a separate
Garside quotient.  Because the present signature has no nullary constants,
its polynomial semantic image is not even the whole Lawvere theory; neither
semantic map proves a universal property for geometric arithmetic syntax.

Find a category (\mathsf{UAPoly}) with the following universal property:

* its generators are labeled vertices, arithmetic cells, copying, units, and zero ports;
* its relations are exactly the universally valid geometric arithmetic moves;
* symmetric monoidal functors
  [
  \mathsf{UAPoly}\to\mathcal C
  ]
  correspond to arithmetic objects in (\mathcal C);
* braided or ribbon functors correspond to knot-sensitive refinements;
* state-sum functors satisfying Pachner relations correspond to topological refinements.

Such a result would place the entire theory on the same footing as free monoidal, hypergraph, and ribbon categories.

### Audit 3 capstone disposition

Works 47--67 now give a scoped answer, with the different presentations kept
separate.  For the cartesian scalar syntax of Work 48, objects are finite wire
arities and the evaluator-kernel quotient of `n -> m` diagrams is equivalent
to

[
\mathbb Z[x_0,\ldots,x_{n-1}]^m.
]

The evaluator and reifier are implemented with replayable structural
certificates, and the two hom-set inverse identities are formalized in Lean.
This statement uses the evaluator kernel as the relation; it does not assert
that the finite displayed ring/cartesian equation panel is a complete
syntactic presentation.

The fixed braided/ribbon data of Works 56--57, their state sums, and the
regular boundary maps of Work 58 define separately typed semantic functors.
They are not generators of the cartesian presentation.  In particular,
positive and negative crossings have the same underlying cartesian
permutation but retain different braid data, and the regular boundary ansatz
still gives only the specialization (a=b=d_X), not formal (\Phi).

For a geometric arithmetic syntax with a declared typed move family
(\mathcal M), soundness induces a map

[
\operatorname{Syntax}/\!\sim_{\mathcal M}
\longrightarrow \operatorname{im}(\Phi).
]

Its injectivity is conditional on the explicit geometric-kernel completeness
hypothesis

[
\Phi(S)=\Phi(T)\quad\Longrightarrow\quad S\sim_{\mathcal M}T
]

for every typed pair in the quantified class.  Work 52 proves termination for
its narrow four-rule relation and computes all strict rewrite/rewrite joins,
but retains a modulo-equations coherence obstruction.  Work 63 exhausts a
frozen bounded 3-ball census and one expanded forward closure, but is not an
unrestricted census.  Consequently neither result discharges the global
geometric-kernel completeness hypothesis.  The `UAPoly` universal property is
therefore unconditional for the exact declared quotient presentations and
conditional, with the hypothesis visible, for identification with global
geometric arithmetic semantics.

### Detour 1 capstone disposition

Works 68--78 test the proposed transversal identifications one map at a time.
The outcome is not one grand associahedral equivalence.  It is a typed
dependency graph with several exact edges, several finite screens, and several
useful obstructions.  Analogy edges are recorded separately and cannot be
used in theorem composition.

The strongest cross-lane theorem is the bounded associahedral comparison of
Section 15.4.1.  Triangulations, type-(A_3) clusters, cyclic-planar tree split
systems, the exchange graph, the primal GKZ one-skeleton, and the positive
tropical combinatorics are connected by explicit finite bijections or graph
and face-poset maps.  The 105-cone full tropical fan, the quotient ambient
Groebner fan, the whole real moduli space, and the complex Chow quotient
remain distinct objects.  The cellular-to-defect comparison then gives an
exact obstruction: the square/pentagon cycles span the graph-cycle lattice
but have zero image in the minimal Koszul coordinate.  No Pluecker-resolution
theorem follows from that zero map.

The rewrite lane likewise separates endpoint and proof-path information.  In
the selected three-vertex raw fixture, the missing rewrite/equation loop is a
primitive generator of both (H_1\cong\mathbb Z) and the displayed fundamental
group; attaching its one primitive filler kills both, while a doubled filler
leaves (\mathbb Z/2).  This is a genuine bounded coherence class.  It does not
turn the 190 Work-52 endpoint joins into raw 2-cells or prove schematic AC
coherence.  At the three Work-50 bounds, every natural 3-cell has a
combinatorial-sphere attaching boundary and the incidence data pass the
declared regular-cell screen, but the whole complexes and every
single-top-cell deletion are nonpure and fail the pseudomanifold tests.  The
only natural tower currently constructed is the finite three-object bound
functor; the smallest proposed structural transposition already fails a
degree-one chain square, so no FI-module or stability theorem is present.

The sharing lane has two exact levels.  Positive ADD/MUL circuits carry the
recursive Newton construction, and its unrolled Balas/Minkowski formulation
uses two inequalities per ADD occurrence.  For ((\prod_i(1+x_i))), both the
direct cube and recursive formulation use ((2n)) inequalities under the
inequality-only convention, whereas the factored arithmetic circuit has
((2n-1)) operations.  This is a supplied upper-bound construction, not an
equality of circuit size and extension complexity.  Literal lift sharing
succeeds for one interval and fails for a separate three-dimensional
seven-vertex Newton polytope, whose naive shared projection has only three
vertices.  Independently, circuit PIT and equality in the scalar evaluator
kernel are linearly interreducible.  Moving from that scalar statement to
geometric connectivity still requires a typed polynomial-size encoder, sound
moves, and geometric-kernel completeness.

The three proposed (\Phi)-fiber refinements remain differently typed.  The
finite Work-59 move groupoid, the finitely presented Work-65 based loop
groupoid, and the selected weighted Work-58 boundary records each map to a
declared polynomial scalar target through explicit coordinate maps; no
cross-source arrow is inferred from equality in that target.  The weighted
Fibonacci boundary equations form a reduced finite etale quadratic cover
over (\mathbb Q[a,b]); its two geometric branches appear only after the
quadratic base change adjoining (\sqrt5), and only the positive branch has
the checked Work-58 categorical datum.  A chain-rank and homology profile is
not a framed flow category: the missing moduli spaces, boundary
decompositions, embeddings, framings, and coherent correspondences prevent a
Lipshitz--Sarkar or other spatial (\Phi)-refinement from being claimed.

One rank-two bridge is exact.  The Legendre Picard--Fuchs local system has
integral monodromies simultaneously intertwined with the Work-65 signed
matrices by

[
P=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
]

This supplies a genuine Gauss--Manin/hypergeometric realization.  The four
fixed ribbon packages match the pinned semion/Fibonacci data at the stated
numerical and gauge conventions, and Yang--Lee is the exact semilinear Galois
image of Fibonacci; a linear gauge equivalence is obstructed, and no KZ
connection or monodromy tensor functor has been built.  Over
(\mathbb Q[q,q^{-1}]), the bounded ((0\leq m,n\leq7)) relative (HH^2) screen
has two free and 62 torsion pieces, with fiber dimensions ((2,64,17)) at
generic (q), (q=1), and (q=-1).  The first-order class and its Gerstenhaber
square cochain are nonzero, but the (HH^3) obstruction class is zero.  The
resulting ((\{x,y\}=xy)) bracket is Poisson-isomorphic to one declared
abstract rank-two cluster torus; this does not identify (M_{0,4}) with a
fixed-surface cluster moduli space.

Finally, the five represented rank-two matroids give a bounded
representation-dependence classification.  Circuit supports, NBC complexes,
Hilbert series, characteristic polynomials, and complete graded Betti
profiles are constant on each tested same-matroid pair.  Primitive circuit
coefficients, embedded ideals, pinned resolution differentials, displayed
syzygies, and embedded rigidity kernels change.  All five circuit ideals are
already coordinate-product saturated and equal independent reciprocal-graph
eliminations; their serialized minimal resolutions replay exactly.  The
rank-two Chow controls are finite instances of the imported Hodge theorems.
The circuit-coefficient rigidity matrix has a different source and target
from the Work-69 graph-cycle-to-Koszul map, and no ground-set-to-flip-cycle map
is supplied; the proposed rigidity explanation is therefore rejected at
those endpoints.

#### Research outlook retained by the detour

The bounded positive results leave the following named directions open.

* **Associahedral family:** extend the chosen-ear maps and comparison modules
  beyond ((5\to6\to7)), with choices and integral structures explicit, before
  asking for a (Gr(2,n)) or Pluecker-resolution formula.
* **Full moduli pullback:** construct an actual local-system morphism over a
  full complex retain-four map.  A contractible real chamber and the failed
  scalar-potential factorization neither construct nor globally prohibit it.
* **Coherence modulo:** build compatible raw lifts of the endpoint joins and
  prove the termination, normalization, and square-extension hypotheses for
  a genuine schematic presentation, or produce a family obstruction.
* **Functorial stability:** introduce honest finite-set labels and chain maps
  before seeking an FI-module, a stable range, or representation stability
  for the occurrence tower.
* **Succinct geometric kernels:** construct a polynomial-size
  circuit-to-geometry encoder and then prove or refute kernel completeness;
  the exact PIT equivalence ends at scalar syntax without it.
* **Categorical and spatial fibers:** classify morphisms and automorphisms of
  richer weighted boundary data, and supply framed flow/Burnside-style
  attaching information before defining a spatial refinement.
* **Rank-two correspondences:** a KZ/Etingof--Kazhdan/
  Schechtman--Varchenko bridge still requires its connection, conformal-block
  spaces, and tensor functor; an unbounded relative Hochschild theorem and a
  correctly typed surface-cluster comparison are separate projects.
* **Matroid-Hodge rigidity:** enlarge the represented panel and construct a
  natural chain map before asking whether a rigidity invariant measures an
  associahedral/Koszul gap.

These directions are diagnostics for the main problem, not a replacement for
it.  The Detour-1 handoff stated that the "next campaign returns to the global geometric kernel"
and should "only then seek coherent completion/FDT".  Audit 4 is the scoped
execution of that recommendation: the return campaign has now
tested one declared typed move presentation and constructed an explicit
counterfamily for that presentation.  It has not settled every finite
locality convention or the inherited unrestricted connectivity question.

### Audit 4 child disposition

Works 79--97 produce the following exact status map.  The rows name the
machine disposition of the stated object, not a uniform strength ordering.

| Works | object | exact disposition |
|---:|---|---|
| 79 | object, locality, source, effort, and ledger contracts | `definition` |
| 80 | macroballs and occurrence section | `conditional` |
| 81 | locally replayable carrier certification | `conditional` |
| 82 | fixed-boundary carrier fibration | `conditional` |
| 83 | interface-graded integral kernel gaps | `computed` |
| 84 | finite semantic move registry | `definition` |
| 85 | final (M_{\mathrm{total}}=M_v) presentation / frozen gadget lifts | `definition` / `refuted` |
| 86 | universal geometric normalization for that presentation | `refuted` |
| 87 | all-schema invariant and all-degree family | `computed` |
| 88 | completeness of the frozen presentation | `refuted` (`negative_for_M_total`) |
| 89 | scoped path, obstruction, and unknown certificates | `computed` |
| 90 | total all-equal-(\Phi) bound specification | `refuted` |
| 91 | polynomial-output encoder into unchanged flat syntax | `refuted` |
| 92 | proof-producing AC-modulo presentation | `presentation_only` |
| 93 | AC and geometric mixed-completion atlases | `presentation_only` |
| 94 | geometric double/globular coherence and FDT | `open` |
| 95 | finite higher linearization and pointed-label functor | `computed` |
| 96 | fifteen-unit typed detector sieve | `computed`, with no child promotion |
| 97 | geometric component map for frozen (M_{\mathrm{total}}) | `refuted` by noninjectivity |

The inherited unrestricted-connectivity record remains `open`; the scalar
`category.uapoly-universality` record remains `conditional`; and the inherited
broad and four-rule coherence/FDT records remain `open`.

For the exact certified class, Work 97 constructs the well-defined map

[
\bar\Phi:\pi_0(M_{\mathrm{total}})\longrightarrow\operatorname{im}(\Phi),
\qquad [B]\longmapsto\Phi(B).
]

It is onto its chosen image by definition and is noninjective on the certified
classes of (K_0) and (G(\varnothing)).  This is the negative set-level
geometric `UAPoly` disposition for the frozen presentation.  It does not
alter scalar evaluator-kernel universality, quantify over a revised
presentation, or imply anything about coherence of parallel paths.  The six
Work-94 coherence statuses remain independent and open.

The next campaign should therefore version the presentation and search a
declared finite candidate universe for the smallest additional horizontal
generator, or weakest explicit locality relaxation, that reconnects the
decisive pair while preserving (\Phi) and certified-carrier soundness.  It
must prove minimality in that universe, reopen and review the Work-84--88
chain, and then recompute the dependent path, coherence, and component-map
results.

---

## 25.13 Formalization and software

A concrete computational system could include:

* a polyhedral-complex data structure with labeled vertices;
* exact computation of (c_K) and (\Phi(K));
* automatic construction of monomial normal forms;
* local patch enumeration;
* polynomial-ideal reduction for incidence-constrained rules;
* search for valid (0,\pm1) placements;
* rewrite-graph and critical-pair construction;
* discrete Morse simplification;
* tensor-network export;
* proof certificates for every claimed equivalence.

A formal proof assistant implementation could separate trusted algebraic verification from heuristic geometric search. This would make experimental discovery of new local rules mathematically reliable.

---

# 26. Theorem status and reproducibility discipline

The mathematical object, its hypotheses, its quantifiers, and its evidence
are part of every claim.  In particular, the following labels are not
interchangeable:

| label | meaning in this theory |
|---|---|
| proved | a derivation or checked formal proof covers the stated scope |
| computed | an exact exhaustive computation covers a named finite object |
| finite evidence | a bounded search or sample, with no universal conclusion |
| conditional | the implication is proved but named hypotheses remain obligations |
| definition | an exact typed object or contract, not a completeness theorem |
| presentation only | generators, paths, or boundary data exist without the claimed completion theorem |
| open or planned | the exact obligation is named but no positive or negative theorem is established |
| screen | necessary tests that do not constitute recognition |
| refuted | a deterministic counterexample invalidates the statement at its declared scope |
| retracted | a definition or evidence error withdraws the old wording |

The exact 70-record historical Audit-3 snapshot is
`audit-3-coverage.md`; the exact 81-record prefix through Detour 1 is
`detour-1-coverage.md`.  Audit 4 adds (22) disjoint stable identifiers, giving
a cumulative (103)-record machine/human surface in `theorem-ledger.json` and
`audit-4-coverage.md`.  Every machine record retains its stable identifier,
status, object, hypotheses, quantifiers, scope, evidence, permitted wording,
and forbidden wording.  Neither historical prefix may be rewritten by a
later promotion.

The Audit-4 implementation map is exactly `Work w -> exp(w+15)` for Works
(79)--(98), hence `exp94` through `exp113`.  Works 79--97 provide the child
results summarized above; Work 98 is an integration and attestation gate and
cannot strengthen them.  Its final discipline requires exact JSON/Markdown
parity, section-local theory checks, final artifact commitments, one fresh
EOF `audit4-review-v1` record per Work log, and deterministic child replays in
fresh external caches.  A capstone manifest, replay count, or review signature
cannot convert `open`, `conditional`, `presentation_only`, or a scoped
refutation into a stronger theorem.

The recommended successor is a versioned minimal-generator campaign.  In one
declared finite candidate universe, classify the smallest additional
horizontal generator---or weakest locality relaxation---that reconnects
(K_0) and (G(\varnothing)) while preserving (\Phi) and certified-carrier
soundness; prove minimality there; reopen and review Works 84--88 for the new
presentation; and rerun the dependent Works 89, 94, and 97 before making any
new global claim.

[1]: https://www.sciencedirect.com/science/article/pii/S0195669813800807/pdf?md5=204dba04ef359a4be96f4c4b18159f2d&pid=1-s2.0-S0195669813800807-main.pdf "https://www.sciencedirect.com/science/article/pii/S0195669813800807/pdf?md5=204dba04ef359a4be96f4c4b18159f2d&pid=1-s2.0-S0195669813800807-main.pdf"
[2]: https://www.pdmi.ras.ru/~olegviro/6j.pdf "https://www.pdmi.ras.ru/~olegviro/6j.pdf"
[3]: https://arxiv.org/abs/0910.4538 "https://arxiv.org/abs/0910.4538"
[4]: https://arxiv.org/pdf/1301.2960 "https://arxiv.org/pdf/1301.2960"
[5]: https://arxiv.org/pdf/2012.07361 "https://arxiv.org/pdf/2012.07361"
[6]: https://arxiv.org/pdf/math/0601746 "https://arxiv.org/pdf/math/0601746"
[7]: https://eudml.org/doc/142694?utm_source=chatgpt.com "Combinatorics and Topology of Complements ..."
[8]: https://dmtcs.episciences.org/13924/pdf "https://dmtcs.episciences.org/13924/pdf"
[9]: https://nsalter.science.nd.edu/teaching/braidsspring2024/foxneuwirth.pdf "https://nsalter.science.nd.edu/teaching/braidsspring2024/foxneuwirth.pdf"
[10]: https://arxiv.org/abs/math/9908171?utm_source=chatgpt.com "A categorification of the Jones polynomial"
[11]: https://arxiv.org/abs/1806.08304 "https://arxiv.org/abs/1806.08304"
[12]: https://researchers.mq.edu.au/en/publications/braided-tensor-categories/?utm_source=chatgpt.com "Braided tensor categories"
[13]: https://arxiv.org/abs/2010.13361 "https://arxiv.org/abs/2010.13361"
[14]: https://www.sciencedirect.com/science/article/pii/S0001870897916509/pdf?md5=9c1ef44df828757a17fed369dcfae815&pid=1-s2.0-S0001870897916509-main.pdf&utm_source=chatgpt.com "Morse Theory for Cell Complexes"
[15]: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/skoldberg.pdf "https://webhomes.maths.ed.ac.uk/~v1ranick/papers/skoldberg.pdf"
[16]: https://arxiv.org/pdf/1712.09495 "https://arxiv.org/pdf/1712.09495"
