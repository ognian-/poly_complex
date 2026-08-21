# Dimension-Indexed Equational Geometry

## Future-lineage directive: magmas, implication transport, EML representations, and rank-skip repair

Status: **proposed research direction, not yet implemented**.

Date recorded: 2026-08-21.

This document is a durable handoff for a future work lineage.  It does not
change any theorem-ledger status, reopen a reviewed artifact, or modify the
frozen Audit-4 geometric presentation.  In particular, the exact
`M_total = M_v` classified in Works 85--97 remains an immutable benchmark.
Any geometric extension developed from this document must use a new,
explicitly versioned presentation.

The central proposal is to enrich the arithmetic-geometric program with:

1. an algebraic signature, initially a magma signature, at each declared
   rank;
2. ETP-style implication graphs inside each rank;
3. typed transport of laws across source, target, boundary, or representation
   maps;
4. higher cells that retain derivations and coherences rather than only the
   Boolean fact that one law implies another;
5. changes of elementary operation basis, with Exp-Minus-Log (EML) as the
   first analytic benchmark; and
6. exactification of declared rank-skipping representation maps by phantom
   pairs or stronger nonlinear higher-cell factorizations.

The intended object is not a collection of unrelated magmas.  It is a
dimension-indexed, typed equational atlas whose algebra, boundaries,
representations, proof cells, and geometric realizations are all recorded.

---

## 1. Strategic thesis

The Equational Theories Project studies a preorder of laws for one binary
operation.  A node is a magma law, and an arrow records semantic implication
over a declared class of models.  It deliberately forgets which derivation
proved the implication and how two derivations are related.

The present theory already supplies the complementary higher-dimensional
view:

```text
terms or geometric presentations       objects / 0-cells
elementary law applications             rewrite 1-cells
relations between rewrite paths         2-cells
relations between those relations       3-cells
higher identities                       higher cells
```

The proposed lineage should combine these views.  At every declared rank it
should compute a bounded implication graph, but every positive implication
edge should be allowed to carry a derivation cell.  Parallel derivations may
then be compared by the next dimension of cells.  Boundary and representation
maps should connect the rankwise implication graphs, producing a layered
atlas rather than one flat graph.

The hoped-for geometric payoff is twofold:

- an operation or law may admit several elementary cell realizations, and the
  atlas can distinguish semantic equivalence from geometric equivalence; and
- a direct representation jump across several ranks may be factored through
  adjacent-rank phantom or genuine cells, making it possible to ask exactly
  when the direct and repaired complexes are equivalent.

This direction augments the geometric program.  It does not replace the
carrier by pure rewrite theory.

---

## 2. Three gradings that must not be conflated

The proposal touches three independent notions of dimension.

### 2.1 Geometric dimension

This is the dimension of a carrier cell:

```text
0 : labelled vertices
1 : edges or typed ports
2 : semantic boundary faces
3 : arithmetic carriers or macroballs
```

The current scalar semantics lives here: boundary faces contribute products
of labels, and a carrier aggregates visible face contributions.

### 2.2 Rewrite or proof dimension

This is the polygraphic dimension:

```text
0 : terms, circuits, or presentations
1 : elementary rewrites
2 : confluence or coherence cells
3 : identities among coherence cells
```

It is independent of geometric dimension.  A rewrite between two
three-dimensional carriers is still a rewrite 1-cell.

### 2.3 Representation or compilation level

This records a change of elementary vocabulary, for example:

```text
standard arithmetic operations
    -> exp/log/subtraction
    -> one EML operation plus constants
    -> a concrete cell gadget
```

A compiler edge is not automatically a cellular boundary and is not
automatically a rewrite implication.

### 2.4 Required discipline

Every future artifact involving a rank or dimension must store a literal
`rank_kind`, chosen from at least:

```text
geometric
rewrite
representation
chain-linearization
```

If an experiment combines the gradings, use a bi- or tri-degree such as

\[
(g,h,r)
=
(\text{geometric dimension},
 \text{proof dimension},
 \text{representation level}).
\]

No theorem may silently identify two of these coordinates.

---

## 3. The algebra attached to a rank

### 3.1 Magma pilot and general signature

For the smallest pilot, rank \(k\) carries a set \(A_k\) and one binary
operation

\[
\mu_k:A_k\times A_k\longrightarrow A_k.
\]

