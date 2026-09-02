# Theory 55 — Presentation-valued residual transfer and proof-coherent reflection

Status: promoted with explicit algebraic, finite, metric, reflective, and open
clauses.

Date: 2026-09-02.

> **Freeze evidence, not ontology.**

## 1. Executive statement

Theory 54 organized the cyclic attachment residual `z^k-1` across the typed
complex.  Theory 55 shows that this was not an isolated one-generator
coincidence.  For a finite based presentation

\[
P=\langle x_1,\ldots,x_n\mid r_1,\ldots,r_m\rangle,
\tag{55.1}
\]

the fundamental common object is the **cell-indexed representation residual
section**

\[
\mathcal R_\rho(P)
=\bigl(\rho(r_i)-I\bigr)_{i=1}^m.
\tag{55.2}
\]

Fox differentiation transfers every component through the adjacent
generator residuals:

\[
\boxed{
\rho(r_i)-I
=\sum_{j=1}^n
\rho\!\left(\frac{\partial r_i}{\partial x_j}\right)
\bigl(\rho(x_j)-I\bigr).}
\tag{55.3}
\]

Equation (55.3) is valid both on and off the exact locus.  Off locus it is a
curvature/residual factorization.  Only when every component of (55.2)
vanishes may the specialized Fox operators be admitted as the appropriate
adjacent maps of a twisted chain complex.  This distinction is the central
gain of the campaign.

The resulting unification is a typed projection ladder rather than an
identification:

\[
\boxed{
\text{based relator words}
\longrightarrow
\text{Fox presentation}
\longrightarrow
\text{representation residuals}
\longrightarrow
\text{exact twisted chains}
\longrightarrow
\text{Fitting/homology/metric shadows}.}
\tag{55.4}
\]

Abelianization, finite characters, EML branch phases, ETP filling, folds,
factorization, and metric stiffness are now compatible views of this ladder,
but none is silently promoted to the whole object.

## 2. The carrier begins with based words

An attaching map is retained as a based word in the free group
`F(x_1,...,x_n)`.  Its exponent vector is only its abelian cellular boundary.
The campaign's seed pair

\[
(a^2,1),\qquad (a^2,[a,b])
\tag{55.5}
\]

has the same exponent matrix and ordinary Betti vector `(1,1,1)`, while the
second attaching word is not empty.  Thus

\[
\text{based word}\longrightarrow\text{exponent boundary}
\tag{55.6}
\]

is useful and strictly lossy.  It forgets precisely the nonabelian attaching
information that the Work2 topological line had taught the project to keep.

This makes the presentation fibre optional but structurally motivated: use
it when the question depends on attaching paths, and emit a loss receipt when
projecting to the ordinary cellular complex.

## 3. Fox transfer is the multi-relator residual theorem

In the integral group ring of the free group, the Fox fundamental formula is

\[
r_i-1
=\sum_j\frac{\partial r_i}{\partial x_j}(x_j-1).
\tag{55.7}
\]

Applying any declared representation gives (55.3), without requiring the
matrices to commute.  The campaign verified the identity both symbolically
in the exact free group ring and on noncommuting rational matrix panels.

Three levels must remain separate:

1. the word `r_i` and its based attaching provenance;
2. its full residual `rho(r_i)-I`;
3. determinants, ranks, norms, or other scalar shadows of that residual.

A nonzero singular matrix residual gives an explicit counterexample to
replacing level 2 by its determinant.  Likewise, an abelian representation
kills every commutator, while explicit `GL_2(Q)` and `S_3` representations
separate the seed words.  The representation family controls what the
residual can see.

## 4. Exactness is cellwise and stratified

For several attaching cells, filling is the intersection

\[
\boxed{
\operatorname{Fill}_\rho(P)
=\bigcap_{i=1}^m
\{\rho:\rho(r_i)=I\}.}
\tag{55.8}
\]

It is not the zero set of an aggregate product of residuals.  In the finite
ETP panels, different attachment orders have different intermediate counts
but the same terminal intersection, while the aggregate product admits false
positives, including cancellation between separately nonzero residuals.

The exactness ladder is therefore:

\[
\begin{array}{c}
\text{one residual per attaching cell}\quad \mathcal R_\rho(P)=0
\\[1mm]\Downarrow\\[-1mm]
\text{Fox operators form the declared twisted chain}
\\[1mm]\Downarrow\\[-1mm]
\text{Fitting strata and twisted homology are admitted}.
\end{array}
\tag{55.9}
\]

Fox entries can be evaluated off locus, but calling them homology there would
erase the obstruction they actually measure.

## 5. Smith and branch lattices are the abelian face

Let `A` be the integer exponent matrix, with rank `r` and nonzero Smith
invariant factors `d_1,...,d_r`.  Its finite-character kernel obeys

\[
\boxed{
|\ker(A:(\mathbb Z/N)^n\to(\mathbb Z/N)^m)|
=N^{n-r}\prod_{i=1}^r\gcd(d_i,N).}
\tag{55.10}
\]

