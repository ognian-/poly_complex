# Theory 75 — Partition-packet coherence and information-correct nested folds

Status: promoted scoped theory. Date: 2026-09-05.

## 1. The carrier of a nested fold is not its scalar endpoint

Let a finite loopless multigraph have boundary flag

\[
 B\subset C\subset D\subseteq V.
\]

Theory 74 expresses each boundary drop as a forest of effective grove
channels.  The present theory identifies the data needed to compose such
expressions without erasing their meaning.  There are four compatible but
noninterchangeable layers:

1. a boundary-partition packet and its seam product;
2. an ordered root-pairing packet for signed minors;
3. a coefficient fibre retaining parented factor histories; and
4. a filtration of sample observations retaining score residuals.

The central conclusion is

\[
\boxed{
 \text{nested fold coherence}
 =\text{strict semantic restriction}
 +\text{weighted history refinement}
 +\text{information residual}.}
\tag{75.1}
\]

Endpoint equality supplies only the first summand.  Each forgetful observer
has an explicitly typed kernel.

## 2. Response has a higher-partition kernel

For a boundary set \(B\), let

\[
 \mathcal Z_B(G)=\sum_{\pi\in\Pi(B)}Z^G_\pi e_\pi
\tag{75.2}
\]

be the full grove-partition packet.  The four-arm star with conductances
\(g_i>0\), and its Kron complete graph with conductances

\[
 q_{ij}=\frac{g_i g_j}{G},\qquad G=\sum_i g_i,
\tag{75.3}
\]

have identical response matrices.  Their normalized partition coordinates
agree exactly on:

- the all-singleton partition;
- one pair and otherwise singletons; and
- the all-connected partition.

Indeed the star weight is \(G\) for all singletons,
\(\prod_{i\in A}g_i\) for exactly one nontrivial block \(A\), and zero when
there are two nontrivial blocks.  The leaf-scaled Kron mesh assigns each
nontrivial block the factor

\[
 G^{-(|A|-1)}G_A^{|A|-2}\prod_{i\in A}g_i,
 \qquad G_A=\sum_{i\in A}g_i.
\tag{75.4}
\]

Thus precisely \(\binom{|B|}{2}+2\) of the \(\operatorname{Bell}(|B|)\)
coordinates are response-visible in this positive family.  Equality of
response, even together with the rooted total and every absolute pair total,
does not reconstruct general higher partitions.

Circular planarity is a real extra guard, not a conflicting ontology.  On
the tested four-port Y--Delta chart the complete normalized noncrossing
packet is response-determined, the crossing coordinate vanishes, and one
compulsory leaf restores absolute scale.

## 3. Boundary packets form a graded seam algebra

For a partition \(\pi\) put

\[
 r(\pi)=|B|-|\pi|.
\]

Define a product on the free partition module by

\[
 e_\pi\star e_\sigma=
 \begin{cases}
 e_{\pi\vee\sigma},&
 r(\pi\vee\sigma)=r(\pi)+r(\sigma),\\
 0,&\text{otherwise}.
 \end{cases}
\tag{75.5}
\]

The rank equality says exactly that gluing the two forests along their common
boundary creates no seam cycle.  Consequently \(\star\) is commutative,
associative, and graded; for edge-disjoint graphs meeting precisely in their
boundary,

\[
 \mathcal Z_B(G_1\cup_B G_2)
 =\mathcal Z_B(G_1)\star\mathcal Z_B(G_2).
\tag{75.6}
\]

Pair atoms generate the whole algebra but are not closed under it.  This is
the precise sense in which pair response is locally generative yet globally
insufficient.  A Bell-sized packet is a universal reference receiver, not a
requirement to materialize every coordinate.

## 4. Stability stops at a typed boundary

