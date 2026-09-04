# Theory 66 — Relative constructor descent and the residual atlas

Status: scoped synthesis through Work 1046. Date: 2026-09-04.

## 1. The central theorem

Let `K` be a finite oriented cell complex, let `U={U_i}` be a finite cover
by subcomplexes, and let data arranged on `K` belong to their declared
semantic species. The campaign establishes the following **relative
constructor descent theorem**.

1. Cellular chains form a covariant cosheaf on the subcomplex poset. The
   signed Čech--cellular array

   \[
   C_{p,q}(\mathcal U)=
   \bigoplus_{i_0<\cdots<i_p}C_q(U_{i_0}\cap\cdots\cap U_{i_p})
   \tag{66.1}
   \]

   augments split-exactly to `C_*(K)`. With

   \[
   D=\delta_{\check C}+(-1)^p\partial_{\rm cell},
   \tag{66.2}
   \]

   one has `D²=0`; triple intersections are genuine terms.

2. For a closed boundary `β`, local fillers glue only after their overlap
   differences and higher corrections are included. A nonempty filler space
   is a torsor under cycles. Differences of duplicate fillers raise residual
   degree, and a coherence cell kills that suspended class without
   retrospectively making the fillers equal.

3. Nonlinear edge laws restrict and glue as a sheaf of sets. Their evaluated
   currents assemble covariantly. Prescribed global divergence is not a
   chartwise condition: it holds exactly when the signed Čech sum of exposed
   relative flux vanishes.

4. Contextual ETP witnesses on one parent at pairwise prefix-incomparable
   occurrence addresses glue to a directed cube. A dependency-poset family
   similarly gives a schedule cube whose maximal schedules are connected by
   adjacent swaps of incomparable events. Parent, occurrence, signature,
   orientation, and history remain explicit.

5. Over `Q` or `R`, a metric positive on the cycle directions selects the
   unique least-norm filler

   \[
   h=\bigl(I-Z(Z^TGZ)^{-1}Z^TG\bigr)a.
   \tag{66.3}
   \]

   Positivity is needed only on the ambiguity fibre. The selector is
   metric-dependent and isometry-natural. It need not be integral, unique
   for a singular metric, or natural under a non-isometric map.

6. An occurrence-labelled EML trace has branch torsor `Z^Occ`. Its
   transition integers form a Čech class, and a global branch exists exactly
   when that class vanishes. Tree-to-DAG folding identifies repeated
   occurrence coordinates diagonally and leaves a quotient residual.

7. Binary grafting is structural for any binary operation. In the
   associative sector the Catalan family has one endpoint, and rotation
   incidence has rank `Catalan-1`, realizing the parenthesization ambiguity
   module with square and pentagon coherence. This finite ordered model is
   not yet Weiss descent or a general factorization algebra.

8. The finite additive construction lifts to any stable additive category
   using finite biproducts and integral `0,±1` matrices. For an admitted
   coefficient map `f`,

   \[
   D=\delta_{\check C}+(-1)^p\partial_{\rm cell}
     +(-1)^{p+q}d_f
   \tag{66.4}
   \]

   squares to zero, descent commutes with `cofib(f)`, and the cofiber remains
   visible. This gives an actual finite model in `D(Solid)`, not a proof of
   completed-solid perfectoid hyperdescent.

Every clause is scoped to its carrier and guards. Together they form a
unified theorem about **how local operations, their interfaces, and the
information lost by gluing are organized**, not an identification of all
lineages with one category.

## 2. What arranging operations in a complex contributes

An expression tree records composition. A typed complex records more:

\[
\boxed{
\text{composition}+\text{attachment interface}+\text{overlap}
+\text{orientation}+\text{independent histories}+\text{residual fibres}.}
\tag{66.5}
\]

The complex makes four questions local and explicit.

- **Existence:** does a compatible filler or global section exist?
- **Ambiguity:** what cycle, branch, history, or cofiber acts on choices?
- **Coherence:** which choices commute, and what higher cell witnesses it?
- **Observation:** what does a fold, metric, boundary map, or source functor
  preserve, and what remains in its kernel or cofiber?

This is the common content across the poly, ETP, EML, Work2, fold,
factorization, metric, Kähler, and solid charts.

## 3. The additive spine and its typed ports

The campaign's first executable global-relation chart has an additive spine

