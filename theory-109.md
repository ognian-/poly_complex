# Theory 109 -- residual relifts and second-order descent

Status: scoped unified theory for Works 2535--2597. Date: 2026-09-10.

## 1. The residual-relift principle

Theory 108 located the first observer that ceases to reflect a presentation.
Theory 109 adds the converse question: what data are needed to lift an
observed object back through that loss? In every tested receiver, a useful
descent packet has four separately typed coordinates

\[
 \mathcal D(F)=
 (F,\;\mathcal L_F,\;\operatorname{Lift}(F),\;J^{\geq 1}F),
 \tag{109.1}
\]

where \(\mathcal L_F\) is a graded or static loss, the lift coordinate is a
choice/obstruction fibre, and \(J^{\geq1}F\) records response beyond the
value shadow. None is automatically determined by the other three.

The **Residual-Relift and Second-Order Descent Principle** is:

> A forgetful map may be composed as a conservative adapter only after its
> first lost coordinate, its space of compatible relifts, and the response
> order required by the target question have all been retained. A section is
> data, not an inverse; a vanishing obstruction proves existence, not
> canonicity; and heuristic visibility never supplies either.

This is a theorem schema realized by the receivers below. It does not assert
that modules, spaces, solid objects, quiver presentations, and Work2 cells
belong to one category.

## 2. One occurrence fibre realizes all four coordinates

Let \(q:\mathbb R^n\to\mathbb R^b\) sum occurrence coordinates over ordered
blocks of sizes \(m_1,\ldots,m_b\). When the block masses are invertible, put

\[
 H=\operatorname{diag}(m_1^{-1},\ldots,m_b^{-1}),\qquad
 s=q^TH,\qquad P=sq,\qquad K=I-P.                 \tag{109.2}
\]

Then \(qs=I\), \(P\) is the orthogonal projector onto block-constant
occurrences, and \(K\) projects onto \(\ker q\). The section \(s\) is both
the unique within-block permutation-equivariant relift and the metric
adjoint. Without its unit hypothesis, sections still form an affine

\[
 \operatorname{Hom}(\mathbb R^b,\ker q)\text{-torsor},               \tag{109.3}
\]

when they exist, but no natural symmetric choice follows.

Over a DVR with uniformizer \(\pi\), replacing each occurrence by
\(R/(\pi^r)\) gives the graded lost packet

\[
 L_{q,r}(z)=(n-b)(1+z+\cdots+z^{r-1}).             \tag{109.4}
\]

It is additive under nested coarsening. Its total value is the lost DVR
length, its specialization to thickness one is the lost zeroth-Fitting
valuation, and its degree-zero coefficient is

\[
 [z^0]L_{q,r}=n-b=\operatorname{rank}K.             \tag{109.5}
\]

The dual-number control shows why this is a graded theorem rather than an
unqualified Fitting theorem: ordinary \(\operatorname{Fitt}_0\) can collapse
on a nonregular base.

For a smooth label map \(f:\mathbb R^b\to\mathbb R^b\), define the occurrence
realization \(\widehat f=s\circ f\circ q\). If

\[
 R_f=Df^THDf-H,
 \qquad S_f[w]=D(R_f)[w],                            \tag{109.6}
\]

then native calculation gives

\[
 \boxed{R_{\widehat f}=q^TR_fq-K},\qquad
 \boxed{S_{\widehat f}[u]=q^TS_f[qu]q},              \tag{109.7}
\]

and

\[
 D^2\widehat f[u,v]=sD^2f[qu,qv].                   \tag{109.8}
\]

Thus \(-K\) is the static metric debt of folding; nonlinear label response
pulls back independently. Equation (109.5) is not a declaration that metric,
Fitting, and ETP objects are identical. It is an exact adapter equality among
three observers of this one fibre.

## 3. Second order is the first unavoidable nonlinear layer

For smooth composable maps \(f,g\), with \(A=Df\), the metric response obeys