Identifying all boundary roots turns a boundary-rooted forest into a
spanning tree of a contracted multigraph, bijectively and with labelled edge
occurrences preserved.  Its generating polynomial is therefore a graphic
matroid basis polynomial.  On nonempty positive support it is real stable
and strongly Rayleigh.

An arbitrary marked partition need not have matroidal support.  The smallest
audited obstruction has

\[
 Z=x_0x_1+x_0x_2+x_0x_3+x_1x_2,
 \qquad \Delta_{12}=x_0(x_0-x_3),
\tag{75.7}
\]

and has positive edge covariance at a positive specialization.  Rooted
forest stability hence does not descend through an untyped marked-partition
observer.  Positivity of Fisher information is much weaker than negative
dependence.

## 5. Direct and staged folds meet over coefficient fibres

For a two-step boundary flag, expand both the direct and staged Theory 74
formulas over labelled original-edge occurrences.  The direct side contains
a retained-rooted forest and an intermediate-rooted forest.  The staged side
contains an outer rooted tree whose edges are replaced by marked groves.
Their unions are generally cyclic or repeat edges, so there is no canonical
``take the union'' forest.

Both expansions nevertheless have the same coefficient over every original
edge-exponent monomial \(\mu\).  If their common fibre has size \(c_\mu\),
there are two exact refinements:

- any fixed order gives a monomial-preserving integral bijection; and
- the complete bipartite fibre, with every cell weighted \(1/c_\mu\), has
  unit pushforward to either side and is equivariant under independent
  relabellings.

For \(m\) equal expansions the complete multiway fibre has weight
\(c_\mu^{-(m-1)}\).  This is the higher associator.  It preserves the common
edge monomial while retaining every parented factor history.

On the campaign wheel the two expansions have \(495\) states each and
\(268\) coefficient fibres.  The symmetric two-way filler has \(1{,}169\)
cells; the direct, staged, and reversed-staged expansions have a common
\(3{,}597\)-cell three-way filler.  These counts witness the construction;
they are not its definition.

## 6. The semantic endpoint is strictly functorial

A boundary partition survives restriction \(D\to C\) when every component
meets \(C\); it then maps by restricting its blocks.  These configuration
maps compose literally:

\[
 \operatorname{res}_{D,B}
 =\operatorname{res}_{C,B}\operatorname{res}_{D,C}.
\tag{75.8}
\]

Their linear pushforwards send the full packet on \(D\) to the native packet
on \(B\).  Thus full partition packets form a strict contravariant
boundary-forgetting functor.  The coefficient fillers supply coherent
comparisons between factorized presentations of this strict endpoint.

Deletion, exponent-stratum restriction, and total formal differentiation
commute because the fillers preserve total original-edge exponents.
Factor-coloured contraction does not: local switches must recolour parent
history.  Contraction that merges distinct boundary labels additionally
requires an explicit quotient partition.

## 7. Ordered root pairings are the orientation lift

Let \(P,Q\) be equally long ordered boundary tuples.  An all-minors forest
pairs the deleted row roots with the deleted column roots componentwise.  Its
sign is

\[
 (-1)^{\sum\operatorname{pos}(B\setminus P)
       +\sum\operatorname{pos}(B\setminus Q)}
 \operatorname{sgn}(\pi_F).
\tag{75.9}
\]

Forgetting row roles, column roles, or order can merge contributions of both
signs.  An ordinary partition packet therefore cannot serve as the universal
receiver for oriented higher minors.

For a symmetric response matrix \(\Lambda\), the row span

\[
 \operatorname{rowspan}[I\mid\Lambda]\in\operatorname{Gr}(n,2n)
\tag{75.10}
\]

is Lagrangian for the standard symplectic form.  Every graph-chart Plücker
coordinate is a shuffle-signed response minor and hence an ordered
root-pairing numerator divided by the rooted-forest denominator.  This is a
single electrical--forest--Grassmannian object, not an analogy among three
separate examples.

## 8. All oriented minors fold strictly at their semantic address

