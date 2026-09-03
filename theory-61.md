# Theory 61 — Semantic ComparisonNerves and natural residual realization

Status: scoped synthesis through Work 933. Date: 2026-09-03.

Theory 60 constructed the formal comparison nerve of a witness map.  Theory
61 separates that freely generated presentation geometry from the actual
mathematics relating the witnesses, and then measures the gap between them.

The result is the first theorem in the unified program that simultaneously
organizes:

- the polynomial value quotient;
- factorization presentations and isotropy;
- ETP and Work2 proof cells;
- EML branches and observer quotients;
- nested and relative folds;
- object-per-dimension;
- refinement and base change;
- stable residuals;
- solid coefficients and inverse towers; and
- an actual perfectoid `v`-descent microcase.

The central object is not one ontology.  It is a typed comparison map with a
functorial residual.

> **Freeze evidence, not ontology.**

## 1. Formal presentation geometry

Let

\[
w:W\longrightarrow T
\]

be a finite witness map.  Define the fibrewise chaotic, or codiscrete,
category `Codisc_T(W)` to have objects `W` and exactly one arrow between any
two objects over the same target.  A composable string of `n` arrows is the
same thing as an `(n+1)`-tuple in one fibre.  Therefore

\[
\boxed{
N_n(\operatorname{Codisc}_T W)
=W^{\times_T(n+1)}.}
\tag{61.1}
\]

Thus the formal object introduced in Theory 60 is exactly

\[
\boxed{
\mathsf{ComparisonNerve}(w)
=N(\operatorname{Codisc}_T W).}
\tag{61.2}
\]

This is a theorem about the formal envelope, not about semantic proof
transformations.  It says that the Cech tuple is the address at which a
comparison would live.  It does not say that a chosen mathematical theory
supplies that comparison.

The distinction is load-bearing.  A formal pair `(a,b)` can exist whenever
`w(a)=w(b)`, while an ETP rewrite, Work2 history, branch continuation,
factorization move, or geometric morphism between `a` and `b` may still be
absent.

## 2. Actual comparison data

An actual comparison chart is a category, groupoid, partial incidence
object, or higher mapping object `G`, together with

\[
\operatorname{Ob}(G)=W,
\qquad
q:G\longrightarrow\operatorname{Codisc}_T(W).
\tag{61.3}
\]

Every actual arrow maps to the unique formal arrow with the same endpoints.
For a strict category this induces

\[
N(G)\longrightarrow\mathsf{ComparisonNerve}(w).
\tag{61.4}
\]

The normalized augmented nerve of `G` records four different phenomena:

\[
\begin{array}{c|l}
H_{-1}&\text{targets with no actual witness},\\
\widetilde H_0&\text{disconnected components of witnesses},\\
H_1&\text{parallel-arrow, proof-loop, or isotropy classes},\\
H_d,\ d\ge2&\text{higher comparison topology and missing coherence}.
\end{array}
\tag{61.5}
\]

Linear homology is an obstruction observer, not a classifier.  A directed
interval and a chaotic two-object groupoid are both acyclic, yet one is not
invertible and the other is.  Conversely, the one-object groupoid `C_2` has
nonzero `H_1` and `H_2` over `F_2` in the tested range, while those classes
vanish over `F_3` and `F_5`; the order-two isotropy itself does not vanish.

## 3. The semantic residual triangle

Apply a compatible linear, derived, or stable realization to the composable
maps

\[
A=|N(G)|\longrightarrow
B=|\mathsf{ComparisonNerve}(w)|\longrightarrow
C=|T|.
\tag{61.6}
\]

Define

\[
R_{\mathrm{sem}}=\operatorname{cofib}(A\to B),
\quad
R_{\mathrm{tot}}=\operatorname{cofib}(A\to C),
\quad
R_{\mathrm{cov}}=\operatorname{cofib}(B\to C).
\tag{61.7}
\]

The octahedral cofiber calculus gives