\[
 S_{g\circ f}[u]=S_f[u]+A^TS_g[Au]A
 +F_u^TR_gA+A^TR_gF_u.                              \tag{109.9}
\]

The final two terms couple the inner Hessian to the outer metric residual.
Dropping them is valid only under an explicit guard, such as outer local
isometry or inner affinity to second order. Replacing ordinary derivatives
by \(\nabla df\) gives the covariant form; curvature enters through the Gauss
equation only under its isometric-immersion hypotheses.

The EML macro

\[
 E(t,E(t,1))=e^t-t                                  \tag{109.10}
\]

has jet \((1,0,1)\) at zero. It is therefore indistinguishable from a
constant at first order and visible at second order. This gives the EML,
ETP, metric, and factorization lines a common reason to retain response
order without making EML itself a differential primitive.

## 4. Topological relifts retain choices after the obstruction vanishes

The native strong-matching calculation gives

\[
 SM(C_{14})\simeq S^6\vee S^7\vee S^7.              \tag{109.11}
\]

Each of the fourteen root links is \(SM(P_{12})\simeq S^5\). Since the spine
is 5-connected, all fourteen attaching maps are nullhomotopic, and the full
relative strategy complex has absolute type

\[
 R_{14}\simeq\bigvee_{15}S^6\vee\bigvee_2S^7.       \tag{109.12}
\]

This closes the absolute homotopy question left by Theory 108. It does not
collapse the space of chosen nullhomotopies. The homotopy fibre of the
attachment map is the topological analogue of (109.3): obstruction
vanishing and relift choice occupy consecutive semantic ranks.

## 5. Nonexistence can be the exact native Work2 result

The frozen Work2 fragment has 41 route generators, 54 native face relations,
and cycle lattice \(\mathbb Z^{14}\). Fourteen private-chord co-observers are
the dual basis. Consequently no composite of the frozen native faces fills a
nonzero unit-exchange packet. The proposed MateUX constructor becomes
semantically viable only after adding its missing triangle and
pseudonaturality 3-modifications to the source theory.

This is not a failure to discover a constructor. It is a sharp
nonreflection theorem in the stated native registry, together with the exact
boundary data a future source-native enhancement must provide.

## 6. Completion changes the receiver without erasing the residual

The free solid measure object on \(\mathbb Z_2\), followed by derived
2-completion, yields

\[
 \Lambda=\mathbb Z_2[[\mathbb Z_2]].                 \tag{109.13}
\]

Unlike the ordinary free algebraic group ring, this receiver contains the
compatible unbounded-support measure. Its derived completed base change into
the sourced solid/perfectoid setting preserves the relevant
\(v\)-hyperdescent statement while retaining mod-two Tor. Thus completion is
a receiver change with an explicit comparison span, not a license to delete
support or derived sidecars.

## 7. Kähler presentation change has an element-valued residual