For \(B\subset C\), dropped tuple \(D=C\setminus B\), and ordered tuples
\(P,Q\subset B\) of equal size, let \(\Omega_B(P,Q)\) denote the signed
all-minors forest numerator.  Then

\[
 \boxed{\Omega_B(P,Q)=\Omega_C(PD,QD)}
\tag{75.11}
\]

and, where the denominator is invertible,

\[
 \boxed{
 \det\Lambda_B[P,Q]
 =\frac{\det\Lambda_C[PD,QD]}{\det\Lambda_C[D,D]}.}
\tag{75.12}
\]

The polynomial identity is promotion of the dropped roots from boundary to
interior.  The rational identity is the bordered-minor Schur formula.
Nested flags therefore compose literally at ordered incidence addresses.
Reversing both dropped orders cancels; reversing only one introduces the
permutation sign.

## 9. Fixed coefficient refinement is an information isometry

Normalize the symmetric coefficient filler to a probability distribution and
use edge-log parameters.  The score is the total exponent vector \(\mu\),
which is constant on every coefficient fibre.  Hence joint, direct, staged,
and terminal-monomial observers have the same Fisher metric:

\[
 g_{\rm joint}=g_{\rm direct}=g_{\rm staged}=g_{\mu}.
\tag{75.13}
\]

The filler is therefore an information isometry for the polynomial semantics
it compares.  If first-layer incidence history is also observed, the direct
observer remains sufficient while staged and terminal observers lose a
positive-semidefinite conditional-covariance residual.  On the wheel this
residual has rank five and vanishes on the semantic edge block.

Its terminal-measurable history kernel is generated by

\[
 h_{01},\qquad h_{12},\qquad
 h_{23}+h_{30}+h_{04}+h_{14}+h_{24}+h_{34}.
\tag{75.14}
\]

The first two directions follow from root exclusion and the last from fixed
tree degree.  The remaining five independent history contrasts are genuine
information discarded by the semantic observer.

## 10. A fixed observer flag has orthogonal score residuals

For fixed observations \(X\to Y\to Z\to W\), conditional expectations are
orthogonal projections in score \(L^2\).  Therefore

\[
 S_X-S_W=(S_X-S_Y)+(S_Y-S_Z)+(S_Z-S_W)
\tag{75.15}
\]

with pairwise orthogonal increments, and

\[
 g_X-g_W=(g_X-g_Y)+(g_Y-g_Z)+(g_Z-g_W).
\tag{75.16}
\]

On the explicit wheel chain

\[
 495\longrightarrow268\longrightarrow122\longrightarrow11,
\tag{75.17}
\]

the adjacent residual ranks are \(5,10,12\).  Their ranks do not add because
the metric ranges overlap; only the score increments are orthogonal.  No
unqualified additive statement follows for third cumulants or curvature.

## 11. A moving fold needs its transition jet

If the observer kernel itself depends on the parameter,

\[
 q_\theta(x,y)=p_\theta(x)K_\theta(y\mid x),
\]

write \(S_K=\partial_\theta\log K_\theta(Y\mid X)\).  Then

\[
 S_{XY}=S_X+S_K,
 \qquad S_Y=E[S_X+S_K\mid Y],
\tag{75.18}
\]

and the exact metric correction is

\[
 \boxed{
 g_X-g_Y
 =E\operatorname{Cov}(S_X+S_K\mid Y)-E[g_{K\mid X}].}
\tag{75.19}
\]

Ordinary data processing is the fixed-kernel face \(S_K=0\).  With a moving
kernel, endpoint metrics may agree by cancellation or the output metric may
even be larger.  Thus endpoint isometry is not sufficiency unless the
transition jet is controlled.  The coefficient filler above is safe because
\(1/c_\mu\) is parameter independent; normalized Schur and grove-mixture
transitions generally are not.

## 12. Object-per-dimension receives four independent axes