This is an ordinary magma only when the operation is total.  Later stages
should permit a finite, many-sorted signature \(\Sigma_k\), including:

- several binary operations;
- nullary constants;
- operations of other finite arities;
- partial operations with explicit definedness predicates; and
- typed operations whose inputs must satisfy boundary compatibility.

The existing `ADD`/`MUL` syntax is already an algebra over a signature with
two binary operations and two constants, not a single magma.

### 3.2 Cells are not themselves magmas

An individual cell is an element, generator, operation witness, or geometric
realization.  A magma structure lives on a family of cells or labels.  When
the binary operation is geometric composition, it is normally partial:

\[
\circ_{k,j}:
A_k\mathbin{\times_{A_j}}A_k\longrightarrow A_k,
\qquad j<k,
\]

because only cells with matching boundaries compose.  There may be several
composition directions and interchange laws.  Consequently the mature
object is closer to a globular algebra, colored operad, or polygraph than to
one independent total magma in every dimension.

The lineage must distinguish:

- **semantic operations**, such as `ADD`, `MUL`, or EML;
- **cell composition**, such as gluing or whiskering; and
- **aggregation**, such as the sum of boundary-face weights defining `Phi`.

They must not share a symbol or theorem merely because all can be presented
as binary functions after encoding.

---

## 4. Boundaries as typed algebra maps

### 4.1 Same-operation compatibility

For a simple dimension-indexed magma tower, source and target maps

\[
s_k,t_k:A_k\longrightarrow A_{k-1}
\]

should be homomorphisms:

\[
s_k(\mu_k(x,y))
=
\mu_{k-1}(s_kx,s_ky),
\]

\[
t_k(\mu_k(x,y))
=
\mu_{k-1}(t_kx,t_ky).
\]

They must also satisfy globularity:

\[
s_{k-1}s_k=s_{k-1}t_k,
\qquad
t_{k-1}s_k=t_{k-1}t_k.
\]

### 4.2 Changing signatures between ranks

If rank \(k\) and rank \(k-1\) use different operation bases, record a term
interpretation

\[
\rho_k^\epsilon:
\Sigma_k\longrightarrow
\operatorname{Term}(\Sigma_{k-1}),
\qquad \epsilon\in\{s,t\}.
\]

For an \(m\)-ary operation \(\omega\), compatibility means schematically

\[
\epsilon_k
  \bigl(\omega_k(x_1,\ldots,x_m)\bigr)
=
\rho_k^\epsilon(\omega)
  \bigl(\epsilon_kx_1,\ldots,\epsilon_kx_m\bigr).
\]

Every such equation needs a typed proof or an exact executable certificate.
Matching evaluator outputs on a test panel is not a replacement for the map.

### 4.3 Linear boundary is a separate shadow

After additive linearization, a globular generator \(a\) may have cellular
boundary

\[
\partial a=t(a)-s(a).
\]

The equation \(\partial^2=0\) is then a necessary chain condition.  It does
not reconstruct the original source/target paths, compositions, or cell
identities.  Equal boundary columns must not be used to identify two distinct
higher cells without an explicit higher relation.

---

## 5. Rankwise implication graphs

### 5.1 Laws

A law at rank \(k\) is a pair of well-typed terms over \(\Sigma_k\):

\[
E=(u\simeq v).
\]

The first pilot should bound laws by operation-node count and quotient only
by explicitly declared symmetries such as variable relabeling and swapping
the two sides.

### 5.2 Two implication preorders

The lineage must keep two rankwise graphs separate.

1. **Local implication graph.**

   \(E\Rightarrow_k^{\mathrm{loc}}F\) means every \(\Sigma_k\)-algebra
   satisfying \(E\) also satisfies \(F\).

2. **Tower-relative implication graph.**

   \(E\Rightarrow_k^{\mathrm{tower}}F\) means every rank-\(k\) algebra that
   occurs inside a valid dimension-indexed tower satisfying the declared
   boundary axioms and \(E\) also satisfies \(F\).

The tower-relative model class is smaller and may therefore admit additional
implications.  Such an implication must not be promoted to a theorem about all
magmas.

Each graph also has at least three scopes:

```text
all models
all finite models
models in an explicitly bounded finite panel
```

A graph complete for magmas of cardinality at most two is not the implication
graph over all finite magmas.

### 5.3 Evidence on every edge