\[
\boxed{
R_{\mathrm{sem}}
\longrightarrow R_{\mathrm{tot}}
\longrightarrow R_{\mathrm{cov}}
\longrightarrow\Sigma R_{\mathrm{sem}}.}
\tag{61.8}
\]

Equation (61.8) is the semantic ComparisonNerve theorem.  It separates two
failures that the old two-term witness defect mixed together:

- `R_sem` measures comparison structure absent from, or forgotten by, the
  actual semantic chart; and
- `R_cov` measures failure of the formal witness presentation to cover its
  target.

The total defect is their extension, not their untyped sum.  If coverage is
an equivalence, then `R_tot` and `R_sem` agree.  If actual and formal
comparisons agree, then `R_tot` and `R_cov` agree.  Neither implication is
valid without its stated vanishing condition.

The finite chain result was independently reconstructed on 1,795 map pairs.
The stable formulation uses the standard cofiber calculus in a stable
infinity-category; existence of the relevant realization and colimits is a
hypothesis, not a consequence of finite matrices.

## 4. New theorem: residual transport is natural

Suppose a morphism of comparison presentations gives a commuting diagram

\[
\begin{array}{ccccc}
A&\longrightarrow&B&\longrightarrow&C\\
\downarrow&&\downarrow&&\downarrow\\
A'&\longrightarrow&B'&\longrightarrow&C'.
\end{array}
\tag{61.9}
\]

Functoriality of cofibres induces a morphism of residual triangles:

\[
\begin{array}{ccccccc}
R_{\rm sem}&\to&R_{\rm tot}&\to&R_{\rm cov}&\to&\Sigma R_{\rm sem}\\
\downarrow&&\downarrow&&\downarrow&&\downarrow\\
R'_{\rm sem}&\to&R'_{\rm tot}&\to&R'_{\rm cov}&\to&\Sigma R'_{\rm sem}.
\end{array}
\tag{61.10}
\]

The clean-room calculation checked 27,651 commuting scalar diagrams over
four fields.  More importantly, the matrix proof reveals why the law is
general: the semantic and coverage residual squares are exactly the two
assumed squares, and the total square is their composite.

This makes residual transfer substantially stronger.  It is no longer just
a number attached after a fold.  It is a functorial object transported by
base change, refinement, observer maps, and semantic adapters whenever the
corresponding squares actually commute.

## 5. New theorem: the homological sieve has an exact attachment law

Let `z` represent a nonzero class in degree `d` of a chain-level residual.
Adjoining a generator `e` in relative degree `d+1` with

\[
\partial e=z
\tag{61.11}
\]

makes `z` a boundary.  Over a field, any nonzero scalar multiple of `z` has
the same effect.  Attachments in other degrees do not supply this boundary.
Consequently,

\[
\boxed{
\text{first residual in degree }d
\quad\Longrightarrow\quad
\text{request a native cell in relative degree }d+1.}
\tag{61.12}
\]

Equation (61.12) is both more and less than the heuristic that suggested it.
It is an exact chain-complex repair lemma, verified across 28 independent
field/degree panels and formalized in Lean.  It is not an existence theorem
for a semantic cell with boundary `z`.

That boundary is precisely where discovery belongs.  The sieve tells us
which interface to inspect:

\[
\begin{array}{c|c|l}
d&\text{requested relative degree}&\text{typical question}\\
\hline
-1&0&\text{can a missing target witness be supplied?}\\
0&1&\text{is there an actual arrow joining the components?}\\
1&2&\text{is there a relation filling this proof or isotropy loop?}\\
2&3&\text{is there a coherent higher filler?}
\end{array}
\tag{61.13}
\]

This is the sharpest current form of object-per-dimension.  Dimension is
relative to a boundary problem; it is not an absolute assignment of one
mathematical species to every integer.

## 6. Ontology is selected by composition and horn data

The actual chart should be no stronger than its evidence:

\[
\begin{array}{c|l}
\text{strict category}&\text{directed arrows with unique strict composition},\\
\text{strict groupoid}&\text{every supplied arrow is invertible},\\
\text{higher mapping/Segal chart}&\text{independent proof cells or weak composition},\\
\text{partial incidence}&\text{some composites or fillers remain absent}.
\end{array}
\tag{61.14}
\]

