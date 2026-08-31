# Theory 33 — incidence and twisted choice descent

Status: Work 488 theorem synthesis. Date: 2026-08-31.

## 1. The evidence boundary is now closed

Theory 32 isolated one missing datum: aggregate Work2 counts committed to a
finite graph, but did not reconstruct its placement-sensitive incidence.  A
single authorized execution of the pinned Work2-50 construction has now
turned that transient datum into the immutable archive

~~~text
evidence/work2-history-incidence-v1.json
~~~

with source commit
`a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e`, byte hash
`743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b`,
and semantic digest
`c14b727dd567b1c3d7251481a3fecc25f66fae56c35b807caf9c1553c9870dbb`.
It contains named rows for

\[
900\text{ vertices},\qquad
72\text{ disjoint edges},\qquad
436\text{ compatible edges},\qquad
157\text{ residual rows}.
\tag{33.1}
\]

The audit extension retains the source witnesses, transports, connector
schemas, proof digests, and ordered stream commitments used to reconstruct
every edge.  The emitter refuses overwrite.  Downstream mathematics reads
this archive and never invokes the old construction again.

This distinction matters.  The expensive execution was not a recurring
replay requirement; it was the one-time conversion of otherwise
unrecoverable incidence into durable evidence.

## 2. The actual Work2 carrier is a height-one star forest

Independent reconstruction gives

\[
|V|=900,\qquad |E|=508,\qquad \pi_0=392,
\qquad |E|-|V|+\pi_0=0.
\tag{33.2}
\]

The zero cycle rank is stronger than the old aggregate prediction.  Every
edge preserves its Work2 family, every edge source has outdegree one, no
vertex is both a source and a target, and there are no parallel edges.
Consequently every nontrivial component is a height-one star with a unique
center.  Its complete component-size profile is

\[
1:180,\qquad2:10,\qquad3:108,\qquad4:94.
\tag{33.3}
\]

Only eight decorated shapes occur:

| shape | count | actual role |
|---|---:|---|
| isolated generation 0 | 10 | terminal singleton |
| isolated generation 1 | 13 | terminal singleton |
| isolated generation 2 | 157 | residual side miss |
| one-choice star | 10 | one compatible source |
| two-choice star | 45 | two compatible sources |
| three-choice star | 94 | three compatible sources |
| choice/erasure vee | 54 | one edge of each kind |
| erasure vee | 9 | two disjoint sources |

The 157 residual rows are exactly the 157 isolated generation-2 vertices.
They are therefore genuine singleton components of the frozen carrier, not
unexplained discarded rows.  Removing them produces the older
productive-only shadow

\[
743\text{ vertices},\quad508\text{ edges},\quad235\text{ components},
\tag{33.4}
\]

but loses raw multiplicity `18156`.  That shadow is useful as a restriction;
it is not equivalent to the complete object.

## 3. Actual nested choice/history descent

The two edge kinds induce a canonical two-stage quotient:

\[
900\ \text{presentations}
\xrightarrow{q}
464\ \text{compatible-choice classes}
\xrightarrow{r}
392\ \text{history classes}.
\tag{33.5}
\]

The composite `rq` is exactly the component projection of the full graph.
For every oriented star edge \(e:s\to c\), put

\[
\partial e=c-s,\qquad h(s)=-e,\qquad h(c)=0.
\tag{33.6}
\]

Then \(\partial h=1-ip\) on vertices and \(h\partial=1\) on edges.  Applied
componentwise, this gives integral special contractions with dimensions

| carrier | \(C_0\) | \(C_1\) | \(H_0\) | \(H_1\) |
|---|---:|---:|---:|---:|
| compatible-choice graph | 900 | 436 | 464 | 0 |
| disjoint quotient graph | 464 | 72 | 392 | 0 |
| full graph | 900 | 508 | 392 | 0 |

The word *componentwise* is load-bearing.  The compatible graph and full
graph have reduced global \(H_0\) dimensions 463 and 391.  Neither
disconnected union is globally acyclic, and the carrier supplies 392
independent releases rather than one privileged scalar.

This is the first actual large finite realization of the nested fold that
had previously appeared abstractly.  With the selected section \(i_q\) of
the first contraction,

\[
\ker(rq)=\ker q\oplus i_q(\ker r).
\tag{33.7}
\]

Compatible edges remove alternative presentations first.  Disjoint edges
then remove a history step between the resulting choice classes.  The two
kernel layers remain typed and separately reconstructible.

## 4. Universal histories survive the first quotient

After compatible-choice contraction, the 72 disjoint edges form the retained
history alphabet.  Every one of the 464 choice classes has one terminal
port-history:

- 392 center ports carry the empty word;
- 72 source ports carry one distinct disjoint-edge generator.

Forgetting the ports yields