Every positive edge should retain:

- a formal equational derivation, when available;
- the substitutions and contexts used by every step;
- the exact model class and quantifiers; and
- a pointer to higher coherence data, if constructed.

Every negative edge should retain:

- a concrete countermodel;
- its complete operation table;
- the valuation witnessing failure of the target law; and
- for tower-relative claims, the entire compatible countertower.

This follows the ETP proof/countermodel discipline while retaining more proof
structure.

---

## 6. Transport of laws between ranks

### 6.1 The preservation table

Let \(b:A\to B\) be a homomorphism of algebras over one signature.

| Hypothesis on `b` | Valid transfer of identities |
|---|---|
| arbitrary homomorphism | every identity of `A` holds on `im(b)` |
| surjective | `Th(A)` is contained in `Th(B)` |
| injective | `Th(B)` is contained in `Th(A)` |
| isomorphism | `Th(A) = Th(B)` |

For different signatures, first translate the law through the declared term
interpretation and then apply the corresponding semantic statement.

### 6.2 Vertical edges are conditional

A boundary map therefore induces an unconditional law only on its image.
Propagation to the whole lower-rank algebra requires surjectivity or a
separate coverage theorem.  Reflection from a boundary law to the higher
rank requires an embedding, lifting theorem, conservative evaluator, or an
equivalent explicit premise.

Every vertical implication record must state which of these cases it uses.
The future lineage should include a negative control in which a
non-surjective boundary image satisfies a law that fails elsewhere in the
lower-rank algebra.

### 6.3 Syntactic and semantic transport

Term translation \(\rho(E)\) is syntactic.  Satisfaction of \(\rho(E)\) in a
target algebra is semantic.  A future implementation must expose both layers:

```text
source law
  -> translated target law
  -> proof that evaluation commutes
  -> satisfaction transfer under named map hypotheses
```

No step may be inferred from equal dimensions, equal hashes, or agreement on
sample evaluations.

---

## 7. Equality and implication as higher cells

For a presentation generated by laws \(\Gamma\), form the contextual,
substitution-closed, groupoidal rewrite graph on terms.  A derivation of

\[
F=(u\simeq v)
\]

from \(\Gamma\) is a path from \(u\) to \(v\).  Equational completeness says
that unrestricted semantic implication is detected by the existence of such
a derivation in the ordinary algebraic setting.

The higher refinement should use:

```text
law instance                         elementary rewrite cell
proof of an implication              pasted rewrite path
two proofs of the same implication   parallel paths
coherence between those proofs       one dimension-higher cell
relations among coherences           further higher cells
```

If a frequently used derived implication is added as a new generator, its
derivation from older generators should be retained as a comparison cell.
This is a polygraphic/Tietze extension question, not merely an endpoint
equality.

For finite-only implications, ordinary equational derivability may fail even
when the semantic implication is true on every finite model.  Such an edge
must remain tagged `finite-semantic`; it cannot be inserted as an ordinary
derivation path without an additional principle.

---

## 8. The layered equational atlas

The durable data model should contain at least the following edge types.

| Edge type | Source and target | Meaning |
|---|---|---|
| `implies` | laws in one signature and rank | semantic implication in a declared model class |
| `derives` | law to proof path | explicit equational certificate |
| `coheres` | parallel proof paths | higher comparison cell |
| `boundary-transports` | laws at adjacent ranks | transport under a typed source/target/boundary map |
| `interprets` | operation signatures | term definition of one operation basis in another |
| `compiles` | terms in different representations | proof-producing representation change |
| `rank-skips` | nonadjacent declared ranks | direct incidence or representation jump |
| `repairs` | direct skip to adjacent-rank bridge | exactification with collapse semantics |
| `realizes` | algebraic operation to carrier gadget | certified geometric implementation |

Conceptually, the implication graphs are fibers over a graph of signatures
and representations:

```text
one-magma signature       ADD/MUL signature       EML signature
       |                         |                      |
  law preorder               law preorder           law preorder
       |                         |                      |
       +------ interpretations / compilers -----------+
```

Boundary maps add a second, dimension-indexed direction.  The resulting
object is a layered atlas, not one untyped implication matrix.

---

## 9. EML as the first representation benchmark

### 9.1 Exact role

Define

\[
\operatorname{eml}(x,y)=\exp(x)-\log(y).
\]

