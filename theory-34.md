# Theory 34 — higher-incidence holonomy intersection

Status: Work 500 theorem synthesis. Date: 2026-08-31.

## 1. One finite carrier now joins the lineages

Theory 33 proved twisted choice descent on the actual Work2 graph, but that
graph is a forest and its archive supplies no 2-cell attaching maps.  The
new carrier closes exactly that gap without altering Work2.  It is a
versioned finite typed 2-complex with

\[
|K_0|=7,\qquad |K_1|=9,\qquad |K_2|=3,
\tag{34.1}
\]

two connected components, four graph cycles, five nested choice/history
whiskers, and four core loops `k,x,y,t`.  Its based attaching words are

\[
k,\qquad [x,y],\qquad t^2.
\tag{34.2}
\]

The fold stages are literal:

\[
7\xrightarrow{\text{choice}}3
 \xrightarrow{\text{history}}2.
\tag{34.3}
\]

All fold edges form a forest and are disjoint from the attaching words.  One
final vertex is a detached release root.  The archive stores oriented edges,
ordered based words, typed adapter slots, provenance, and separate semantic
and byte seals.  No absent Work2 cell is reconstructed or inferred.

## 2. Ordinary topology does not exhaust attaching incidence

The integral cellular matrices have

\[
\operatorname{rank}d_1=5,qquad
\operatorname{rank}d_2=2,qquad d_1d_2=0.
\tag{34.4}
\]

Consequently

\[
H_0(K;\mathbb Z)\cong\mathbb Z^2,
\qquad
H_1(K;\mathbb Z)\cong\mathbb Z^2\oplus\mathbb Z/2,
\qquad
H_2(K;\mathbb Z)\cong\mathbb Z.
\tag{34.5}
\]

Yet the commutator face has a four-letter attaching word and a zero
ordinary \(d_2\) column.  Thus the cellular boundary matrix remembers its
abelian exponent sum but not the nonabelian placement of the word.  Reading
the actual words gives the main-component presentation

\[
\pi_1(K_{\rm main})
\cong
\langle k,x,y,t\mid k,[x,y],t^2\rangle
\cong\mathbb Z^2*\mathbb Z/2.
\tag{34.6}
\]

This gives the poly complex a precise universal role: it retains incidence
and relation placement before scalar, valuation, symmetric, or abelian
observation.

## 3. Twisted cellular chains recover coefficient-sensitive incidence

Use column fibers with a left representation and the right Fox derivative

\[
D_g^R(uv)=D_g^R(u)v+D_g^R(v),
\qquad D_g^R(g^{-1})=-g^{-1}.
\tag{34.7}
\]

Then

\[
r-I=\sum_g(g-I)D_g^R(r),
\tag{34.8}
\]

so the twisted cellular maps satisfy \(d_1d_2=0\) precisely when every
represented attaching word acts as identity.  Three separate nonflat
fixtures violate `k`, `t²`, and `[x,y]`; all three produce nonzero
\(d_1d_2\).  They are not assigned homology.

On the same core, exact rational computations give

| flat coefficient system | `(H2,H1,H0)` |
|---|---:|
| trivial rank one | `(1,2,1)` |
| free character `x=2,y=3` | `(0,0,0)` |
| torsion sign `t=-1` | `(2,2,0)` |
| factor character `x=2,y=3,t=-1` | `(1,1,0)` |

Hence twisted homology is not a scalar annotation on a fixed ordinary
answer.  It changes with the representation.  Exact frame change, face
orientation reversal, and cyclic basepoint movement preserve the properly
typed complex.  A separate noncommuting `ABC=1` sentinel rejects the
opposite Fox convention.

## 4. Nested forest–holonomy separation

Let \(F\) be the five-edge choice/history forest and \(P\) the presentation
core.  For a unit local system, choose a root in each component and let
\(G_v\) be ordered transport from \(v\) to its root.  The vertex frame

\[
b_v=G_v^{-1}
\tag{34.9}
\]

sends every forest transport to identity.  Noncommuting examples show that
choice/history path order in \(G_v\) is load-bearing.

More strongly, the two successive contractions have explicit projections,
inclusions, and homotopies.  If

\[
(p_0,i_0,h_0),\qquad(p_1,i_1,h_1)
\]

are the choice and history contractions, their composite homotopy is

\[
h=h_0+i_{0,e}h_1p_0.
\tag{34.10}
\]

It agrees with a directly reconstructed contraction to the core and
detached root.  No graph cycle or face is collapsed.  For the mixed rank-two
local system, full and reduced homology both give `(2,2,2)` after the
independent side-root fiber is retained.