\[
\mathcal H_{\mathrm{Work2}}
=392\,1+\sum_{e\in E_{\mathrm{disjoint}}}e
\in\mathbb N\langle E_{\mathrm{disjoint}}\rangle.
\tag{33.8}
\]

It has 73 normalized terms and coefficient total 464.  Generation, family,
raw transport ratio, and even their strongest tested combination fail to
reflect the individual witness histories.  Thus the universal history layer
remains necessary after actual incidence is known.

## 5. Multiplicity separates into measure and transport

Let \(m(v)\) be the raw pair multiplicity retained on a Work2 vertex.  Its
generation totals are

\[
49{,}455+60{,}378+72{,}771=182{,}604.
\tag{33.9}
\]

It has two valid but inequivalent descents.

First, \(m\) is a measure.  Summing inside every quotient fiber preserves
the total `182604` through both stages.

Second, it determines an additive potential and an invertible transport:

\[
a(e)=m(t(e))-m(s(e)),\qquad
g_e=\frac{m(t(e))}{m(s(e))}\in\mathbb Q_{>0}^{\times}.
\tag{33.10}
\]

Every additive difference is positive.  Exactly five multiplicative ratios
occur:

\[
\frac32\ (90),\quad3\ (400),\quad
\frac{18}{5}\ (2),\quad9\ (6),\quad18\ (10).
\tag{33.11}
\]

Raw multiplicity is not an ordinary constant choice weight: it is
nonconstant on every one of the 203 nontrivial compatible-choice fibers, so
all 436 ordinary choice-boundary defects are nonzero.  It is instead a
parallel section of the transport in (33.10), because

\[
m(t(e))-g_em(s(e))=0
\tag{33.12}
\]

on all 508 edges.  This distinction is not terminological.  Measure
pushforward and transported release agree only on the 180 singleton
components and differ on all 212 nontrivial components.

## 6. Finite twisted choice-transfer theorem

Let \(G\) be a finite graph.  Assign every oriented edge \(e:u\to v\) a
unit \(g_e\) in a group \(\Gamma\), with
\(g_{\bar e}=g_e^{-1}\).  Choose a spanning forest and one root per
component.  If \(b_v\) is transport along the unique tree path from the
root to \(v\), the frame change

\[
g_e\longmapsto h_e=b_v^{-1}g_eb_u
\tag{33.13}
\]

has the following properties.

1. Every tree-edge transport becomes identity.
2. Every chord transport becomes the holonomy of its fundamental cycle.
3. There are \(\beta_1=|E|-|V|+\pi_0(G)\) such chord obstructions.
4. The local system is gauge-trivial exactly when every cycle holonomy is
   identity.
5. For a \(\Gamma\)-module or \(\Gamma\)-set \(M\), parallel sections on a
   connected component are naturally the holonomy-fixed elements

   \[
   M^{\operatorname{Hol}(G)}.
   \tag{33.14}
   \]

Therefore one root value determines a parallel section when it is fixed by
all holonomy.  Every root value extends exactly when the holonomy action is
trivial.  Disconnected graphs require one independent root value per
component.

For transported weights, twisted descent is

\[
(d_gw)(e)=w_v-g_ew_u=0.
\tag{33.15}
\]

After the tree gauge, this is ordinary constancy on the tree plus the chord
fixed-point equations.  Theory 32's constant-weight theorem is precisely the
identity-transport case.

The additive counterpart is equally exact.  Tree potentials kill all tree
actions and retain fundamental-cycle sums on chords, so

\[
a=\delta\phi
\quad\Longleftrightarrow\quad
\oint_\gamma a=0\text{ for every cycle }\gamma.
\tag{33.16}
\]

This relates action coboundaries and multiplicative transport without
identifying their coefficient groups.

## 7. Higher cells impose flatness relations

A graph theorem alone cannot decide a higher choice complex.  If a 2-cell
has attaching word \(r\), local-system flatness requires

\[
\operatorname{Hol}(r)=1.
\tag{33.17}
\]

All 2-cell constraints make the one-skeleton representation factor through

\[
\pi_1(X)=\pi_1(X^{(1)})/
\langle\!\langle r_1,\ldots,r_k\rangle\!\rangle.
\tag{33.18}
\]

They do not automatically make that representation trivial.  A disk kills
its boundary generator; a torus face kills only the commutator and permits
nonidentity commuting scalar holonomies.

The decisive counterexample is \(\mathbb{RP}^2\), with one loop \(a\) and
one 2-cell attached by \(a^2\).  Its ordinary rational complex has

\[
C_2\xrightarrow{2}C_1\xrightarrow{0}C_0,
\qquad(H_2,H_1,H_0)=(0,0,1).
\tag{33.19}
\]

The sign local system \(a\mapsto-1\) is flat and nontrivial.  Its twisted
complex has differentials

\[
C_2\xrightarrow{1+a=0}C_1
\xrightarrow{a-1=-2}C_0,
\qquad(H_2,H_1,H_0)=(1,0,0).
\tag{33.20}
\]