The earlier cyclic law `gcd(k,N)` is the one-column instance.  This is a
general and inexpensive sieve, but (55.5) proves that it cannot reconstruct
nonabelian attaching words.

EML contributes a based integer winding lattice `Z^n`.  Reduction modulo `N`
and exponentiation project it to the finite-character layer.  Distinct
windings can share one phase, and exponentiation forgets integral logarithm
shifts.  The new relation is consequently

\[
\text{based EML winding}
\longrightarrow
\text{finite character}
\longrightarrow
\ker(A\bmod N),
\tag{55.11}
\]

with a declared loss at each arrow.  EML branch provenance and ETP filling
are adjacent through this projection, not identical.

## 6. Factorization becomes presentation-module geometry

Fox differentiation places a noncommutative presentation matrix between the
word carrier and the cellular boundary.  Abelianizing its coefficients gives
a Laurent-polynomial matrix; augmenting further gives the integer exponent
matrix:

\[
\boxed{
\text{free-group words}
\to
J_{\mathrm{Fox}}\in M_{m\times n}(\mathbb ZF_n)
\to
J_{\mathrm{ab}}\in M_{m\times n}(\mathbb Z[H])
\to
A\in M_{m\times n}(\mathbb Z).}
\tag{55.12}
\]

For the commutator seed, the Laurent Fox matrix retains entries invisible in
`A`.  Its determinant may record `a^2-1`, yet a single maximal determinant
still does not determine the module: lower minors and the full Fitting
filtration matter.  Exact specializations display twisted-homology jumps on
156 of 455 tested characters even though ordinary homology collides.

Factorization has therefore strengthened from factoring one polynomial
residual to studying minors of a presentation matrix.  Cyclotomic factors
remain a useful slice, while Fitting strata are the natural multi-relator
successor.

## 7. Object-per-dimension acquires relative presentation cells

Fox's product rule supplies a native relation among attaching cells.  If `D`
denotes one Fox column, then

\[
\boxed{-D(r)-rD(s)+D(rs)=0.}
\tag{55.13}
\]

The transporting coefficient `r` is essential before augmentation.  Erasing
it fails even for the small pair `(a,b)`; augmentation sends it to one and
recovers ordinary exponent additivity.

Equation (55.13) is naturally a relative higher cell whose faces are the
three attachments `r`, `s`, and `rs`.  Associativity compares the two nested
product decompositions and supplies the next coherence.  Thus relative
dimension records the level of relation being resolved:

\[
\text{generator differences}
\leftarrow
\text{relator residuals}
\leftarrow
\text{Fox columns}
\leftarrow
\text{product syzygies}
\leftarrow
\text{associativity coherences}.
\tag{55.14}
\]

This is the strongest new isolated gain for object-per-dimension: dimensions
are no longer assigned merely by ambient geometry, but by presentation depth.

## 8. Presentation transport and folds

Relator product, inverse, conjugation, and generator-coordinate changes alter
literal Fox columns through exact transport laws.  Presentation covariance
therefore means transporting witnesses, not pretending the matrices are
unchanged.

For representation folds, a generator-level intertwiner

\[
\rho(x_j)Q=Q\rho'(x_j)
\tag{55.15}
\]

propagates to every word, its residual, and every Fox coefficient.  This is a
strong sufficient descent law.  Its converse fails: selected relator
residuals or a `d_2` operator can fold while generator coefficients or the
full adjacent chain square do not.

The fold subsystem now has a typed descent ladder:

\[
\text{generator/coefficient descent}
\Rightarrow
\text{full chain descent}
\Rightarrow
\text{Fox-operator descent}
\Rightarrow
\text{selected residual descent},
\tag{55.16}
\]

where reverse arrows require separate evidence.

## 9. Metric geometry is a qualified shadow of relations

For an abelian relation matrix `A`, choose the Euclidean phase energy

\[
E_A(\theta)
=\sum_i\left|e^{i(A\theta)_i}-1\right|^2.
\tag{55.17}
\]

At every exact character,

\[
\boxed{\operatorname{Hess}E_A=2A^\top A.}
\tag{55.18}
\]

Thus the cyclic stiffness `2k^2` becomes a relation Gram matrix.  In full
column rank, Cauchy--Binet reads its squared volume as a sum of squared
maximal minors:

\[
\det(A^\top A)=\sum_I\det(A_I)^2.
\tag{55.19}
\]

This is a genuine factorization--metric bridge: the same minors controlling
rank strata control local phase stiffness after squaring.  It is also
explicitly lossy.  `A` and `-A` have the same Gram matrix, commutator data can
vanish under abelianization, Frobenius energy changes under nonunitary base
change, and near-zero energy is not exact filling.

Multiplicative rank-gap characters preserve each Fox cancellation packet
because every path in a packet has the same total gap.  Arbitrary affine
weights do not.  Metric and rank geometry therefore survive only through
named gauges and character laws.

## 10. Reflectivity becomes proof-coherent