For nerves of strict categories, inner two-horns have unique fillers.
Unique outer horns additionally characterize the groupoid behavior in the
finite probes.  Two distinct cells

\[
\alpha,\beta:(g\circ f)\Rightarrow h
\]

cannot both be represented by an ordinary strict-category nerve; they force
a mapping-space or bicategorical direction.  Homology may reveal that some
topology survives, but horn and composition data select the chart.

This is why Theory 61 keeps category, groupoid, and Segal descriptions as
local charts rather than freezing a global ontology.

## 7. Native lineage realizations

### ETP and Work2

ETP supplies actual directed arrows only for declared constructors.  The
macro/expansion and Peiffer examples become contractible two-object charts.
Three other equal-endpoint pairs remain disconnected because no constructor
was supplied.  Equality at the output is not a proof transformation.

The Work2/HDAG three-event object is stronger.  Four presentations, six
pair histories, four joint triangle histories, and one parented joint
three-event history form the complete oriented 3-simplex.  Its source
parent is part of the cell type; the same formal boundary without that
parent is rejected.  The Work2 line therefore realizes higher simplices,
not merely arrows.

### Polynomial and factorization sectors

Factorization has two orthogonal actual charts:

1. a directed category of partition refinements; and
2. an invertible groupoid generated by units, signs, and permutations.

Their common product polynomial is an observer quotient.  It proves that
all presentations have the same value, but it forgets direction and
isotropy.  With distinct roots the tested action is free and contractible.
On the repeated-root locus an order-two stabilizer appears, producing the
`C_2` coefficient signature.  This is an intrinsic ramification shadow:
the presentation fibre changes topology exactly where factors collide.  It
is not yet a divisor theorem.

Thus the poly complex becomes stronger after unification.  Its value map is
not only an evaluator; it is a quotient functor whose residual records
factorization data invisible to the polynomial.

### EML and analytic branches

For

\[
E_k(x,y)=e^x-\log_k y,
\qquad y\ne0,
\]

the branch shifts satisfy

\[
E_k-E_0=-2\pi i k,
\qquad
e^{E_k}=\frac{e^{e^x}}{y}.
\tag{61.15}
\]

The same branch witnesses give different actual ComparisonNerves under five
observers: branch-sensitive scalar equality, deck transport, retained
exponential paths, proof-irrelevant exponential output, and square-root
monodromy.  A numerical quotient may identify values while a path groupoid
retains winding or isotropy.

This turns EML's branch problem into typed comparison geometry.  The EML
operator remains a uniform analytic generator, but its domain and covering
data determine which comparison arrows exist.

## 8. Fold, refinement, and the double-complex geometry

A strict comparison functor induces a normalized nerve chain map.  The
formal ComparisonNerve also commutes degreewise with finite base change:

\[
\mathsf{ComparisonNerve}(W\times_T S\to S)
\cong
\mathsf{ComparisonNerve}(W\to T)\times_T S.
\tag{61.16}
\]

Comparison degree and presentation-refinement degree therefore form a
bisimplicial object.  Its total differential on bidegree `(p,q)` is

\[
\boxed{d_{\rm tot}=d_{\rm comp}+(-1)^p d_{\rm ref}.}
\tag{61.17}
\]

The sign is structural.  Without it, the two mixed terms add instead of
canceling; characteristic two can hide the error, while every tested odd
coefficient detects it.

The fold is now visibly nested:

- one direction composes or resolves semantic comparisons;
- one direction changes presentation or refinement;
- totalization folds both while retaining their relative degrees; and
- (61.10) transports the resulting residual.

A categorical product is a common formal refinement.  It becomes a
semantic common refinement only when paired objects, arrows, decorations,
domains, and observers are jointly admissible.

## 9. Solid realization and the infinite residual

