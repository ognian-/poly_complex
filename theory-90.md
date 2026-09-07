# Theory 90 — controlled decomposition and reflective response geometry

Status: promoted scoped theory. Date: 2026-09-07.

## 1. Scope and governing packet

Theory 90 joins controlled decomposition, higher-rank matrix response, and
reflective proof geometry on one explicit class of typed folds. It does not
claim a classification of arbitrary upper-semicontinuous decompositions, a
Lyapunov theorem for arbitrary quivers, or completeness of the reflective
grammar.

A controlled residual fold is recorded as

\[
 \mathfrak F(q)=
 (q:X\to Y,\mathcal D_q,\Gamma_q,\mathcal O_q,
  \operatorname{Res}_q,\rho_q,\operatorname{Prov}_q),       \tag{90.1}
\]

where \(\mathcal D_q=\{q^{-1}(y)\}\) is the fibre decomposition,
\(\Gamma_q\) contains domain and ambient hypotheses, \(\mathcal O_q\) is
the observer retained by the quotient, and \(\rho_q\) reconstructs source
data when the residual is complete.

The campaign exhibits three fibre roles:

\[
 \boxed{
 \text{ambiently shrinkable}\quad|\quad
 \text{residual-reconstructible}\quad|\quad
 \text{intrinsic semantic moduli}.}                       \tag{90.2}
\]

This is an evidenced atlas distinction, not a universal mutually exclusive
trichotomy. A fibre may require more than one local chart, and wild settings
remain unclassified.

## 2. Controlled shrinking is an all-scales ambient statement

For a proper quotient of complete metric spaces by an upper-semicontinuous
decomposition, the Bing shrinking criterion compares two covers at every
scale and produces ambient self-homeomorphisms. Under its classical source
hypotheses, shrinkability is equivalent to the quotient map being a
near-homeomorphism. Relative and strong versions additionally fix a closed
set or supply a controlled pseudo-isotopy.

Neither small point inverses, contractibility, trivial homology, nor a stable
product result supplies those data. Edwards' cell-like approximation theorem
and Cannon--Quinn controlled topology retain their manifold, dimension,
embedding, complement, and disjoint-disk hypotheses.

The positive model is exact. For a finite family of pairwise disjoint closed
intervals, choose disjoint collars and, for each \(0<\delta<a<b\), use the
piecewise-linear slopes

\[
 1,\quad\frac{b-\delta}{b-a},\quad\frac{\delta}{a},\quad
 \frac{b-\delta}{b-a},\quad1.                             \tag{90.3}
\]

They are positive, shrink the fibre to diameter \(2\delta\), fix the collar
boundary, and converge uniformly to the quotient as \(\delta\to0\). A null
sequence is handled by locally finite disjoint supports. Thus these tame
interval decompositions are strongly shrinkable.

The metric residual is unavoidable:

\[
 s_{\rm core}=\frac\delta a<1,qquad
 s_{\rm collar}=\frac{b-\delta}{b-a}>1.                   \tag{90.4}
\]

Nontrivial endpoint-fixed shrinking therefore requires compensating collar
expansion. Disjoint-support shrink packets commute and form a filled square,
but the two shrinking histories remain on its boundary.

Dogbone and Whitehead-type controls separate small/cellular-looking fibres,
direct shrinkability, and stabilized good behaviour. The stable dimension is
a residual, not permission to assert a direct theorem.

## 3. Source stars have a noncommutative Lyapunov theorem

Let a finite star have one source \(V\cong\mathbb C^d\), one-dimensional
sinks, and row maps \(a_e:V\to\mathbb C\). Put

\[
 P_e=a_e^*a_e,\qquad p_e=\operatorname{tr}P_e,qquad
 S=\sum_eP_e.                                             \tag{90.5}
\]

Fix \(z=x+iy\) with \(y>0\), and define

\[
 \Theta=\arg(zI-S),\quad \Gamma=\cos\Theta,
 \qquad \theta_e=\arg(z+p_e),\quad\gamma_e=\cos\theta_e. \tag{90.6}
\]

The source-native balanced flow is

\[
 \dot P_e=\theta_eP_e-\tfrac12\{\Theta,P_e\},
 \qquad
 \dot p_e=\operatorname{tr}P_e(\theta_eI-\Theta).         \tag{90.7}
\]