Odrzywolek's 2026 construction shows that this one binary operator, together
with the constant \(1\) and input variables, can express the standard
scientific-calculator repertoire as binary trees.  The relevant source is:

- Andrzej Odrzywolek, *All elementary functions from a single binary
  operator*, arXiv:2603.21852,
  <https://arxiv.org/abs/2603.21852>.

EML should enter the atlas as an interpretation or compiler target.  The
claim that a standard operation has an EML representation is a definability
claim in one analytic model, not an implication between laws of arbitrary
magmas.

### 9.2 Partiality and branch data

On complex numbers, EML is not a total magma operation:

- the logarithm input must be nonzero;
- a logarithm branch must be chosen;
- compiled subterms may introduce additional definedness conditions; and
- two expressions can agree on a common domain while having different maximal
  domains.

Every EML term must therefore carry a domain predicate.  The default theorem
notion should be **strong domain-aware equality**:

\[
\operatorname{Dom}(u)=\operatorname{Dom}(v)
\]

and

\[
u(x)=v(x)
\quad\text{for all }x\text{ in that domain}.
\]

Equality only where both expressions happen to be defined may be retained as
an exploratory weaker relation, but it must never be promoted silently.

A totalization by an error element \(\bot\) defines a different algebra and
changes its equational theory.  It must be separately named if used.

### 9.3 Compiler contract

For a source signature \(\Sigma_{\mathrm{elem}}\), an EML compiler should
store

\[
C:
\operatorname{Term}(\Sigma_{\mathrm{elem}})
\longrightarrow
\operatorname{Term}(\{1,\operatorname{eml}\}),
\]

together with:

- a structural translation certificate;
- a definedness theorem;
- evaluator commutation on the declared domain;
- exact source and target term sizes;
- branch conventions; and
- a proof path decomposing every derived operation into EML nodes.

The first curated basis may include only:

```text
identity
negation
reciprocal
addition
multiplication
exp
log
```

Broader elementary functions should be added only after this basis is fully
typed and replayable.

### 9.4 Complexity is a vector

EML minimizes primitive operation kinds, not automatically cost.  Every
comparison must retain at least:

\[
(\text{operation kinds},
 \text{tree nodes},
 \text{tree depth},
 \text{shared-DAG nodes},
 \text{domain guards},
 \text{active faces},
 \text{phantom cells}).
\]

This is directly relevant to the established distinction between succinct
circuits and exponentially expanded flat geometric outputs.  An EML compiler
must not be called geometrically succinct merely because it uses one operator
symbol.

### 9.5 No complete EML implication-graph promise

The EML model is infinite, partial, analytic, and branch-sensitive.  Numerical
agreement cannot prove identities, and a bounded syntax census does not make
the full elementary-function equality problem decidable.  The first EML lane
must therefore be a proof-producing curated compiler benchmark, not a claim to
have reproduced the complete ETP implication graph analytically.

---

## 10. Rank-skipping representation maps

### 10.1 Declared skip

A rank-skipping map has the form

\[
J_{r,s}:R_r\longrightarrow R_s,
\qquad r-s>1.
\]

Before repair, its record must state:

- which grading the ranks refer to;
- its source and target sorts;
- whether it is incidence, evaluation, compilation, or proof transport;
- its exact semantics;
- whether it replaces or supplements adjacent-rank structure; and
- how a repaired bridge is expected to collapse back to it.

The temporary reference that motivated this direction is
`~/tmp/phantom_pair_repairs_reference.md`.  This directive reproduces the
load-bearing contract so the future lineage must not depend on that temporary
path remaining available.

### 10.2 Why one inserted cell is insufficient

For a depth-two skip \(x\rightsquigarrow y\), inserting one phantom \(p\)
with

\[
\partial x=dx+p,
\qquad
\partial p=y
\]

gives a nonzero contribution \(y\) to \(\partial^2x\).  A valid additive
repair needs a cancellation network, not merely a path.

### 10.3 Basic phantom pair

If \(z\) is closed, a signed pair can use

\[
\partial x=dx+p^++p^-,
\]

\[
\partial p^+=z,
\qquad
\partial p^-=-z.
\]

The two length-two contributions cancel.  If the intended target \(y\) is not
closed, introduce a target copy \(\bar y\) with

\[
\partial\bar y=\partial y
\]

and use the closed difference