Hence ordinary reduced rational acyclicity does not imply trivial twisted
monodromy.  The coefficient system is part of the theorem, not a passive
observer.

This sharpens the object-per-dimension reading:

~~~text
0-cells  local objects, presentations, or values;
1-cells  invertible transports and comparison paths;
2-cells  attaching-word relations imposing flatness;
3-cells  coherences among admitted relations.
~~~

Dimension records relation degree.  Decoration records what the relation
means.  Neither determines the other.

## 8. The actual Work2 twisted fold

The Work2 forest has no chord holonomy.  Its ratio transport is therefore
gauge-trivial componentwise, but not literally identity in the original
frame.  For the center \(c\) of a component, define

\[
b_v=\frac{m(v)}{m(c)}.
\tag{33.21}
\]

Then \(b_c=1\), every edge gauges to identity, and the normalized section is
constant:

\[
b_t^{-1}g_eb_s=1,
\qquad b_v^{-1}m(v)=m(c).
\tag{33.22}
\]

The resulting twisted chain complex is diagonally isomorphic to the ordinary
forest complex and retains

\[
(C_0,C_1,H_0,H_1)=(900,508,392,0).
\tag{33.23}
\]

More strongly, the frame factors through the nested quotient.  If \(q(v)\)
is the compatible-choice center and \(h(v)\) the final history center, then

\[
\frac{m(v)}{m(h(v))}
=\frac{m(v)}{m(q(v))}\frac{m(q(v))}{m(h(v))}.
\tag{33.24}
\]

The additive potential factors in the same two stages.  Thus both ordinary
choice contraction and twisted coefficient release commute with the actual
nested fold, while measure pushforward remains a third, separately typed
operation.

The result is substantial but finite: the archive has no 2-cell attaching
maps.  Its 16 connector schema labels decorate edges; they do not authorize
invented fillers or Work2 holonomy relations.

## 9. Consequences across the unified lineages

| lineage | new proved strength | retained boundary |
|---|---|---|
| poly complex | actual incidence simultaneously supports nested contractions, universal histories, measures, and local systems | no scalar observer reconstructs incidence |
| fold/HDAG | one carrier realizes a choice fold followed by a history fold; transported release composes through both | 392 components do not become one global output |
| Work2 | the full 900-row object, including all residue, is now a finite exact substrate | graph archive contains no higher attaching maps |
| object-per-dimension | transport and flatness give precise 1-cell/2-cell roles | operation type is still a decoration, not dimension |
| EML | logarithmic branch change is naturally an integer deck transport; exponential evaluation is nonreflecting | domains and analytic continuation remain required |
| ETP | invertible proof comparisons can carry holonomy and higher proof cells can impose loop relations | directed repairs need not be invertible local systems |
| factorization | unit rescaling is gauge, valuations are additive, and root permutations give a monodromy port | products and valuations forget gauge/branch data |
| action/path | additive coboundary exactness and multiplicative transport share the cycle-obstruction pattern | continuum measure and limiting analysis are absent |

The common architecture is therefore richer than a single quotient:

~~~text
presentation incidence
   | contract compatible choices
   v
universal history ports
   | contract declared history edges
   v
component roots
   | choose one typed release
   +--> universal word
   +--> measure pushforward
   +--> transported parallel value
   +--> later analytic or hardware observer.
~~~

The unification lies in these composable interfaces.  It does not claim one
coefficient ontology for action, branch, proof, factor, and Work2 transport.

## 10. Promotion, refutation, and frontier

Promote into the common finite toolkit:

- canonical incidence archives with separate byte and semantic seals;
- componentwise star contractions and the actual `900 -> 464 -> 392` fold;
- port-typed universal histories after choice contraction;
- finite unit local systems, spanning-tree gauges, and cycle holonomy;
- 2-cell attaching-word flatness and coefficient-dependent twisted homology;
- separate measure pushforward and transported release;
- typed action, EML, ETP, factorization, and Work2 transport adapters.

Reject without further hypotheses:

- one global release for a disconnected carrier;
- ordinary reduced rational acyclicity as a twisted-triviality criterion;
- a zero parallel section as evidence of trivial holonomy;
- nonunit directed maps as local systems;
- ratio, generation, family, or schema observers as universal-history
  reflectors;
- deletion of the 157 residual components as semantics-preserving;
- schema names as evidence of unrecorded higher cells;
- measure pushforward and transported release as the same operation.

The highest-value successor is now sharply defined.  Export or construct a
versioned finite carrier with genuine 2-cell attaching incidence, then test
its fundamental group, flat local systems, twisted homology, and nested fold
against ETP proof loops, EML branch loops, factorization monodromy, and
action periods.  The present Work2 graph should remain the exact degree-one
base case; it should not be embellished retrospectively.

> **Freeze evidence, not ontology.**