The finite integral comparison chains are built from finite free groups
`Z^n`.  Since `Z` and its finite products are solid, their integer boundary
maps and explicit contractions form honest chain complexes in solid
abelian groups.  This is an actual coefficient realization, not merely a
dimension analogy.

It does not identify a finite free group with the solid measure object of
an infinite profinite witness space.

The separation is forced by an explicit tower.  Let

\[
A_n=\bigoplus_{k\ge n}\mathbf F_2e_k,
\]

with bonding inclusions.  Its ordinary inverse limit is zero.  In the
standard product description of `lim^1`, set `b_n=e_n`.  Solving

\[
a_n+a_{n+1}=b_n
\tag{61.18}
\]

through any finite horizon is possible, but an infinite solution forces
`a_0` to contain every basis vector, contradicting finite support.  Hence

\[
\boxed{[b]\ne0\in\operatorname{coker}\Delta=\lim{}^1 A_n.}
\tag{61.19}
\]

Finite ComparisonNerve acyclicity therefore does not commute automatically
with inverse completion.  A derived-limit residual is an additional layer
of the fold.

## 10. New realization: a split perfectoid comparison nerve

Let `X` be any perfectoid space over `Z_p`, and let

\[
U=\coprod_{i\in I}X\longrightarrow X
\tag{61.20}
\]

be the split finite `v`-cover whose components are identities.  Then

\[
U^{[n]}\cong\coprod_{I^{n+1}}X.
\tag{61.21}
\]

For a global completed-solid object `M` on `X`, every labelled restriction
is canonically `M`; identity morphisms supply every pair comparison and
every higher tuple coherence.  Thus, on the fibre of restrictions of `M`,

\[
\boxed{
N(\mathcal G_M)
\cong\mathsf{ComparisonNerve}(I\to *).}
\tag{61.22}
\]

The finite label complex has an integral extra-degeneracy contraction.  The
category-valued equivalence

\[
\mathcal D^a_{\widehat{\rm solid}}(\mathcal O_X^+)
\xrightarrow{\sim}
\operatorname{Tot}
\mathcal D^a_{\widehat{\rm solid}}(\mathcal O_{U^{[\bullet]}}^+)
\tag{61.23}
\]

is an instance of Anschuetz--Mann's sourced theorem that these categories
form a hypercomplete `v`-sheaf on perfectoid spaces.  The local calculation
does not reprove that theorem.  The paper's separate hypothesis for
identifying an affinoid sheaf category with
`D^a_hat-solid(A^+)` is also retained.

This controlled example is nevertheless decisive: the condensed-perfectoid
attachment is no longer only adjacent vocabulary.  It contains one actual
semantic ComparisonNerve whose arrows live inside the intended coefficient
category and whose totalization is the intended descent fold.

## 11. Reflectivity became degree-aware without becoming authoritative

The campaign froze 64 anonymous rows in eight families.  It retained
degrees, maps, residuals, coefficients, horn data, and guards, while hiding
lineage and theorem names.  An eighteen-production grammar evaluated 21
candidates, stored two derivations for every surviving candidate, and made
zero promotions.

It rejected three plausible mistakes before semantic review:

1. acyclic homology does not select one category/groupoid/higher ontology;
2. finite solvability does not imply vanishing derived limit; and
3. a constant output observer does not force trivial comparison topology.

The independent reconstruction then decided all eighteen requests and
caught all twenty withheld attacks.  It promoted exactly three new scoped
relations: (61.10), (61.12), and (61.22).

The reflective loop is now self-catalytic in a controlled sense:

\[
\boxed{
\text{residual degree}
\to\text{grammar request}
\to\text{native-cell search}
\to\text{new comparison map}
\to\text{richer residual data}.}
\tag{61.24}
\]

Search makes a boundary visible.  The proof layer still decides whether the
requested cell exists and what it means.

## 12. The unified theorem

The finite/stable content can be summarized as follows.

