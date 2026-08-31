# Theory 35 — relative fold–relator coherence

Status: Work 512 theorem synthesis. Date: 2026-08-31.

## 1. The first interacting fold-and-relation carrier

Theory 34 separated a face-disjoint fold forest from a relation core.  The
new carrier deliberately removes that simplifying separation.  It is a
finite typed 3-complex with

\[
|K_0|=2,
\qquad |K_1|=5,
\qquad |K_2|=4,
\qquad |K_3|=1.
\tag{35.1}
\]

Its vertices are a leaf `u` and root `r`.  The edge

\[
f:u\longrightarrow r
\tag{35.2}
\]

is a declared relative fold.  The remaining edges are a leaf loop `a` and
root loops `t,x,z`.  Four faces attach along

\[
A=a,
\qquad X=x,
\qquad R=fxf^{-1}a^{-1},
\qquad T=t^2.
\tag{35.3}
\]

The fold occurs inside `R`.  One literal 3-cell has the ordered signed
whiskered shell

\[
C=R\,A\,(fXf^{-1})^{-1}.
\tag{35.4}
\]

Its expanded edge word is

\[
fxf^{-1}a^{-1}a f x^{-1}f^{-1},
\tag{35.5}
\]

which freely reduces to the identity.  Thus the fold also occurs in a
3-shell whisker.  This is the smallest current witness in which fold,
relator, and syzygy geometry actually interact.

## 2. A typed relation tower

The carrier supports four successive, noninterchangeable degrees of data:

~~~text
0-cells  local frames, values, proof presentations, or coefficient fibers;
1-cells  oriented comparison and transport;
2-cells  based relations on composite transport;
3-cells  ordered signed whiskered relations among those relations.
~~~

Dimension records relation degree.  Decoration records semantic type.  The
two roles cannot be merged: `R` is a based nonabelian word, its ordinary
boundary is only an exponent vector, and `C` records how `R,A,X` depend on
one another rather than adding another equation on edge characters.

The format consequently retains, separately:

\[
(\text{oriented paths},\text{based relators},\text{whiskered shells},
 \text{coefficient adapters},\text{provenance}).
\tag{35.6}
\]

A shell is not reconstructed from \(H_2\), a boundary vector, or equality
of scalar evaluations.  It is supplied typed data.

## 3. Ordinary topology and nonabelian presentation

In source face order `A,X,R,T`, ordinary cellular chains have

\[
\operatorname{rank}d_1=1,
\qquad
\operatorname{rank}d_2=3,
\qquad
\operatorname{rank}d_3=1,
\tag{35.7}
\]

and

\[
d_1d_2=0,
\qquad d_2d_3=0,
\qquad
d_3=(1,-1,1,0)^{\mathsf T}.
\tag{35.8}
\]

The rational profile is

\[
(H_3,H_2,H_1,H_0)=(0,0,1,1).
\tag{35.9}
\]

After removing the tree edge, the relation matrix on `a,t,x,z` has Smith
invariants `(1,1,2)`.  Hence

\[
H_1(K;\mathbb Z)
\cong\mathbb Z\oplus\mathbb Z/2,
\qquad H_2(K;\mathbb Z)=H_3(K;\mathbb Z)=0.
\tag{35.10}
\]

Reading the actual based words gives

\[
\pi_1K
\cong
\langle a,f,t,x,z\mid a,x,fxf^{-1}a^{-1},t^2\rangle
\cong
\langle t,z\mid t^2\rangle
\cong\mathbb Z/2*\mathbb Z.
\tag{35.11}
\]

Ordinary \(d_3\) is nonreflecting.  Reordering `A` and the negative
whiskered `X` term preserves the signed vector (35.8) while destroying
literal free cancellation.  It also forgets which fold transport occurs in
the `X` whisker.

## 4. Relative quotient transports rather than deletes

Collapse `f` to the empty root path and send both vertices to `r`.  The
quotient retains four root loops and pushes the faces to

\[
q(A)=a,
\qquad q(X)=x,
\qquad q(R)=xa^{-1},
\qquad q(T)=t^2.
\tag{35.12}
\]

The shell becomes

\[
q(C)=R\,A\,X^{-1},
\tag{35.13}
\]