The theorem is therefore not “fold removes topology.”  It is:

\[
\boxed{
\text{face-disjoint forest presentation data is gauge-exact, while
core cycles and attaching relations survive.}}
\tag{34.11}
\]

## 5. The higher-incidence holonomy intersection theorem

For every group \(\Gamma\), flat transports on the main component modulo
vertex gauge have the normal form

\[
\boxed{
\operatorname{Flat}_\Gamma(K_{\rm main})/\operatorname{Gauge}
\cong
\{(A,B,S)\in\Gamma^3:AB=BA,\ S^2=1\}/\Gamma,
}
\tag{34.12}

where \(\Gamma\) acts by simultaneous conjugation.  Equivalently,

\[
\operatorname{Flat}_\Gamma(K_{\rm main})/\operatorname{Gauge}
\cong
\operatorname{Hom}(\mathbb Z^2*\mathbb Z/2,\Gamma)/\Gamma.
\tag{34.13}
\]

### Proof

The forest gauge fixes all five whisker transports to identity.  Because no
attaching word crosses the forest, the face equations remain on the core.
The `k` face forces \(K=1\), the commutator face forces \(AB=BA\), and the
torsion face forces \(S^2=1\).  Residual gauge at the main root is exactly
simultaneous conjugation.  Conversely, every such triple with identity
forest transports defines a flat local system.  These constructions are
inverse.  Equation (34.10) proves the corresponding unit-linear homology
invariance.  The detached component adds a parallel-section fiber but no
parameter to the main representation space.

An exhaustive census confirms the nonabelian quotient:

| \(\Gamma\) | raw triples | simultaneous-conjugacy classes |
|---|---:|---:|
| \(S_2\) | 8 | 8 |
| \(S_3\) | 72 | 19 |
| \(S_4\) | 1200 | 107 |

The full orbit-size distributions partition all raw triples exactly.

## 6. Coefficient visibility

For an additive abelian group \(A\), conjugacy and the commutator equation
are automatic.  The remaining conditions are `k=0` and `2t=0`, so

\[
\boxed{
\operatorname{Hom}(\pi_1K_{\rm main},A)
\cong A^2\times A[2].}
\tag{34.14}
\]

For \(A=\mathbb Z/n\), the number of characters is

\[
n^2\gcd(2,n),
\tag{34.15}
\]

verified exhaustively for \(2\le n\le6\).  Thus torsion-free additive
actions and integer EML deck characters retain the two free periods but
kill `t`; even cyclic coefficients can retain it.

For rational units,

\[
\operatorname{Hom}(\pi_1K_{\rm main},\mathbb Q^\times)
\cong(\mathbb Q^\times)^2\times\{+1,-1\}.
\tag{34.16}
\]

Every prime valuation forgets the sign.  In contrast, finite permutation
transport retains involutive monodromy and can remain nonabelian because no
face requires \(S\) to commute with \(A\) or \(B\).

This yields a coefficient-visibility principle:

\[
\boxed{
\text{the carrier fixes admissible relations; the coefficient category
fixes which admissible distinctions remain observable.}}
\tag{34.17}
\]

## 7. The adapters now have complementary exact roles

### ETP

The proof transports

\[
x=(01),\qquad y=(23),\qquad t=(02)(13),\qquad k=1
\tag{34.18}
\]

are flat and generate \(D_8\).  There is no fixed individual proof state,
but the transitive permutation module has a one-dimensional invariant
subspace.  This separates fixed states from invariant linear combinations.
Only invertible proof comparison enters this lane; directed repair remains
outside it.

### EML and formal action

Integer periods satisfy

\[
k=0,\qquad [x,y]=0,\qquad2t=0,
\tag{34.19}
\]

and hence form \(\mathbb Z^2\).  They may represent guarded logarithmic deck
transport or formal additive actions, but the two adapters keep their own
semantics.  Exponentiation forgets every integer deck shift.  A nonzero
closed action period remains in a formal Laurent weight and is not globally
exact.

### Factorization and roots

The flat unit character

\[
(k,t,x,y)=(1,-1,2,3)
\tag{34.20}
\]

retains free factor holonomy and a torsion sign.  Unit gauge can move

\[
(6,35)\longmapsto(30,7)
\tag{34.21}
\]

while preserving product `210` and total valuation.  The `t` loop can swap
ordered roots while their sum and product remain fixed.  Product, valuation,
and symmetric data are therefore quotient observers, not reconstructions.

### Poly incidence and fold

Poly incidence retains the based word and its placement before all of these
observers.  Fold removes only declared forest presentation redundancy and
releases one value per component.  Neither one replaces the other.

## 8. A strict information ladder

The common carrier realizes the ladder

~~~text
oriented based word
   -> presented-group class
   -> typed representation / character
   -> additive valuation or scalar shadow
   -> product, symmetric data, or selected release.
~~~

Every arrow can fail to reflect:

- `xy` and `yx` agree in a commutative character before their relation is
  remembered;
- `[x,y]` and the empty word have the same ordinary exponent boundary;
- `[t,x]` vanishes under every additive character but not in the ETP image;
- `t=-1` has zero prime valuation;
- inverse unit redistribution preserves factor product;
- a root swap preserves symmetric functions;
- forest-gauge-equivalent presentations have different raw edge transports;
- the detached component changes parallel sections without changing main
  holonomy.

No displayed scalar observer is therefore faithful on the full typed
carrier.

## 9. Object per dimension gains a proved relation-degree reading

The new carrier gives all low dimensions simultaneous, nonmetaphorical
jobs:

~~~text
0-cells  local presentations, values, proof states, or root fibers;
1-cells  oriented comparison, transport, and ordered history;
2-cells  based relations restricting admissible composite transport;
3-cells  supplied syzygies or coherences among those relations.
~~~

Dimension records relation degree; decoration records semantic type.  The
commutator face shows why both are necessary: its ordinary boundary is zero,
its based word is nonempty, its abelian character equation is automatic,
and its nonabelian representation equation is restrictive.

The existing \(H_2\cong\mathbb Z\) does not manufacture a 3-cell.  A cycle
of relations and a supplied coherence among relations are different data.
This is the exact next object-per-dimension boundary.

## 10. The three-layer unification

The synthesis can be stated without identifying the lineages:

\[
\boxed{
\begin{array}{c}
\text{presentation layer: forest paths and choices}\
\downarrow\ \text{gauge / fold}\
\text{relation layer: core cycles and attaching words}\
\downarrow\ \text{typed representation}\
\text{visibility layer: periods, proofs, roots, factors, homology, observers.}
\end{array}}
\tag{34.22}
\]

The layers are independently variable.  Changing a forest presentation
does not change core holonomy.  Changing an attaching word can change the
representation space without changing ordinary \(d_2\).  Changing
coefficients can change twisted homology without changing incidence.

This is the strongest unified conclusion so far: arranging operations in a
complex carries not one value, but a controlled hierarchy of presentation,
relations, representations, and observations.  The fold extracts the
presentation-independent core; higher incidence restricts its admissible
transport; typed adapters reveal different projections of the resulting
moduli.

## 11. Attack boundary and constructive reopenings

Twenty-five exact counterfixtures establish that acyclicity, face
disjointness, units, ordered paths, orientation, basepoint conjugacy,
flatness, coefficient type, and disconnected roots are load-bearing.  They
also expose three selective relation probes:

| relation | selective probe |
|---|---|
| `k` | killed-loop normalization |
| `[x,y]` | nonabelian incidence |
| `t²` | two-torsion / involutive monodromy |

The rejected overextensions are not permanent dead ends.  Their entry data
are now explicit:

- a fold cycle calls for spanning-tree gauge plus residual holonomy;
- a face crossing the fold calls for transported relative/groupoid
  attaching words;
- nonunits call for partial maps, relations, or correspondences;
- measure and transport call for a typed action or pairing;
- higher coherence calls for literal 3-cells or syzygies and a tested
  \(d_2d_3=0\);
- analytic approximation calls for domains, branch guards, and error
  certificates.

A standard-library reconstruction from only the frozen archive recovers all
decisive ordinary, twisted, fold, representation, cyclic-character, and ETP
values.  The finite theorem is therefore mature enough to promote.

## 12. Preferred successor frontier

The highest-value successor is a **relative fold–relator coherence**
campaign.  Construct the smallest typed 3-complex in which:

1. one attaching word crosses a declared fold forest;
2. collapsing the forest transports that word into a based groupoid
   relator rather than deleting it;
3. two relation-rewrite paths are joined by one literal 3-cell;
4. ordinary, Fox, ETP, EML/action, and factor/root adapters are compared
   before and after the relative collapse.

This would test whether the three-layer theorem extends from separated
forest/core geometry to genuine interaction between fold and higher
incidence.  It also gives object-per-dimension its first supplied
relation-among-relations witness.  Fold cycles, nonunits, continuum limits,
and analytic approximation should remain parallel reopening tracks until
that finite interaction is understood.

> **Freeze evidence, not ontology.**