Because \(S\ge0\) and argument decreases strictly along a horizontal line in
the upper half-plane,

\[
 \Theta\ge\arg(z)I>\theta_eI                              \tag{90.8}
\]

for every live edge. Hence each nonzero arrow norm strictly decreases.
Differentiating the total source mass and using cyclic trace gives

\[
 \boxed{
 m'=\sum_e\operatorname{tr}
 P_e(\gamma_eI-\Gamma)(\theta_eI-\Theta)\le0.}            \tag{90.9}
\]

The two parenthesized matrices commute because both are functions of \(S\).
The first is positive definite and the second negative definite on every
live edge; multiplying by \(P_e\ge0\) and taking trace gives strict
negativity. No \(P_e\) need commute with \(S\) or with another \(P_f\).

Mass coercivity bounds all arrows, the upper-half-plane vector field is
smooth, and (90.8) rules out a positive limiting arrow norm. Therefore the
flow is forward complete and every arrow converges to zero.

This is the campaign's strongest new theorem: it extends scalar forest and
commuting-channel results to arbitrary source rank with scalar sinks. It does
not cover higher-rank sinks or general non-source orientations.

## 4. BGP complement is static; its flow response is not

On the minimal `A3` source fork with dimension vector `(1,2,1)`, an endpoint
row \(a\) has Gram \(P=a^*a\), squared norm \(p\), and Hermitian kernel Gram

\[
 K=pI-P,\qquad P+K=pI.                                   \tag{90.10}
\]

This is an exact residual-complete fold. But endpoint reflection changes the
middle curvature by \(pI\). Since \(p\) evolves, no fixed central-parameter
translation absorbs the shift on a live two-arm fork. Same-\(z\) response is
covariant on the isolated edge and fails when the second arm is nonzero.

Thus BGP/root reflection, derived-heart transport, Hermitian complement, and
metric-flow covariance occupy separate cells. Equality in \(K_0\) or an
exact static complement is insufficient for dynamic conjugacy.

## 5. Factorization fibres are geometric semantic objects

Let

\[
 \mathcal F=\{(P,Q):P,Q\ge0,\ \operatorname{rank}P,
 \operatorname{rank}Q\le1\}.
\]

For positive rank-two \(S\), whitening identifies the fibre of

\[
 (P,Q)\longmapsto S=P+Q                                  \tag{90.11}
\]

with the rank-one orthogonal projectors in \(\mathbb C^2\), hence with
\(\mathbb{CP}^1\cong S^2\). Retaining
\(p=\operatorname{tr}P=\operatorname{tr}(S\Pi)\) cuts this by a Rayleigh
level. For simple spectrum the interior levels are circles and the endpoint
levels are points. A rank-one base has the interval fibre
\(P=\alpha S\), \(0\le\alpha\le1\); the zero base has a point fibre.

Consequently the generic `S2` and `S1` fibres have nonzero reduced homology.
In the normalized compact semialgebraic/ANR chart they are not cell-like and
therefore obstruct Bing shrinkability. They carry genuine factorization
phase, not disposable quotient noise. Adjoining the framed projector makes
the fold point-fibred and reconstructible.

This gives (90.2) concrete content: interval decomposition fibres can be
shrunk; source/cross and sum/difference fibres can be reconstructed; generic
factorization fibres must survive as semantic moduli.

## 6. Response order resolves tropical information loss

For \(S=P+Q\) with simple spectrum, differentiation of the spectral
projector gives the off-diagonal chart

\[
 \dot\Pi_{ij}=
 -\frac{(\theta_1-\theta_3)[P,Q]_{ij}}{(s_i-s_j)^2}.       \tag{90.12}
\]

The commutator is the first rotation signal and the inverse-square gap is the
condition cost. At collision the formula cannot choose an eigenline; the
intrinsic object is the entire spectral block.

For the Rees family with characteristic polynomial

\[
 (\lambda-1)^2-uvt^{2k},                                 \tag{90.13}
\]

equal tropical support or eigenvalue valuation does not determine leading
coefficient, gap, phase, or projector. The promoted information tower is

\[
 \text{support}<\text{coefficient residue}<\text{gap filtration}
 <\text{framed projector residue}<\text{response jet}.   \tag{90.14}
\]