and its expanded word is exactly

\[
xa^{-1}ax^{-1}.
\tag{35.14}
\]

Equation (35.14) is the literal pushforward of (35.5) before free
reduction.  The quotient therefore does not discard the word that crosses
the fold; it transports it into the root groupoid.

The path functor has section

\[
s(a)=f^{-1}af,
\qquad s(t)=t,
\qquad s(x)=x,
\qquad s(z)=z.
\tag{35.15}
\]

Every sectioned quotient face is the corresponding source face conjugated
to the root by the unique tree path.  Explicit maps \(q_i,i_i\) and the tree
homotopy \(h_0(u)=-f\) give

\[
q_{i-1}d_i=d_i'q_i,
\qquad q_ii_i=1,
\qquad 0\le i\le3,
\tag{35.16}
\]

together with the special contraction identities in degrees zero and one.
Thus ordinary homology, the group presentation, face relators, and the
literal syzygy all survive the presentation change.

## 5. Twisted coherence through dimension three

Use column fibers with left edge transport and the right suffix Fox rule

\[
D_g^R(uv)=D_g^R(u)v+D_g^R(v),
\qquad
r-I=\sum_g(g-I)D_g^R(r).
\tag{35.17}
\]

Let \(F\) be the unit transport along `f`.  Normalize it to identity with
the leaf frame \(F^{-1}\), build the quotient Fox complex, then pull it back
through the vertex, edge, face, and 3-cell frames.  The source shell boundary
is

\[
\boxed{
d_3=(I,-F,I,0)^{\mathsf T}.}
\tag{35.18}
\]

The forward `X` whisker is load-bearing.  For a nontrivial shear \(F\), both
the ordinary guess `-I` and inverse-whisker guess `-F^{-1}` give

\[
d_2d_3\ne0
\tag{35.19}
\]

even though every face remains flat.  Face flatness and supplied
3-coherence are separate chain conditions.

Five scalar and matrix coefficient systems give exact source/quotient
agreement:

| coefficient system | `(H3,H2,H1,H0)` |
|---|---:|
| trivial scalar | `(0,0,1,1)` |
| free `z=2` | `(0,0,0,0)` |
| torsion sign `t=-1` | `(0,1,1,0)` |
| factor mixed `z=2,t=-1` | `(0,1,1,0)` |
| rank-two `z=diag(2,1),t=swap` | `(0,1,1,0)` |

The quotient maps commute with all three twisted differentials, retract in
every degree, and two noncommuting raw fold frames are related by exact block
changes of basis.  Gauge-exact therefore means presentation-independent,
not locally absent.

## 6. The relative fold–relator coherence theorem

Let \(L\) be a finite typed 3-complex with a chosen spanning forest, one
root per component, distinct nonforest edges, based oriented face words,
and ordered signed face shells with composable whiskers.  Let \(q\) collapse
the forest and push paths, faces, and shell whiskers functorially to the
roots.  For twisted chains, assume invertible flat coefficients and the
shell-linearized convention of (35.17).

Then:

1. \(q\) is a rooted path-groupoid equivalence with a tree-path section;
2. quotient relators section to tree conjugates of source relators;
3. literal shell expansion commutes with \(q\) before reduction;
4. ordinary chains are equivalent through degree three;
5. tree-normalized right-Fox chains and whisker-weighted \(d_3\) transform
   covariantly through degree three.

In compact form,

\[
\boxed{
\begin{array}{c}
\text{path groupoid}\\
\downarrow\\
\text{based relators}\\
\downarrow\\
\text{whiskered identities among relators}\\
\downarrow\\
\text{ordinary and coefficient-twisted chain shadows}
\end{array}
\quad\text{commutes with forest collapse}.}
\tag{35.20}
\]

This promotes the face-disjoint theorem of Theory 34.  Forest edges may now
cross both relators and shell whiskers.  What is forbidden is untyped
deletion, not interaction.

## 7. Representation variety of the intersection

Because (35.11) is \(\mathbb Z/2*\mathbb Z\), every coefficient group
\(\Gamma\) has the exact normal form

\[
\boxed{
\operatorname{Flat}_{\Gamma}(K)/\operatorname{Gauge}
\cong
\{(Z,S)\in\Gamma^2:S^2=1\}/\Gamma,}
\tag{35.21}
\]