\[
z=y-\bar y.
\]

For larger skip depth, place a private pair at every missing rank or construct
a separately verified shared-helper network.

### 10.4 Private and shared repairs

Private bridges should be the first theorem target.  They are modular and can
be made into split acyclic relative attachments under permissive additive
assumptions.

Shared helpers are an optimization and require cross-repair equations.  If

\[
D=d+\sum_i\delta_i,
\]

then distinct repairs contribute conditions

\[
\delta_i\delta_j+\delta_j\delta_i=0.
\]

These interaction equations are candidates for their own implication and
higher-coherence cells.  Sharing must not be introduced before the private
construction is exact.

---

## 11. Additive repair versus nonlinear higher structure

Phantom \(+\)/\(-\) cancellation requires additive inverses.  A bare magma has
no such operation.  Consequently there are two different repair layers.

### 11.1 Linear chain repair

Linearize cells over \(\mathbb Z\), a field, or another declared additive
coefficient system.  Phantom pairs then enforce

\[
\widetilde\partial^2=0.
\]

This provides a necessary homological shadow and a tractable first
implementation.

### 11.2 Nonlinear polygraphic repair

At the source/target level, the two branches must instead be represented by:

- genuine parallel paths;
- inverse or groupoidal cells where required;
- whiskering and substitution data;
- an explicit comparison filler; and
- higher coherence among alternative factorizations.

A signed zero column in the chain matrix does not manufacture this data.  The
nonlinear lift is a separate theorem.

### 11.3 Geometric repair

Even a correct nonlinear computad may fail to be realizable by regular CW,
simplicial, or polyhedral cells satisfying the carrier constraints.  A
geometric realization must include actual attaching data and replayable
carrier certificates.

---

## 12. Equivalence ladder for repaired complexes

The word `equivalent` is forbidden without selecting a row of this ladder.

| Level | Required evidence |
|---|---|
| same endpoint semantics | evaluators agree on the declared domain |
| same `Phi` | exact signed monomial evaluation agrees |
| same homology | an exact homology computation or theorem |
| quasi-isomorphic | an explicit quasi-isomorphism or justified comparison theorem |
| chain-homotopy equivalent | maps `i,q` and a checked homotopy |
| simple-homotopy equivalent | elementary expansions/collapses or torsion data |
| polygraphically/Tietze equivalent | generator maps and comparison homotopies |
| equivalent higher categories | a typed equivalence with coherence data |
| geometrically equivalent | certified cellular/PL realization and named equivalence |
| connected by chosen moves | an actual path in the versioned move presentation |

For the first private paired-cylinder repair, the desired chain contract is

\[
C
\mathrel{\mathop{\rightleftarrows}^{i}_{q}}
\widetilde C,
\]

\[
qi=\operatorname{id}_C,
\qquad
iq-\operatorname{id}_{\widetilde C}
=
\widetilde\partial h+h\widetilde\partial.
\]

It should also satisfy

\[
H_*(\widetilde C,C)=0
\]

and an exact semantic square

\[
\operatorname{eval}_{\widetilde C}\circ i
=
\operatorname{eval}_C,
\qquad
\operatorname{eval}_C\circ q
=
\operatorname{eval}_{\widetilde C}.
\]

These conditions still do not imply a geometric or polygraphic equivalence.

---

## 13. Re-entry into the arithmetic geometric carrier

### 13.1 Operations as gadgets

To connect the atlas back to geometry, an operation should be represented by
a certified gadget with:

- typed input and output ports;
- an exact carrier certificate;
- an operation label and arity;
- source and target boundary interpretations;
- a semantic evaluation theorem;
- a size and locality profile; and
- declared gluing/composition rules.

A face may carry or evaluate a magma term.  The face is not itself a magma.
Likewise, a carrier may realize an operation without making the set of all
carriers closed under a total binary operation.

### 13.2 Compatibility with `Phi`

Every new geometric generator must prove exact preservation of `Phi` or store
its exact defect.  Boundary implication, EML definability, homology
preservation, and semantic equality in another target do not substitute for
this theorem.

### 13.3 Versioned move presentation

The Work-85 presentation is frozen and incomplete.  New magma, compiler, or
rank-repair moves must live in a version such as

```text
M_total^(2)
```

with new source hashes and a new review boundary.  The future lineage must not
edit the meaning of historical `M_total`.