\[
C_\bullet(\mathcal U)
\to \operatorname{Tot}_{\check C,\rm cell}
\to C_\bullet(K)
\to \operatorname{Fill}(\beta)
\to Z_\bullet
\to \Sigma R,
\tag{66.6}
\]

with metric sections and coefficient cofibers attached. Other lineages meet
this spine through explicit adapters:

| native chart | additive shadow | information retained outside the shadow |
|---|---|---|
| nonlinear law | oriented current and relative flux | law, domain, solution set |
| ETP | signed cubical attachment chain | constructor and occurrence provenance |
| Work2 | dependency/schedule chain | parented history and direction |
| EML | occurrence deck lattice | analytic value, domain, continuation |
| factorization | rotation-incidence chain | operation and collar semantics |
| Kähler rank one | incidence current/critical residual | `Core` predicate and higher rank |
| completed-solid | finite stable total | actual site, hypercover, analytic coefficients |

The word “shadow” is precise: it is a map with a residual, not a claim that
the source object is additive.

## 4. Relative object-per-dimension

Object-per-dimension gains its clearest formulation here. Degree is relative
to an attachment or comparison:

| relative degree | role in a local descent problem |
|---:|---|
| 0 | local values, metric potentials, syntax, or parent state |
| 1 | restrictions, currents, rewrites, or filler choices |
| 2 | overlap differences, cycles, branch cocycles, Peiffer squares |
| 3 | coherence between duplicate fillers or independent squares |
| Čech axis | variation across charts |
| coefficient axis | cofiber, torsion, or localization residual |
| metric fibre | representative inside an ambiguity torsor |

A branch cocycle and filler cycle can occupy the same numerical degree
without becoming the same object. Relative dimension controls attachment;
species and coefficients control meaning.

## 5. Fold becomes descent with a retained fibre

The Čech augmentation is a clean fold: it removes redundant cover
coordinates while an extra degeneracy proves preservation of the additive
global object. Adding a coefficient axis gives the crucial refinement:

\[
\boxed{\text{the fold contracts the cover direction, not every transverse
residual.}}
\tag{66.7}
\]

Thus torsion can survive exact descent. Tree-to-DAG folding contracts
repeated EML syntax but leaves an occurrence quotient; schedule folding
forgets execution order but retains the dependency poset; Hodge selection
chooses one filler while the cycle space remains the explanation.

This gives fold a common descent interpretation without claiming one
universal fold functor for all species.

## 6. ETP and Work2: constructor versus history

The ETP result is compositional on every finite independent family. Its `n`
witnesses generate the Boolean cube of partial attachments and structural
Peiffer squares. Work2 starts from a dependency poset: legal states are order
ideals and enabled incomparable events generate cubical schedule faces.

They coincide on the independent parented sector after an explicit
comparison. They separate at critical overlap:

- ETP needs an oriented common-reduct constructor;
- Work2 needs a native parented higher history; and
- a formal chain filler supplies neither.

The topological line thereby gains a precise relation to typed constructors
while preserving the stronger provenance of its native simplices.

## 7. EML and factorization acquire obstruction theories

EML is no longer merely universal syntax. Each logarithm occurrence
contributes a deck coordinate. A cover of the analytic domain creates a
Čech--deck description in which monodromy is an obstruction class. Sharing
a repeated subtree changes this lattice by a diagonal occurrence map, so
computational reuse has a measurable branch residual.

Factorization supplies complementary ambiguity geometry. Associativity
collapses every Catalan tree semantically, while the associahedron retains
all routes between them. Its incidence module is the exact additive shadow
of parenthesization ambiguity. Nonassociative collar laws expose
divisibility obstructions rather than failed syntax.

Both lineages now instantiate

\[
\text{many presentations}
\longrightarrow
\text{one observed endpoint}+\text{a retained ambiguity object}.
\tag{66.8}
\]

Their ambiguity objects remain different.

## 8. Metric geometry selects; it does not erase

The Hodge calculation identifies the exact metric hypothesis: `Z^TGZ` must
be invertible, equivalently the real form must be positive on cycle
directions. Ambient nondegeneracy is neither necessary nor sufficient over
arbitrary fields.

The controls are productive:

- an integral affine fibre can have two symmetric minima and no
  swap-natural selector;
- rationalization may create a unique half-integral point while erasing
  torsion;
- denominator primes are exactly the modular failure strata;
- transporting a metric restores naturality broken by a non-isometry; and
- cross-block metric terms couple otherwise independent selectors.

Metric data is therefore a section of an ambiguity fibration, not part of
bare additive descent.