where \(\Gamma\) acts by simultaneous conjugation.  The raw source contains
an arbitrary fold transport \(F\), but the independent leaf frame removes
it.  Residual root gauge is precisely the conjugation in (35.21).

Exact finite censuses are:

| group | involutions | quotient raw pairs | source raw flat assignments | gauge classes |
|---|---:|---:|---:|---:|
| \(S_2\) | 2 | 4 | 8 | 4 |
| \(S_3\) | 4 | 24 | 144 | 7 |
| \(S_4\) | 10 | 240 | 5760 | 23 |

For an additive abelian group \(A\), conjugacy vanishes:

\[
\boxed{
\operatorname{Hom}(\pi_1K,A)
\cong A\times A[2].}
\tag{35.22}
\]

For \(A=\mathbb Z/n\), the counts are

\[
n\gcd(2,n),
\tag{35.23}
\]

giving `(4,3,8,5,12)` for `n=2,...,6`.  For rational units the normal form
is

\[
\mathbb Q^\times\times\{+1,-1\}.
\tag{35.24}
\]

## 8. ETP: flat action, supplied coherence, and homology separate

On three proof states, take

\[
a=x=1,
\qquad t=(01),
\qquad z=(012).
\tag{35.25}
\]

The image is transitive nonabelian \(S_3\).  It has no individually fixed
proof state and a one-dimensional invariant subspace in its permutation
module.  Every face acts trivially.

Without the 3-cell, the linearized ETP complex has

\[
\dim H_2=4.
\tag{35.26}
\]

The supplied shell has rank-three image and lowers this to

\[
\dim H_2=1.
\tag{35.27}
\]

The remaining class is not renamed “one proof coherence.”  It is twisted
homology of the whole coefficient complex.  Conversely, face flatness does
not infer the interior 3-cell.  The carrier now distinguishes

\[
\text{flat proof action}
\ne
\text{supplied proof coherence}
\ne
\text{twisted homology class}.
\tag{35.28}
\]

## 9. EML and action: characters versus relation dependencies

An additive source period has coordinates `(a,f,t,x,z)`.  The face equations
are

\[
a=0,
\qquad x=0,
\qquad x-a=0,
\qquad2t=0.
\tag{35.29}
\]

The raw fold period `f` is an exact vertex-potential difference and gauges
away.  Thus

\[
H^1(K;\mathbb Z)\cong\mathbb Z\langle z\rangle.
\tag{35.30}
\]

The EML deck adapter reads `z` as a logarithm branch shift.  A unit period
changes \(\log\) by \(2\pi i\) and the logarithmic input of
\(E(u,v)=e^u-\log v\) by \(-2\pi i\).  Exponentiation forgets the deck.

The formal-action adapter instead retains period `3` as `q^3`.  Shared
cocycle equations therefore do not identify semantic observers.

The 3-shell abelianizes as

\[
(x-a)+a-x=0.
\tag{35.31}
\]

It adds no new \(H^1\) equation, but changes the ordinary relation space
from \(\dim H_2=1\) to zero.  EML/action transport lives in degree one;
the shell controls a dependency among the degree-two equations constraining
that transport.

## 10. Factorization, roots, and the visibility poset

The flat rational-unit system

\[
(a,f,t,x,z)=(1,5,-1,1,2)
\tag{35.32}
\]

has twisted profile `(0,1,1,0)`.  Its fold unit normalizes away from
holonomy while remaining present as `-5` in the source \(d_3\).

Prime valuations distinguish two different phenomena:

\[
v_2(z)=1
\quad\text{survives},
\qquad
v_5(f)=1
\quad\text{is exact},
\qquad
v_p(-1)=0
\quad\text{forgets torsion sign}.
\tag{35.33}
\]

Unit redistribution sends

\[
(6,35)\longmapsto(30,7)
\tag{35.34}
\]

while preserving product `210` and changing factor slots and their
individual valuations.

The root adapter uses the same `t=(01),z=(012)` images as (35.25), now on
ordered roots `(2,3,5)`.  Its image is \(S_3\), while

\[
(s-2)(s-3)(s-5)=s^3-10s^2+31s-30
\tag{35.35}
\]