If a new generator is intended to connect the Work-97 pair `K0` and
`G(empty)`, it must cross at least one detector conserved by the old
presentation while still preserving `Phi`.  Reusing only generators that
preserve the full Work-87 boundary profile cannot reconnect that pair.

### 13.4 Geometry remains an independent gate

The following implications are invalid:

```text
chain-valid repair       => geometrically realizable repair
same homology            => same arithmetic geometry
same Phi                 => path in the chosen presentation
coherent rewrite system  => connected evaluation fiber
one-operation compiler   => small carrier realization
```

Each missing arrow needs its own theorem or exact obstruction.

---

## 14. Minimal future campaign

The campaign should proceed through bounded stages.  Future owners may map
these stages to available Work numbers, but should preserve their order and
scope.

### Stage D0 — Typed definitions

Construct definitions for:

- finite signatures and well-sorted terms;
- total and partial algebras;
- laws, valuations, and satisfaction;
- dimension-indexed algebra towers;
- source/target maps and globularity;
- term interpretations between signatures;
- local and tower-relative implication; and
- explicit scope tags for general, finite, and bounded-panel claims.

Exit criteria:

- malformed terms and ill-typed maps fail at construction;
- the same-rank magma specialization is exact;
- at least one non-homomorphic boundary negative control is rejected; and
- no geometric or EML claim is present yet.

### Stage D1 — Complete bounded finite atlas

Use a deliberately tiny, exhaustive panel, for example:

- one binary operation;
- carrier sizes one and two;
- laws with at most three operation nodes; and
- three declared ranks with explicitly enumerated compatible boundary maps.

Compute:

- every local bounded-panel implication;
- every tower-relative bounded-panel implication;
- explicit countermodels or countertowers for every false edge;
- equivalence classes and transitive reduction; and
- all vertical image/surjection/injection transport cases.

Exit criteria:

- the enumeration is complete for the literal frozen panel;
- an independent recount agrees;
- every edge has proof or countermodel evidence; and
- output wording never says `all finite magmas`.

### Stage D2 — Proof cells and coherence

Select a small positive implication family and retain explicit derivation
paths.  Construct:

- contextual law instances;
- proof paths for derived laws;
- at least two parallel derivations of one law;
- one genuine comparison 2-cell; and
- a linearization whose boundary agrees with the stored paths.

Exit criteria:

- source and target composition replays exactly;
- the comparison cell is not inferred from equal boundary vectors; and
- the chain identity is checked but not overstated as coherence completeness.

### Stage D3 — One private rank-skip repair

Choose one depth-two skip in one declared grading.  Build:

- the direct skip object;
- a private target-copy phantom pair;
- exact adjacent boundary matrices;
- collapse and inclusion maps;
- an explicit contraction; and
- a semantic reconstruction map.

Exit criteria:

- `∂² = 0` exactly;
- the relative phantom complex is split acyclic;
- `qi = id` and `iq` is explicitly chain-homotopic to identity;
- the original skip semantics is reconstructed; and
- a one-phantom-chain negative control fails as expected.

### Stage D4 — Shared-helper obstruction

Only after D3, combine two skips and compare:

- two private bridges; and
- one attempted shared-helper bridge.

Compute all cross terms and either prove the shared construction valid or
retain the first exact obstruction.  Do not optimize phantom count by
assumption.

### Stage D5 — Curated EML compiler

Implement the small basis from Section 9 with:

- exact EML syntax;
- explicit principal-branch semantics;
- domain predicates;
- proof-producing compilation;
- exact symbolic evaluator commutation; and
- operation/tree/DAG/domain cost vectors.

Required negative controls:

- a zero logarithm argument;
- a branch-sensitive input;
- two terms agreeing numerically on a sample but lacking an identity proof;
- a source identity whose compiled maximal domain changes; and
- a small operation alphabet with a larger compiled tree.

No finite-magma implication claim should be attached to this stage.

### Stage D6 — First certified geometric realization

Choose one algebraic operation or compiler identity and attempt a geometric
gadget inside a new carrier/move version.  Require:

- a replayable carrier certificate;
- exact boundary typing;
- exact `Phi` preservation or a stored defect;
- a locality and size profile;
- a comparison with the algebraic/chain repair; and
- an explicit verdict on whether the phantom bridge is geometrically
  realizable.