The presentation data form an eleven-field optional fibre over the optional
Theory 54 fibre, itself over the Theory 53 base.  Twelve productions enforce
dependencies such as:

- twisted homology requires exact cellwise residuals;
- a product syzygy requires both word and Fox provenance;
- branch projection retains the based winding before reduction;
- descent records the precise level at which it holds; and
- metric formation names the rank gauge and metric frame.

Twelve one-coordinate variants remain distinct even though forgetting the
presentation fibre merges them.  The receipt records every lost field.

A blinded homological--Fitting sieve examined 226 candidates and raised seven
review requests.  Clean-room reconstruction, without importing the search,
recovered six semantic classes on 24,283 fresh panels.  Two requests were
opposite-sign forms of the same Fox product syzygy.  They were compressed
only after a verified higher proof cell witnessed multiplication by `-1`;
without that cell they remain separate.

This gives a concrete reflective law:

\[
\boxed{
\text{search makes relations visible; native reconstruction admits them;
verified higher cells alone compress their proof routes}.}
\tag{55.20}
\]

It is a local proof-coherent chart, not yet a complete higher congruence or a
global relation complex.

## 11. Consequences across the lineages

- **Poly complex:** a scalar polynomial is now one shadow of a matrix-valued
  presentation residual.  The adjacent-cell composite is meaningful off
  locus as curvature and on locus as a chain identity.
- **ETP:** multi-attachment filling is a sectionwise intersection with
  filtration provenance, preventing aggregate cancellation.
- **EML:** based windings extend from one branch integer to a lattice whose
  finite-character images feed the same abelian relation matrix.
- **Work2 topology:** attaching words and representation varieties refine
  cellular homology, while exact specializations recover twisted chains.
- **Factorization:** Fox/Laurent presentation matrices, minors, and Fitting
  strata replace reliance on one cyclotomic polynomial or determinant.
- **Object-per-dimension:** product syzygies and associativity coherences give
  genuine relative 3- and 4-level presentation objects.
- **Fold/dynamics:** coefficient intertwiners transport all word-derived
  structure; partial folds are retained as weaker strata rather than rejected.
- **Metrics:** Gram/Hessian geometry and Cauchy--Binet reveal stiffness and
  volume while exposing their orientation, gauge, and exactness losses.
- **Reflection:** the chart can discover and safely pack duplicate reasoning
  only when a proof cell is present.

The larger picture is an iterated witness fibration whose new fibre is not
merely “more invariants.”  It retains the **resolution of a residual**:
attaching provenance, its noncommutative linearization, relations among those
linearizations, and typed projections into homological, factor, branch,
fold, and metric observers.

## 12. Formal boundary

The Work 835 Lean spine contains stable algebraic consequences only.  It
proves noncommutative residual product/conjugation/inverse identities, Fox
product syzygies, cellwise multi-filling laws and an aggregate counterexample,
the Smith product formula as a typed arithmetic core, a three-by-two
Cauchy--Binet identity, exact fold descent, and safe proof-cell/witness
packing controls.  It compiles under Lean 4.33.0 with warnings as errors and
contains no `sorry`, `axiom`, or `admit`.

The file does not formalize free-group Fox calculus itself, representation
varieties, the general Smith normal-form counting proof, analytic EML
continuation, numerical searches, twisted homology, or a categorical
presentation fibration.  Those retain their general mathematical, finite
executable, analytic, metric, or open statuses.

## 13. Explicit frontier

1. Prove full Tietze covariance and formulate the presentation fibre over a
   groupoid of based presentations rather than the bounded move dictionary.
2. Extend Laurent Fox and Fitting calculations to multivariable Alexander
   modules, higher elementary ideals, and torsion-sensitive fixtures.
3. Develop noncommutative and derived coefficient systems with an explicit
   convention for left/right modules and adjacent chain maps.
4. Continue (55.14) to identities among relations, crossed modules, Peiffer
   commutators, and genuine `pi_2` information.
5. Compare EML sheaves of logarithmic branches with Fox cellular
   linearization beyond finite abelian characters.
6. Study higher-dimensional nonabelian representation varieties and their
   homology/Fitting jump loci without treating finite samples as prevalence.
7. Characterize metric limits and unitary gauge classes for matrix residual
   energies while retaining the exact zero section.
8. Generalize the single sign proof cell to a proof-coherent e-graph or
   higher congruence with critical-pair and homological sieves.
9. Test the optional fibre on external presentation corpora and computational
   workloads; current ablations are deliberately adversarial, not statistical.
10. Construct the precise indexed/Grothendieck or higher-fibrational object
    only after enough transport and descent laws have been earned.

These are reopening hooks, not frozen negative conclusions.

## 14. Evidence boundary

Theory 55 is supported by Works 817--834, eighteen new canonical evidence
archives, 238 inherited passing checks, all twenty-four preregistered attacks,
a standard-library clean-room reconstruction, and the Work 835 formal spine.
Every finite, analytic, representation, and metric statement is scoped as
stated.  No historical Work was replayed during the campaign.