is invariant under all root permutations.

These observers form a poset, not one linear ladder:

~~~text
typed paths, relators, and ordered shells
        |                         |
        v                         v
ordinary incidence          twisted transport
                                  /      \
                                 v        v
                         factor units   root permutations
                            |                 |
                            v                 v
                        valuations     symmetric polynomials
                            |
                            v
                      factor products
~~~

Ordinary incidence and twisted transport are partly incomparable: the first
retains integral placement but forgets coefficients; the second retains
coefficient holonomy but is still a shadow of the full typed shell.

## 11. The unified essence

The current synthesis has five independently variable layers:

\[
\boxed{
\begin{array}{ll}
1.&\text{presentation geometry: roots, frames, and forest paths;}\\
2.&\text{relation geometry: based attaching words;}\\
3.&\text{coherence geometry: ordered whiskered syzygies;}\\
4.&\text{coefficient geometry: flat representations and twisted chains;}\\
5.&\text{observer geometry: values, periods, proofs, roots, valuations, and products.}
\end{array}}
\tag{35.36}
\]

This explains how arranging mathematical operations in a complex carries
more than an evaluation.  It records how local operations compose, which
composites are identified, which identifications depend on others, how
semantic data is transported through those layers, and which parts a chosen
observer can see.

The fold is the change-of-presentation mechanism.  It extracts a rooted
normal form without destroying relative higher incidence.  The poly complex
is the high-information carrier.  ETP, EML, action, factorization, and roots
are coefficient/semantic realizations.  Their common relation is functorial;
their ontologies remain distinct.

## 12. Adversarial boundary

Thirty-nine exact probes found no failure inside the theorem hypotheses.
They reject or separate:

- fold cycles and invalid forest ownership;
- face base, path, shell whisker, order, sign, and serialization errors;
- nonunit or nonflat coefficient systems;
- missing coherence and wrong \(d_3\) coefficients;
- torsion coefficient changes and absent integer lifts;
- directed ETP repair versus invertible proof transport;
- EML, valuation, root, product, ordinary-homology, and metric
  nonreflection;
- raw matrix equality versus gauge covariance;
- detached components versus one connected normal form.

No lane is permanently closed.  The strongest reopenings are:

1. a second crossing forest edge and interacting shell;
2. multiple independent literal syzygies;
3. componentwise groupoid descent;
4. a nonliteral identity among relations via a crossed module or Peiffer
   witness;
5. maximal-forest reduction with residual cycle holonomy;
6. nonunit directed transport via spans or relations.

Metric/action coupling, coefficient base change, and convention-neutral Fox
calculus remain parallel ports.

## 13. Independent reconstruction and maturity

A standard-library derivation reading only the source and quotient JSON
archives reconstructs, with zero mismatches:

- path composability, face pushforward, and literal shell naturality;
- ordinary ranks, Smith invariants, \(H_1\), and \(\pi_1\);
- the special chain contraction through \(d_3\);
- six scalar/matrix/ETP twisted panels and (35.18);
- modular character counts and the \(S_2,S_3,S_4\) moduli censuses;
- factor, root, and shell-order nonreflection.

The theorem is therefore encoded by the finite evidence object and is mature
at its stated boundary.  It is not yet a global theory of arbitrary folds or
arbitrary semantic cells.  It is a strong local theorem explaining how a
presentation change interacts with relations and a supplied syzygy.

## 14. Preferred successor frontier

The highest-value successor has two coupled probes.

First, test **nested relative coherence**: add a second acyclic fold, a
second independent 3-cell, and one shell interaction.  This asks whether
forest composition and syzygy composition satisfy a reusable interchange
law rather than only the present one-edge theorem.

Second, test **nonliteral identities among relations**: replace one freely
cancelling shell by the smallest crossed-module or Peiffer identity.  If
relative collapse transports that witness and the Fox/ETP adapters still
commute, the framework will move from a literal syzygy fixture toward a
genuine algebraic 2-type.

Fold cycles and nonunits should remain adjacent control lanes: a cycle is
split into maximal forest plus residual holonomy; a nonunit is represented
directedly rather than forced into gauge.

> **Freeze evidence, not ontology.**
