# Theory 32 — finite history–choice–transfer descent

Status: Work 477 theorem synthesis. Date: 2026-08-30.

## 1. The new common object

The Stable-Choice campaign left two adjacent structures:

1. a cellular complex of alternative presentations and their comparisons;
2. a coefficient-typed fold over finite paths.

The History–Transfer Descent campaign identifies the object between them.
For a finite directed carrier with edge alphabet `E` and a finite declared
history family (for example an acyclic source/target sector or a fixed
horizon), define

\[
\mathcal H(G)=\sum_{\gamma}\gamma\in\mathbb N\langle E\rangle,
\tag{32.1}
\]

where each path is its ordered edge word and its coefficient is its
multiplicity.  This free noncommutative semiring is the universal finite
history object.  It is stronger than any one scalar path fold.

Every edge assignment `E -> A` into a semiring `A` extends uniquely to

\[
\operatorname{ev}_A:\mathbb N\langle E\rangle\to A.
\tag{32.2}
\]

Boolean reachability, tropical minimum, finite nonnegative weights, complex
amplitudes, and formal action sums are therefore typed shadows of one object,
not unrelated evaluations.

On the two-route fixture,

\[
\mathcal H=\texttt{sa}\,\texttt{at}+
\texttt{sb}\,\texttt{bt},
\tag{32.3}
\]

and the four established observers give

\[
\texttt{true},\qquad2,\qquad1,\qquad0.
\tag{32.4}
\]

The last value is destructive interference, not absence.  Deleting the
second route is invisible to the Boolean and tropical observers but visible
universally, probabilistically, and complex-linearly.

## 2. Histories and choices are different quotients

Let `H` be a finite set of declared history words.  Suppose every history
`h` has a nonempty finite cellular choice fiber `K_h`: its vertices are
presentations or proofs of that same history and its cells are declared
comparisons and coherences.  If

\[
\widetilde H_*(K_h;\mathbb Q)=0,
\tag{32.5}
\]

the Stable-Choice theorem gives a special deformation retract.  Summing over
histories gives

\[
p:\bigoplus_{h\in H}C_*(K_h;\mathbb Q)
\rightleftarrows \mathbb Q[H]:i.
\tag{32.6}
\]

For any linear coefficient observer

\[
\omega:\mathbb Q[H]\to A,
\tag{32.7}
\]

the source-level weighted release is

\[
W=\omega p.
\tag{32.8}
\]

It annihilates the choice kernel and is independent of the selected section.
Conversely, on a connected choice fiber, a degree-zero weight descends
through the augmentation exactly when it annihilates every edge boundary,
equivalently when it is constant on vertices.

This yields the campaign's central rule:

\[
\boxed{\text{quotient presentations inside a history; add distinct histories.}}
\tag{32.9}
\]

It prevents a subtle multiplicity error.  In the exact three-history panel,
the histories have actions `2,3,2` and choice-fiber sizes `3,2,1`.  Correct
descent gives

\[
2q^2+q^3,
\tag{32.10}
\]

whereas summing presentation vertices gives the incorrect

\[
4q^2+2q^3.
\tag{32.11}
\]

Equal scalar weights still do not authorize a comparison cell.  Two
different action-two histories have the same Laurent shadow, but their
universal boundary is the nonzero difference of history basis vectors.

## 3. Rectangular presentation descent

Let `R` be `m x n` and `S` be `n x m`.  The products

\[
A=RS,\qquad B=SR
\tag{32.12}
\]

encode two presentations of the same alternating closed histories.  The
strongest correct theorem has three coefficient tiers.

### 3.1 Arbitrary semirings and ordered histories

The literal traces of `A^k` and `B^k` need not agree in a noncommutative
semiring: one is rooted on an `R` interface and the other on an `S`
interface.  Their closed words agree after cyclic rotation.  Thus equality
holds in the cyclic-word quotient or after applying a cyclic trace target.

### 3.2 Commutative semirings

If coefficients commute, cyclic rotation is invisible and

\[
\operatorname{tr}(RS)^k=\operatorname{tr}(SR)^k,
\qquad k\ge1.
\tag{32.13}
\]

The exact `2 x 3` symbolic fixture has `6,36,216` closed histories in periods
one through three.  Exhausting all `4096` binary rectangular pairs confirms
equation (32.13) over natural, Boolean, and tropical coefficients for periods
one through four: `49,152` equalities.

### 3.3 Commutative rings

Sylvester's identity gives

\[
\det(I_m-tRS)=\det(I_n-tSR).
\tag{32.14}
\]

Hence the corresponding finite determinant zeta denominators agree.  All
`4096` binary pairs pass an independent polynomial-determinant check.

The boundary is real.  With `R=E12` and `S=E21`,

\[
RS=E11\ne E22=SR,
\qquad
\operatorname{tr}(RS)=\operatorname{tr}(SR)=1.
\tag{32.15}
\]

Trace equality is not literal product equality.

## 4. Refinement is substitution on histories

A finite refinement assigns each coarse edge a finite polynomial of fine
histories,

\[
\rho:E_c\to\mathbb N\langle E_f\rangle,
\tag{32.16}
\]

and extends uniquely to a semiring homomorphism.  Exact cylindrical
consistency is

\[
\mathcal H_f=\rho_*(\mathcal H_c).
\tag{32.17}
\]

Every observer square then commutes when coarse weights are induced by the
fine replacement.  Deterministic subdivision `e -> fg` preserves the
history exactly.  Branch refinement `e -> f+g` retains both alternatives;
projecting both letters back to `e` produces `2e`, not `e`.