## 9. A source-facing Kähler consequence

In the Kähler paper's native rank-one quiver potential, put

\[
y_a=f'_a((Bx+c)_a).
\tag{66.9}
\]

On a finite subquiver cover local metric/current laws glue, and

\[
B^Ty=\theta
\quad\Longleftrightarrow\quad
\sum_{\varnothing\ne I}(-1)^{|I|+1}
\bigl(B_I^Ty_I-\theta|_{U_I}\bigr)=0.
\tag{66.10}
\]

Individual chart residuals are currents through exposed vertices and need
not vanish. This is a genuine local-to-global form of the source rank-one
critical equation.

It does not prove general `Core` semistability, harmonic-path
reconstruction, mass monotonicity, presentation-independent `C*`
completion, a slicing, or higher-rank descent. The prior bounded `θ=0`, thin
strongly-connected answer to Question 6.24 remains bounded. All 29 global
source obligations remain open.

## 10. Condensed and perfectoid meaning

Finite cellular descent uses only the additive structure available in
`D(Cond(Ab))` and `D(Solid)`, yielding exact models that preserve cofibers
such as `Z/n`.

To enter the sourced completed-solid perfectoid theorem one must separately
supply a perfectoid space, an actual `v`-hypercover, levelwise completed-
solid objects, all simplicial coherences, an admitted natural operator, a
comparison from the cellular nerve, and the sourced hypercompleteness
receipt. Only then can hyperdescent transport the diagram. Integer matrices
do not create tilting, an `A_inf` comparison, positivity, or a `p`-adic
realization of the EML logarithm.

## 11. Reflective discovery produced a new theorem

The executable atlas contains typed object, relation, and higher cells plus
open horns. Queries compose only equal interfaces, union guards, accumulate
residuals, and take minimum path authority. A candidate cannot become a
theorem by ending at a source object.

The blind grammar saw only opaque coordinates. Its strongest signal was four
arrows entering one node. It requested a **separating product envelope**,
not equality. Independent reconstruction then proved a result not stipulated
by the charter.

### Residual-biproduct theorem

For finitely many independently typed abelian residual objects `R_i`, let

\[
R=\bigoplus_iR_i.
\tag{66.11}
\]

The projections are jointly separating, and a joint obstruction vanishes
exactly when every coordinate obstruction vanishes. For componentwise chain
differentials,

\[
H_k(R)\cong\bigoplus_iH_k(R_i).
\tag{66.12}
\]

With a positive block-diagonal metric, Hodge selection is componentwise;
cross-block terms couple it. Thus filler, flux, EML deck, and associahedral
residuals can coexist without identification. A scalar fold of this envelope
is merely an observer and may have nontrivial kernel.

This closes the round trip

\[
\text{atlas}\to\text{anonymous signal}\to\text{reconstruction}
\to\text{formal certificate}\to\text{enlarged grammar}.
\tag{66.13}
\]

## 12. Previously awkward questions that are now routine

- Local gluing becomes a Čech totalization plus explicit overlap/flux class.
- Uniqueness becomes a cycle-torsor computation, separate from existence.
- Canonical choice becomes a metric section with a Gram test.
- Route equality requires a higher comparison cell, not equal endpoints.
- Fold loss becomes a kernel, cofiber, occurrence, or history-fibre query.
- Coefficient transport becomes admission of every map and cofiber.
- Similar residuals first enter a separating envelope; equality requires a
  further theorem.
- Search always returns a proof obligation, never authority.

## 13. Mature conclusion and open horns

The campaign earns all 15 charter success layers, including one independently
reconstructed relation not named in advance. Its strongest conclusion is

\[
\boxed{
\text{local constructors glue through signed incidence; their ambiguity,
provenance, metric choice, and coefficient defects live in transverse
residual fibres that descent must retain.}}
\tag{66.14}
\]

The most valuable open horns are:

1. critical-overlap ETP constructors beyond independent events;
2. native Work2 comparison cells beyond dependency cubes;
3. a canonical integral selector or definitive obstruction theory;
4. nested EML analytic continuation with domains and monodromy;
5. a true Weiss/factorization-algebra descent adapter;
6. an explicit cellular-to-`v`-hypercover perfectoid comparison;
7. the 29 global Kähler source obligations; and
8. nonabelian, derived, and sheaf-valued residual envelopes.

These are the visible boundary of a mathematically real unified direction,
not evidence against it.

> **Freeze evidence, not ontology.**