A rigorous non-realizability or type obstruction is an acceptable exit.  A
signed matrix alone is not a positive geometric result.

### Stage D7 — Versioned component and coherence rerun

Only if D6 adds a sound geometric generator, rebuild the relevant portions of
the Audit-4 pipeline for the new presentation:

- semantic presentation and occurrence typing;
- lift and carrier replay;
- invariant/falsifier classification;
- component quotient and induced `Phi` map;
- path compiler;
- critical branchings and coherence; and
- comparison with the frozen Work-97 counterexample.

No earlier ledger verdict changes until this rerun has its own independent
review.

---

## 15. First theorem targets

The lineage should prefer a small number of structural theorems over a large
untyped census.

### T1 — Boundary theory transfer

For a dimension-indexed algebra tower, prove exactly:

- identities descend to boundary images under homomorphisms;
- they descend to the entire target under surjectivity;
- they reflect under embeddings in the stated direction; and
- signature translations preserve satisfaction when the evaluator square
  commutes.

### T2 — Implication-cell realization

For the selected finite presentation, turn a formal derivation of \(F\) from
\(E\) into a typed path whose boundary is the law \(F\), and turn one pair of
parallel derivations into a genuine comparison cell.

### T3 — Split private rank-skip repair

For a declared finite free chain object and one depth-two skip, construct a
private target-copy phantom pair with explicit \(i,q,h\), square-zero
differential, split relative acyclicity, and semantic collapse.

### T4 — EML compiler soundness on a curated basis

For each selected elementary operation, prove strong domain-aware equality
between the source operation and its compiled EML term under one fixed branch
convention.

### T5 — Geometric realization or exact obstruction

For one repaired operation, either construct a certified arithmetic carrier
whose semantic and chain squares commute or identify the first precise
geometric-realization obstruction.

These five targets form the smallest credible research kernel.

---

## 16. Validation and adversarial requirements

Every stage must include attacks that distinguish the claimed level from
nearby weaker statements.

| Claim under test | Required adversarial control |
|---|---|
| boundary law propagation | non-surjective target with failure outside the image |
| reflection of a law | noninjective map that collapses unequal terms |
| implication derivation | endpoint equality without a replayable path |
| coherence | distinct cells with equal linear boundary but no filler |
| square-zero repair | single phantom path with nonzero `∂²` |
| homology neutrality | square-zero attachment that kills a real class |
| chain equivalence | same Betti vector without comparison maps |
| EML equality | undefined or branch-crossing input |
| representation succinctness | one primitive kind with large compiled tree |
| geometric realization | valid signed matrix with no certified attaching data |
| `Phi` preservation | homology-preserving move with nonzero semantic defect |
| component completeness | equal-`Phi` endpoints separated by a conserved detector |

Mutation/resealing tests should attack stored source, target, rank kind,
scope, map hypotheses, branch convention, and equivalence level separately.

---

## 17. Suggested artifact boundaries

Names may change, but responsibilities should remain separated.

```text
apoly/dimensional_equational.py
    signatures, terms, algebras, laws, towers, and implication records

apoly/dimensional_implication.py
    finite enumeration, proofs/countermodels, closures, and reductions

apoly/rank_skip_repair.py
    direct skips, phantom bridges, contractions, and interaction equations

apoly/eml_representation.py
    partial EML syntax, domains, branch semantics, and compiler certificates

apoly/geometric_operation_atlas.py
    carrier gadgets, boundary interpretations, Phi squares, and costs
```

Formal files should mirror theorem boundaries rather than import one large
aggregate.  Experiments should independently rebuild finite model panels,
chain matrices, compiler evaluations, and geometric certificates instead of
trusting serialized reports.

Every future Work log must begin by naming:

- the grading used;
- the exact signature;
- the model class;
- the law-size bound;
- whether operations are total or partial;
- the equality notion;
- the selected equivalence-ladder row; and
- the inherited frozen artifacts, if any.

---

## 18. Explicit nonclaims

Until separately proved, this direction does **not** claim:

- that an individual cell is a magma;
- that one independent magma per dimension forms a higher category;
- that a bounded small-model graph is the finite-magma implication graph;
- that a finite-only implication has an ordinary equational derivation;
- that boundary satisfaction propagates beyond the boundary image;
- that EML is a total binary operation on all complex numbers;
- that EML provides a complete decision procedure for elementary identities;
- that one primitive operation gives a small expression or geometric carrier;
- that `∂² = 0` supplies source/target paths or higher coherence;
- that relative acyclicity implies geometric realization;
- that a quasi-isomorphism is a polygraphic or PL equivalence;
- that phantom cancellation exists in a bare magma without additive or
  inverse-cell structure;