Refinements compose strictly.  Fixed path length does not: one coarse step
can become two fine steps.  A horizon must therefore be transported as part
of the refinement grading.

The `RS/SR` state split is related but distinct.  It compares cyclic closed
histories between two bases; it is not a based cylindrical equality of open
paths.

## 5. Formal action and finite time slicing

An integer edge action specializes histories to

\[
\mathbb N[q,q^{-1}],
\qquad e\mapsto q^{S(e)}.
\tag{32.18}
\]

The fixed-length kernel satisfies the exact finite law

\[
K_{m+n}(x,z;q)=\sum_yK_m(x,y;q)K_n(y,z;q).
\tag{32.19}
\]

All 25 tested splits with `0 <= m,n <= 4` commute.

For a vertex potential `f`, the coboundary change

\[
S'(e)=S(e)+f(t(e))-f(s(e))
\tag{32.20}
\]

gives

\[
K'_{x,y}(q)=q^{f(y)-f(x)}K_{x,y}(q),
\tag{32.21}
\]

while closed-history actions remain invariant.  Thus the action sector meets
cellular cohomology directly: open folds transform by boundary data and
closed folds depend only on the cohomology class.

Eliminating two branches of actions two and three produces

\[
q^2+q^3,
\tag{32.22}
\]

not a single action monomial.  This is an exact EML port—sum of exponentials
followed by a guarded logarithm—but no global logarithm adapter is promoted.
At `q=-1` the effective amplitude is zero.

## 6. The Work2 descent boundary

Static excavation of the complete Work2 lineage through `Work2 50` finds
three rich transient records:

\[
900\text{ history witnesses},\quad
593\text{ relative transports},\quad
436\text{ compatible connectors}.
\tag{32.23}
\]

The source code contains the needed fields, including source history index,
parent witness index, connector steps, schema key, and proof digest.  The
published aggregate graph has

\[
V=900,\qquad E=72+436=508,
\qquad\text{residue}=157.
\tag{32.24}
\]

But concrete rows were constructed transiently and never serialized.  The
ledger and prose retain counts and stream digests only.  A digest commits to
data; it does not recover its incidence.

This obstruction is mathematical, not procedural.  Two explicit graded DAGs
have identical vertex, edge, component, edge-kind, and generation-pair
statistics, yet their chosen portwise history polynomials are

\[
0\qquad\text{and}\qquad e_1e_2.
\tag{32.25}
\]

The smallest reopening datum is one versioned archive containing the 900
vertices, 72 disjoint edges, 436 joined compatible edges, 157 residual rows,
and their frozen provenance.  A seven-field consumer now exists.  No replay
machinery or new ontology is required.

## 7. Unified descent theorem

The campaign can now state one scoped theorem.

> **Finite history–choice–transfer descent.** Let a finite typed computation
> expose ordered histories, let every redundant presentation fiber be a
> supplied nonempty rationally acyclic choice complex, and let refinements be
> finite history substitutions.  Then choice contraction, history
> refinement, and every declared semiring/module observer form commuting
> descent squares.  Distinct histories and their multiplicities survive
> until observer specialization.  Rectangular `RS/SR` presentation changes
> preserve cyclic closed histories over arbitrary semirings, ordinary traces
> over commutative semirings, and determinant zeta denominators over
> commutative rings.

The theorem is finite and typed.  Each adjective is load-bearing.

## 8. Consequences for the lineages

| Lineage | Strength gained | Boundary retained |
|---|---|---|
| poly complex | incidence can carry the history word, choice fiber, and refinement substitution simultaneously | scalar face sum alone does not see analytic histories |
| fold/HDAG | fold has a universal ordered source before release; choice and history kernels separate | no fold without a supplied quotient or contraction |
| ETP | higher proof cells can resolve presentation fibers without changing the history basis | proof equality does not create missing cells |
| EML | elementary macrocomplexes become typed observers/refinements; branch elimination exposes a precise log-sum port | domains and logarithm branches remain explicit |
| factorization | `RS/SR` is a general presentation adapter with exact coefficient tiers | spectra do not reconstruct the adapter |
| Work2 | local compatible choices fit the same fiber theorem and its global consumer is specified | actual global incidence still awaits one export |
| object-per-dimension | dimension separates histories, comparisons, and coherences; coefficients decorate their release | dimension does not determine the operation type |
| path/action | formal path sums and gauge laws meet cellular cohomology | no measure, continuum limit, or oscillatory regularization |

The unification is therefore not that all lineages are the same object.  It
is that they occupy different, composable positions in one descent diagram:

~~~text
choice-enriched presentations
          | contract redundant choices
          v
free ordered histories
          | refine / change presentation
          v
coefficient-typed transfer object
          | analytic or hardware extraction
          v
observed value or implementation.
~~~

## 9. Nonpromotion and next frontier

The adversarial audit separates:

\[
\text{support}\ne\text{multiplicity}\ne\text{amplitude},
\tag{32.26}
\]

exact semiring algebra from IEEE execution, finite consistency from an
infinite limit, and semantic equivalence from hardware policy.

The following remain open:

- the actual Work2 history-incidence archive and its global choice homology;
- twisted/local-system choice weights with nontrivial transport;
- analytic control of effective logarithms and branch loci;
- completed or convergent infinite-history objects;
- floating/error-certified time-slicing and extraction;
- continuum path integration and geometric dynamical realization.

The best next move is evidence-local: export the already computed Work2 rows
once, apply the existing consumer, and test whether its global fibers satisfy
the finite descent theorem.  In parallel, the most creative mathematical
extension is the twisted-choice version, where weights are locally related
by transport and global descent is controlled by holonomy rather than literal
constancy.

> **Freeze evidence, not ontology.**