The address of a typed object is refined to

\[
 O(D;a,b,e,q,r;j,p,k,m,s,o,\rho,c,f,t
   \mid C;\Gamma,\gamma,H),
\tag{75.20}
\]

where \(\rho\) is partition rank, \(c\) is coupling-simplex dimension,
\(f\) is coefficient-fibre multiplicity data, and \(t\) is transition-jet
order.  They are independent of support dimension, operation arity,
chain/coherence degree, analytic jet order, parameter rank, information
order, minor rank, boundary-drop rank, orientation, coefficient ring, guards,
deformation germ, and parented history.

Forgetting any axis is a morphism with a named residual, not an identification
of the source and target ontologies.

## 13. Consequences across the unified lineages

- **Poly complex.**  A polynomial identity now carries a compositional
  partition algebra, a strict restriction functor, and coefficientwise
  higher fillers rather than only a scalar face sum.
- **Factorization.**  Direct and staged factorizations are related by explicit
  fibres; order-dependent bijections and label-natural weighted couplings are
  separated.
- **Fold.**  A fold transfers deleted relative rank into grove channels and
  composes through strict endpoints plus coherent parent histories.
- **ETP/Work2.**  The associator, deletion square, ordered-minor square, and
  transition jet are genuine higher proof cells with occurrence receipts.
- **Object-per-dimension.**  Partition rank, drop rank, minor rank,
  orientation, coupling dimension, fibre multiplicity, and history have
  different laws and cannot be totalized together.
- **Metrics.**  Fixed semantic refinement is isometric; history forgetting
  has a conditional-covariance divisor; moving observers require a signed
  transition correction.
- **EML.**  Uniform elementary-function trees can use the same coefficient
  and history architecture, but logarithmic domains, branches, and moving
  analytic jets remain additional guards.  No EML completeness claim is
  imported into the grove theorem.
- **Kähler, condensed, and perfectoid ports.**  The Lagrangian response graph
  and information metric are concrete adjacent charts.  At present,
  completion transports proved coefficient identities only; no geometric or
  conjectural conclusion is inferred without a new adapter.

## 14. Reflection is generative but not authoritative

The successor atlas retains every proof route and every negative residual.
Its executable grammar checks ordered occurrences, multiplicity,
composability, boundary signatures, and guards.  Constructor-guided held-out
search found unseen four-valent grove separators and a second Fox direction
with fewer exact queries than generic adaptive or breadth-first scans.

These gains show that the global relation complex can propose where to look.
They do not turn ranking into proof.  Theory 75 was admitted only after an
independent implementation reconstructed the partition algebra, response
kernel, signed minors, Plücker relations, fold identities, coefficient
filler, history residual, and moving-kernel correction, and after five guard
deletions failed as predicted.

## 15. Promoted theorem and open frontier

The promoted scoped theorem is:

\[
\boxed{
\begin{minipage}{0.88\linewidth}
For finite loopless multigraphs, full boundary-partition packets compose by
the rank-additive seam algebra and restrict strictly along boundary flags.
Every pair of equal direct and staged forest expansions has an ordered
coefficient-fibre bijection and a label-natural weighted common refinement;
multiway refinements give coherent higher fillers. Ordered root pairings lift
all response minors and fold strictly along the same flags. On positive
fixed coefficient refinements, semantic Fisher information is preserved and
every loss caused by forgetting history is an exact conditional-covariance
residual. Parameter-dependent refinement requires the transition-score term
of (75.19).
\end{minipage}}
\tag{75.21}
\]

The next frontier is not to enlarge this statement rhetorically.  It is to
construct a **singular oriented partition packet** in which Schur pivots may
vanish, response becomes a linear relation, and coefficient fibres meet
higher score/cumulant operations.  The open label-natural local switching
algorithm, marked-partition stability classification, and higher-cumulant
coherence remain visible ports.

> **Freeze evidence, not ontology.**