- that a repaired rank skip preserves `Phi`;
- that new higher cells create paths between previously disconnected
  geometric components;
- that the Work-97 counterexample extends to every future presentation; or
- that any frozen Audit-4 theorem status changes.

---

## 19. Questions for the mature program

If the pilot succeeds, the longer program may ask:

1. Which rankwise magma laws are forced purely by globularity and boundary
   homomorphism axioms?
2. How do local and tower-relative implication graphs differ?
3. Which implications lift functorially to higher derivation cells?
4. Can a finite family of boundary-compatible operations generate the
   geometric semantic kernel?
5. Which changes of operation basis preserve geometric locality?
6. Is there a minimal functionally complete operation basis for a declared
   class of carrier semantics?
7. How large is the unavoidable EML or other single-operator geometric
   expansion?
8. Which rank-skips admit private, shared, functorial, or geometrically
   realizable repairs?
9. Do shared-helper Maurer--Cartan equations admit their own finite
   implication or coherent-completion theory?
10. Which equivalence level is preserved by each repair: semantics, homology,
    chain homotopy, higher presentation, or PL geometry?
11. Can dimension-indexed law profiles detect equal-`Phi` geometric
    components that the signed monomial invariant misses?
12. Can a new operation-basis or rank-repair generator cross the frozen
    Work-87 detector while remaining local, certified, and `Phi`-preserving?

---

## 20. Success condition for the future lineage

The direction should be considered established only when one end-to-end
example supplies all of the following:

1. a typed finite dimension-indexed algebra tower;
2. complete implication graphs for its literal bounded panel;
3. correct horizontal proof/countermodel evidence;
4. correct vertical boundary transport with map hypotheses;
5. at least one implication retained as a higher proof cell;
6. one direct rank-skip representation;
7. one adjacent-rank private repair with explicit contraction;
8. one proof-producing change of operation basis, preferably the curated EML
   instance;
9. exact semantic commutation across the compiler and repair; and
10. one certified geometric realization or one exact geometric obstruction.

The strongest publishable outcome would then be a **dimension-indexed
equational atlas with a semantics-preserving rank-completion theorem**.  A
negative geometric realization result would still be valuable if the
algebraic, proof, and chain layers are exact and the failed implication is
identified precisely.

---

## 21. Durable source map

This direction should be read against the following existing material:

- `theory-1.md`, especially Sections 1, 14, 22, 23, and 25.1--25.10;
- `work-51.md` and `work-52.md` for the exact two-operation AC presentation
  and its proof-level coherence boundary;
- `work-79.md` through `work-97.md` for the certified geometric class, frozen
  presentation, detector, component quotient, and coherence separation;
- `work-91.md` for circuit-to-geometry expansion and size conventions;
- `work-97.md` for the distinction between scalar semantic quotient and
  geometric component quotient;
- the Equational Theories Project overview,
  <https://teorth.github.io/equational_theories/>;
- its basic theory and derivability definitions,
  <https://teorth.github.io/equational_theories/blueprint/basic-theory-chapter.html>;
- Odrzywolek's EML source, <https://arxiv.org/abs/2603.21852>; and
- the phantom-pair principles reproduced in Sections 10--12 above, originally
  developed in `~/tmp/phantom_pair_repairs_reference.md`.

The temporary phantom reference is useful background but is not part of the
durable repository.  Future work must rely on the definitions and acceptance
conditions recorded here unless that reference is separately reviewed and
vendored.

---

## 22. Handoff instruction

The first future owner should not begin with EML or a large implication
enumeration.  Begin with Stage D0 and the boundary theory-transfer theorem.
Then complete the tiny finite tower of Stage D1.  Only after the distinction
between local implication, tower-relative implication, boundary-image
transport, and higher proof cells is executable should the lineage add
rank-skips, phantom repairs, EML compilation, or geometric realization.

This ordering is load-bearing.  It ensures that EML is used as a typed
representation theorem, phantom pairs are used as an additive exactification
tool, and neither is mistaken for the missing geometric completeness theorem.