For the presentation algebra in Section 5.2 of
Haiden--Katzarkov--Kontsevich--Pandit,
[*Towards Categorical Kähler Geometry*](https://arxiv.org/abs/2609.00978v1),
adjoining an arrow \(c\) with relation \(c=p\) changes the moment list after
elimination by

\[
 \delta=[p,p^*].                                    \tag{109.14}
\]

If \(m'=Um\) for an invertible matrix \(U\), the old and new moment ideals
agree. Mere membership of \(\delta\) in the old ideal is one-sided and is not
enough.

A source-native sector goes further. Adjoin \(k\) relation-equal copies of
every arrow. The total moment vector becomes

\[
 \mu_{P^{(k)}}=(k+1)\mu_P,                           \tag{109.15}
\]

so

\[
 B(P^{(k)},(k+1)\theta)\cong_*B(P,\theta).           \tag{109.16}
\]

At \(\theta=0\), this is an identity-metric, rank-changing presentation move
for the same \((A,\theta)\), and it descends through all Hilbert
representations to the source-appropriate universal or pro-\(C^*\)
completion. Individual arrow commutators may be nonzero and cancel only in
the global moment vector. Partial duplication and fixed nonzero weight give
the hostile controls. This proves a new zero-weight uniformly balanced
sector of Conjecture 5.8, not the full conjecture.

## 8. Reflection has discovered a relation, not certified one

The prospectively frozen six-operation chart retains all 1,957 partial
permutations: 76 type-correct routes and 1,881 first failures. The primary
candidate first appears at depth five, with 24 routes. A stricter ledger
endpoint has four depth-six routes, while two deliberately ill-typed targets
remain invisible.

After scores and schedules were discarded, independent matrix calculation
proved (109.7)--(109.8) for every ordered occurrence partition. A separate
standard-library reconstruction checks 255 partitions through size eight,
729 scalar second-jet panels, finite topology, completed measures, Kähler
balance, Work2 observers, and restart mixtures. The Lean spine formalizes the
stable algebraic identities. Reflection therefore has demonstrated useful
depth sensitivity, while native proof remains the sole promotion path.

## 9. Aggregate theorem

### Residual-Relift and Second-Jet Descent Theorem

Across the nine declared receivers of Works 2535--2597:

1. graded occurrence loss is a nested cocycle and controls DVR Fitting
   multiplicity;
2. occurrence sections and null attachments form guarded choice fibres, not
   inverses to forgetting;
3. nonlinear metric response composes with an exact second-order interaction
   residual;
4. the occurrence relift splits static projector debt from pulled-back label
   response, with the common rank equality (109.5);
5. the fourteen \(n=14\) root attachments are null and give (109.12), while
   their choices remain higher data;
6. the frozen Work2 registry has an exact \(\mathbb Z^{14}\) obstruction;
7. completed solid/perfectoid transfer retains unbounded support and Tor;
8. uniform balanced redundancy proves the scoped Kähler comparison
   (109.16); and
9. restart-safe visibility and exhaustive higher search can expose a new
   composite, but cannot promote it.

Each clause is receiver-typed. Their unification is the common descent
architecture (109.1), not an ontological identification.

## 10. Consequences for the older lineages

- **Poly and factorization:** coefficient collection now has graded
  multiplicity and projector witnesses, rather than only polynomial value or
  radical support.
- **ETP:** quotient, address kernel, symmetric relift, and metric adjoint form
  one guarded package which extends naturally to finite arity.
- **EML:** tree folding retains stationary-but-nonlinear computation through
  second jets; domains and branches remain independent guards.
- **Fold:** a fold now has loss, a relift torsor, static metric debt, and
  higher response, all compositional at their correct ranks.
- **Object per dimension:** an attachment, its vanishing class, and a chosen
  nullhomotopy are different-dimensional objects; (109.12) is the first
  absolute large-instance payoff.
- **Work2:** higher semantic incidence now specifies exactly which native
  3-dimensional coherence is missing.
- **Completed geometry:** solid/perfectoid comparison is an actual receiver
  edge, not an analogy.
- **Kähler geometry:** presentation independence gains a non-Parseval,
  globally balanced generator and an exact commutator residual.
- **Reflectivity:** higher grammar composition has a clean example of a
  theorem first made visible at depth five and then reconstructed without the
  search machinery.

## 11. Honest frontier

The theorem does not yet provide non-DVR graded transport, canonical
nonunit relifts, coherent higher choice fibres, third and higher covariant
response, chosen nullhomotopy moduli, a source-native Work2 MateUX
constructor, a general completed solid/perfectoid comparison, full Kähler
Conjecture 5.8, or a stochastic law for the real evolving atlas. These are
the eight typed successor fronts, not defects to be hidden by a broader
claim.

Evidence: [Theory 109 and atlas certificate](evidence/Residual-relift-second-jet-promoted-atlas-v1.json).

> **Freeze evidence, not ontology.**