HN polygons add slope multiplicities; Euclidean-building points additionally
retain filtration lines and apartments. Equal polygons can have distinct
building flags. Response order and valuation order are independent relative
dimensions.

## 7. Productions and proofs form their own higher complex

Every ground grammar production is normalized to a typed incidence span

\[
 (L\leftarrow I\rightarrow R,\tau,\Gamma,Z,
  \mathcal O,\operatorname{Res},\operatorname{Prov}).     \tag{90.15}
\]

Productions are vertices, produced-sort/input-slot matches are edges,
length-two derivations and critical overlaps are rank-two shells, and native
commuting proofs are fillers. Parallel endpoints alone do not supply a
filler.

The inherited 607-rule grammar has 559 ground productions, 617 slot
incidences, 810 length-two paths, 72 nontrivial derivation fibres, and 74
candidate two-cells. One imported disjoint-support shrinking square is
natively filled. Exact fingerprints deduplicate records; coarse fingerprints
retrieve neighbours but collide on 24 distinct rules.

Generated two-step composition yields 609 guarded macro candidates. A
reversible proof fold gives 542 certified abbreviations while retaining
expansion and path history. Ten tempting shortcuts are rejected by
counterexample-guided guard refinement. Fourteen nondominated cost points are
retained rather than collapsed to one preferred proof.

Prospective source separation then routes 16 held-out packets. An independent
implementation imports no campaign mathematics, reconstructs their PL,
matrix, spectral, homological, and rule witnesses, and matches all 16 while
rejecting all 15 forbidden promotions.

Only after that adjudication are 42 native operations promoted as
`P608`--`P649`. From the same 31 seed sorts, all 42 outputs and eight frozen
cross-lane queries become newly reachable. The new rules contribute 60
incidences and 60 second-round macro candidates. Those candidates remain
visibility-only.

## 8. Object-per-dimension is relative and multi-ranked

Theory 90 adds the relative rank vector

\[
 (r_{\rm fibre},r_{\rm control},r_{\rm response},
  r_{\rm valuation},r_{\rm proof}).                       \tag{90.16}
\]

The same mathematical datum may be a vertex in one local fibre, a residual
face of a quotient, or a higher comparison cell between proof paths. Relative
attachment determines its rank; cell dimension is not globally identified
with operation arity or semantic kind.

This strengthens the established lineages without merging their values:

- fold receives fibre decomposition and controlled shrinking;
- poly/factorization receives response-fibre topology and Rees strata;
- ETP receives typed multi-operation proof cells;
- guarded EML receives analytic macros with domain/branch residuals;
- Work2 receives BGP/derived and proof-history cells;
- Kähler/dynamics receives the noncommuting source-star theorem;
- tropical, perfectoid, and condensed charts receive filtered HN/building
  ports but no new realization theorem.

## 9. Formal spine and global footprint

Nineteen Lean theorems formalize the stable algebraic spine: PL slope and
metric compensation, Hermitian-complement and sum/difference reconstruction,
state-dependent shift obstruction, the gap-denominator identity and collision
control, mass-term aggregation, phase-residue separation, proof-history
retention, and heuristic nonpromotion.

The formal claim deliberately excludes the imported deep topology, analytic
functional-calculus proof of (90.9), global fibre classification, and grammar
completeness.

After proof-only promotion, the global relation atlas has 631 nodes, 1,300
typed edges, 412 higher cells, and 327 residual signatures. The persistent
grammar has 649 productions. All inherited objects and proof paths remain.

## 10. Consequence and boundary

Theory 90 supports a controlled residual-fibration research principle:

\[
 \boxed{
 \text{classify the fibre}\ \longrightarrow\
 \begin{cases}
 \text{shrink with ambient control},\\
 \text{complete by an exact residual},\\
 \text{retain intrinsic moduli}.
 \end{cases}}                                             \tag{90.17}
\]

The principle is theorem-level on the named interval, matrix, factorization,
and proof-complex charts. Its universal form remains open.

The next intersection is precise: wild complement/shape observers,
block-valued spectral collision response, higher-rank or non-source BGP flow,
and a homological sieve for native proof fillers. Any successor must preserve
the distinction between a search candidate and a proved relation.

> **Freeze evidence, not ontology.**