> **Semantic ComparisonNerve theorem.**  A finite actual comparison category
> over a witness map has a canonical nerve map to the formal codiscrete
> ComparisonNerve.  After any compatible stable realization, its semantic,
> total, and coverage cofibres form the natural residual triangle (61.8).
> The first surviving chain obstruction in degree `d` can be killed by a
> relative `(d+1)`-cell with the corresponding boundary, but existence of
> that semantic cell is extra data.  Strict functors, base change, and
> refinement transport this structure; observer quotients may forget it.

The statement is deliberately layered:

- (61.1)--(61.4), finite-set naturality, and the chain repair lemma are
  locally proved;
- (61.8) and (61.10) are standard stable cofiber consequences when a stable
  realization exists;
- (61.22) is locally realized on the split perfectoid label direction; and
- (61.23) is source-backed perfectoid `v`-descent.

No clause upgrades another clause's proof authority.

## 13. Consequences across the lineages

| lineage | strength gained in Theory 61 | information it must retain |
|---|---|---|
| poly complex | its evaluator is a quotient functor with a comparison residual | factorization, proof, branch, and metric fibres invisible to the polynomial |
| factorization | directed refinement and invertible symmetry become separate native charts | stabilizers and repeated-factor ramification shadows |
| ETP | declared transformations sit in the actual nerve, not merely the endpoint fibre | absent constructors and higher proof cells |
| EML | branch alternatives become observer-relative groupoids | common domains, deck paths, winding, and Jacobian guards |
| fold | comparison, refinement, and inverse-limit directions totalize as nested folds | Koszul signs and derived-limit residuals |
| object-per-dimension | relative degree predicts the boundary type needed to repair an obstruction | internal algebraic degree and semantic species remain independent |
| Work2 topology | parented histories realize actual 2- and 3-simplices | source ancestry and independent fillers |
| condensed/solid | finite comparison chains have honest solid coefficients | infinite measure objects and completion receipts |
| perfectoid | a split `v`-cover realizes an actual semantic ComparisonNerve | general-cover descent arrows and source theorem hypotheses |
| reflectivity | homological degree now guides rank-skipping grammar search | every candidate still needs native reconstruction |

The larger picture is that an arranged complex carries four simultaneous
geometries:

1. **value geometry** — what a quotient observer computes;
2. **presentation geometry** — which witnesses and factorizations realize
   that value;
3. **comparison geometry** — which actual transformations connect those
   presentations, including loops and higher fillers; and
4. **residual geometry** — what is lost under realization, coverage,
   observer quotient, totalization, or completion.

The ComparisonNerve is the local chart in which these four geometries can be
seen together.

## 14. Open frontier

The campaign closes its declared finite and split-cover scope.  The next
questions are sharper rather than fewer.

1. Construct actual comparison Segal spaces or infinity-categories for
   weak ETP/Work2 proof transformations, rather than strict finite shadows.
2. Realize `R_sem`, `R_tot`, and `R_cov` as genuine objects of completed
   solid quasi-coherent categories for nonsplit perfectoid `v`-covers.
3. Determine when totalization commutes with inverse towers, and make the
   resulting `lim^1` or higher derived-limit terms part of a universal
   residual tower.
4. Lift refinement naturality to diamonds and retain the presentation
   groupoid rather than choosing one quotient presentation.
5. Turn the repeated-factor stabilizer jump into a genuine intrinsic
   ramification or discriminant divisor in the appropriate geometric
   category.
6. Compare EML deck groupoids with algebraic root covers through a common
   sheaf-valued realization, including higher jets.
7. Extend the homological sieve beyond field-linearization to generalized
   homology theories without treating a vanishing sieve as completeness.
8. Couple metric residuals—length, angle, curvature, and distortion—to the
   semantic triangle, so a non-isometric fold retains the lost metric
   object functorially.
9. Use the global relation complex as a fibred atlas of local
   ComparisonNerves, with a geometric chart parser that proposes but never
   certifies cross-lineage cells.

Residual transfer is universal at the level of composable maps in a chosen
stable category.  What is not universal is the semantic realization functor
that places every lineage in one such category, nor the existence of cells
that kill its residuals.  That distinction is now the principal guide for
the next global-theory campaign.

> **Freeze evidence, not ontology.**
