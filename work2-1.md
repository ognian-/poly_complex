# Work 2-1 — Lineage-2 charter: homology classes as geometric labels on the arithmetic polyhedral complex

Status: charter, problem register, and citation record.  This document opens
the `work2-*` lineage.  It promotes no theorem, modifies no lineage-1 record
(`work-*.md`, `audit-*.md`, `theorem-ledger.json`), and claims no experiment.
Getting this charter right *is* the first work of the lineage.
Independently reviewed (§10); four repairs applied, one substantive
(the P11 inclusion direction).

Date: 2026-08-17

---

## 0. Why a second lineage

`theory-1.md` defines the arithmetic polyhedral complex: vertices carry
labels in `R = Z[X]`, a boundary 2-cell evaluates to the product of its
vertex labels, and a 3-carrier evaluates to

```text
Phi(K) = sum over boundary faces F of  prod_{v in vertices(F)} ell(v)  in Z[X].
```

Works 1–98 studied exactly this object: its circuit syntax, rewrite theory,
Squier homology, carrier certificates, categorical quotients, and — in
Audit 4 — its frozen two-level geometric syntax and the `negative_for_M_total`
kernel verdict.

Throughout lineage 1, homology appeared in exactly three roles:

1. as a **recognition screen** for carriers (integral homology of
   triangulated 3-manifolds; works 60–61, 81);
2. as the **chain complex of proof cells** (Squier complexes of rewrite
   systems; works 15–21, 72–73, 93–95);
3. as **state-sum / partition-function data** (works 30, 35–38, 42–43,
   57–58; the intervening works are the audit-2 ledger W39, the defect /
   Orlik–Terao move algebra W40, and the all-degree stellar classification
   W41 — each cited below under its accurate role).

Never as *semantics*.  Lineage 2 inverts the arrangement:

> **Founding move.**  Let the labels themselves be homology or cohomology
> classes of an ambient manifold `M`, so that the polyhedral complex records
> not only polynomial evaluation but cycles, intersections, coverings, and
> embeddings.  Addition becomes chain addition (symmetric difference over
> `F_2`), multiplication becomes cup product / transverse intersection, and
> the topology of `M` becomes the relation ideal of the arithmetic.

This is a *new semantic object*, not a new theorem about lineage 1's object.
It therefore gets its own lineage, its own ledger rows, and its own move
families.  Nothing is inherited from lineage 1 except tools, fixtures,
precedents, and negative constraints (Section 5).

---

## 1. The founding proposal, restated precisely

This section records the received proposal (`work2-1` input, sections 1–27)
in the form the lineage will use.  Section 6 maps every part of it to a
registered research path; nothing is discarded.

### 1.1 The torus square

```text
H_1(T^2; Z) = Z<a, b>,   H_1(T^2; F_2) = (Z/2)^2 = {0, a, b, a+b}.
```

The square

```text
0 ---> a
|       |
v       v
b ---> a+b
```

is the **Cayley square** of the group `(Z/2)^2`: horizontal movement adds
`a`, vertical movement adds `b`, and `a + a = 0`, `b + b = 0`.  It is to be
read simultaneously four ways (proposal §26):

```text
vector space H_1(T^2; F_2)
        updownarrow
Cayley square of the homology group
        updownarrow
sheet labels of the mod-2 homology cover
        updownarrow
four geometric cycle classes on the torus
```

with the intersection relation `a · b = 1` adjoined, which turns the group
diagram into a **symplectic homology space**.

### 1.2 Homology is already polyhedral

For a cell complex `K`, `C_k(K; F_2)` is the `F_2`-vector space on the
`k`-cells, so a `k`-chain is literally a *subset* of the `k`-cells, and
addition is symmetric difference `A + B = A triangle B`.  A 1-cycle is a
subset of edges with an even number of selected edges at every vertex.  The
four torus elements are represented by the empty set, the horizontal loop,
the vertical loop, and their symmetric difference (homotopic to the diagonal
slope-(1,1) curve).  Hence

```text
polynomial addition  <->  chain addition / geometric superposition,
```

with automatic cancellation `e + e = 0` over `F_2`.

### 1.3 Vertex labels as homological potentials

If vertices carry labels `g(v) in H_1(M; F_2)` and edges `e = (v, w)` carry

```text
lambda(e) = g(w) + g(v)        (subtraction = addition over F_2),
```

then in the torus square every horizontal edge has difference `a` and every
vertical edge difference `b`, and around every face

```text
sum_{e in boundary(F)} lambda(e) = 0,
```

a cocycle-like **flatness** condition.  The hierarchy

```text
vertex potentials --delta--> edge cocycles --delta--> 0
```

is the discrete-gauge-theory shape of the label structure.

### 1.4 The covering-space reading

For connected `M`, the cover associated to `ker(pi_1(M) -> H_1(M; F_2))` has
deck transformation group `H_1(M; F_2)`.  For the torus this is `(Z/2)^2`, so
`0, a, b, a+b` are literally **four sheets**, with an `a`-edge switching
`g -> g + a` and a `b`-edge switching `g -> g + b`.  Generally
`H_1(M; F_2) = (Z/2)^r` gives the vertex set `{0,1}^r` of an `r`-cube.

### 1.5 Cycles and the fundamental homological local move

A class `x in H_k(M; F_2)` is represented by `Z_x = sum c_sigma sigma`
with `c_sigma in F_2` and `partial Z_x = 0`; two representatives are
equivalent exactly when `Z_x + Z_x' = partial W`.  This is the rewrite rule

```text
Z  <->  Z + partial W                      (1)
```

— "push a cycle across the boundary of a higher-dimensional cell" — arguably
the fundamental **homological local move**, with `Z ~ Z + partial F` the
elementary rerouting for a 2-cell `F`.

### 1.6 Intersection, cup product, and geometric multiplication

The torus carries the intersection pairing `H_1 x H_1 -> F_2` with
`a·a = b·b = 0`, `a·b = 1`, giving the full table

```text
 .      | 0  a  b  a+b
 0      | 0  0  0  0
 a      | 0  0  1  1
 b      | 0  1  0  1
 a+b    | 0  1  1  0
```

Over `Z`, `(p,q)·(r,s) = ps − qr` — the determinant — making the entire
algebraic intersection pairing ordinary lattice geometry; primitive vectors
`(p,q)` correspond to simple slope curves and unimodular pairs to bases.
Modulo 2 the determinant is the symplectic form on `F_2^2`; for genus `g`,
`H_1(Sigma_g; F_2) = F_2^{2g}` is a `2g`-cube with symplectic incidence
pairing `J = [[0,I],[I,0]]`.

Under Poincare duality, geometric intersection corresponds to the cup
product:

```text
PD(x bullet y) = PD(x) smile PD(y).                       (2)
```

For the torus, `H^*(T^2; F_2) = F_2[alpha, beta]/(alpha^2, beta^2)`, where
`alpha beta` generates `H^2` and `PD(alpha beta) = [pt]`: the product of the
two one-dimensional directions is literally their geometric intersection.
So the proposal's refinement of the lineage-1 face rule is:

> multiplication need not be a formal product of vertex labels; it can be
> realized geometrically as transverse intersection, with addition as
> symmetric difference of chains — a genuine ring structure.

### 1.7 Cohomology-ring labels and the manifold as relation ideal

Enrich each face label to `ell(v) in H^*(M; R)` and evaluate faces by cup
product:

```text
m(F)      = smile_{v in F} ell(v),
Phi_M(K)  = sum_F m(F)  in H^*(M; R),                      (3)
Z(K)      = PD(Phi_M(K)).                                  (9)
```

Relations such as `alpha^2 = 0` are then enforced *by the manifold*: the
complete pipeline is

```text
polyhedral incidence -> cohomological arithmetic -> homology class
                     -> embedded geometric cycle.
```

Different manifolds give different arithmetic: `S^2` (`F_2[u]/(u^2)`, `|u|=2`),
`T^2` and `T^n` (square-zero degree-one classes; products represented by
coordinate subtori), `RP^n` (`F_2[x]/(x^{n+1})`, `|x|=1`, all powers
nonzero).  In one sentence:

> **the topology of the ambient manifold becomes the relation ideal of the
> arithmetic.**

### 1.8 Group-ring labels, embeddings, duality, and layers

Two further label algebras and two extrinsic layers complete the proposal.

* **Group ring.**  For `H = H_1(M; F_2)`, the group algebra `R[H]` has basis
  `e_h` with `e_g e_h = e_{g+h}` (4); for the torus `e_a e_b = e_{a+b}`,
  `e_a^2 = e_0 = 1`.  This is a *second, distinct* homological algebra —
  multiplication = addition of classes — which must not be confused with the
  cohomology ring, where multiplication = intersection.

* **Embeddings.**  For `i: M -> N`, every cycle carries the pair
  `([x], i_*[x])`; a longitude may be essential on the torus yet bound in the
  ambient space; `H_1(S^1) = Z` does not distinguish the unknot from the
  trefoil — the complement does.  For Heegaard surfaces the subspaces
  `L_± = ker(H_1(Sigma_g) -> H_1(H_±))` are Lagrangian for the intersection
  form, so an embedded surface is encoded by `(H_1(Sigma_g), omega, L_+, L_-)`.

* **Alexander duality and linking.**  `H~_i(S^n − A) = H~^{n−i−1}(A)` (6):
  an embedded `k`-cycle pairs with a dual cell in the complement (for
  `S^1 in S^3`, a meridian generating `H_1(S^3 − S^1) = Z`), suggesting two
  intertwined complexes `K` and `K^vee`.  For disjoint cycles, intersection
  is replaced by linking `lk(A,B) = S · B` with `A = partial S` — the
  transition controlled by choosing bounding chains.

* **Dual cells.**  Barycentric subdivision produces dual cells `sigma^vee`
  of dimension `n − k` with `sigma` meeting `sigma^vee` transversely in one point — an extremely
  geometric model of Poincare duality.  Where subdivision was *problematic*
  for the arithmetic face product (lineage 1's obstruction, Section 4.2
  below), for homology it is *useful*: it constructs the geometry needed to
  read intersection and duality.  The proposal keeps a semantic arithmetic
  complex `K` and a barycentrically constructed homological dual `K^vee`.

* **Three layers.**  Layer A: arithmetic `Phi(K) in Z[X]`.  Layer B:
  intrinsic topology `H_*(K; R)`, `H^*(K; R)`, `smile`, `cap`.  Layer C:
  embedding topology `i_*`, `H_*(N − K)`, linking, normal/dual classes.
  Two complexes may share `Phi` yet differ intrinsically or extrinsically,
  giving the increasingly strong equivalences `~_Phi`, `~_hom`, `~_ring`,
  `~_embedded` — as sets of pairs, `~_embedded subset ~_ring subset ~_hom
  subset ~_Phi` (each stronger relation identifies fewer pairs).

* **Terminal questions** (proposal §27): homology realization of `(H, lambda)`;
  functoriality `Phi(K ox L) <-> [Z_K] bullet [Z_L]`; homology cubes as actual
  cubical subcomplexes with an incidence relation recording intersections;
  embedding classification from the decorated cube; a rewrite system combining
  `Z <-> Z + partial W` with arithmetic moves whose equivalence classes are
  (co)homology-ring elements; and the paired complex `(K, K^vee)` in which
  multiplication of terms literally becomes transverse intersection of dual
  representatives — with `0` the empty cycle and `1` the fundamental class.

---

## 2. The objects lineage 2 will define (informally; frozen in Work 2-2)

The charter fixes terminology now so later works cannot drift.

* An **H-labelled complex** is a polyhedral complex (lineage-1 regular cell
  syntax; semantic vertices only, inert mesh policy inherited) whose vertices
  carry labels in one of the typed alphabets:

  ```text
  A_grp : g(v) in H_1(M; F_2)                (potential labels)
  A_cup : ell(v) in H^*(M; R)                (cohomology-ring labels)
  A_alg : ell(v) in R[H_1(M; F_2)]           (group-ring labels)
  ```

* **Coefficient and orientation typing** (frozen in Work 2-2).  `F_2`
  coefficients are the lineage default: graded-commutativity signs are then
  invisible, so `m(F) = smile_{v in F} ell(v)` needs no ordering convention.
  `Z`-coefficient `A_cup` additionally requires `M` closed oriented *and* a
  declared ordered-face convention.  Non-orientable carriers — including the
  `RP^2` separator of P7 — are handled over `F_2` only.

* **Edge differences** `lambda(e) = g(w) + g(v)` and the **face flatness**
  condition `sum_{e in boundary F} lambda(e) = 0`.
* **Cup-face evaluation** `Phi_M` as in (3), and the **geometric cycle**
  `Z(K) = PD(Phi_M(K))` when `M` is closed oriented.
* **Layered enrichment** (A/B/C) and the four equivalence relations.
* **Move families**: homological local moves `Z <-> Z + partial W` and
  eventual arithmetic-cum-homological schemata — each with its own frozen
  locality contract, never silently imported from lineage 1's `M_total`.

The intended dictionary, to be earned step by step:

```text
addition        = chain addition / symmetric difference
multiplication  = cup product / transverse intersection
0               = empty cycle
1               = fundamental (unit) class
relations       = geometry of the ambient manifold
```

No line of this dictionary is a theorem yet.  Each is a target.

---

## 3. The base case: lineage 2 extends `theory-1.md`, it does not replace it

`theory-1.md` §6 already encodes the polynomial as a cohomology class: the
face evaluation is a 2-cochain `mu_K in C^2(partial K; Z[X])` with
`delta mu_K = 0`, and

```text
<mu_K-class, [S]> = Phi(K)                     (theory eq. 7)
```

machine-checked in `exp05_topology.py` (`apoly/topology.py::
decorated_cup_value`), with the Eilenberg–Mac Lane formulation
`f_K : S -> K(Z[X], 2)` (§6.2) and the multi-component refinement
`H^2(partial K) = R^r` (§6.3).

Lineage 2 generalizes the *coefficient target*: from the free formal ring
`Z[X]` to a geometrically presented ring `H^*(M; R')`, with `smile` in place
of the formal product.

* `M = pt`: `H^*(pt; Z[X]) = Z[X]` in degree 0 and `smile` is the ordinary
  product, so `Phi_pt = Phi` and the decorated equivalence of theory §6.1
  (eq. 8) is recovered verbatim.  **The existing theory is the point-manifold
  case of the new one.**
* `M != pt`: `Phi_M` is graded and satisfies manifold relations; it is a
  *new invariant*, not a reformulation of `Phi`.

This descent relation is the lineage's first regression surface: every
implementation of `Phi_M` must reduce to `exp05`'s behaviour at `M = pt`.

Lineage 1's §5 result — ordinary homology and homotopy are *neither sound nor
complete* for polynomial equality — remains true and is what forces the
design: homology enters as **decoration (labels)**, never as the classifier
of arithmetic equality.  Conversely (Work 58's precedent, Section 5.3), the
new labels are not required to recover formal `Phi`.

---

## 4. Binding constraints inherited from lineage 1

Four negative results constrain lineage 2 from day one.

1. **The subdivision obstruction** (`theory-1.md` §10; works 35, 41).  The
   face product is not stellar-invariant (`abc != v·(ab+bc+ca)`), and the
   classification of invariant face-*weights* is stark: the only
   stellar-invariant face-weight is the Vandermonde `(x−y)(x−z)(y−z)`
   (totally alternating; the symmetric one is zero, char ≠ 3), and all-degree
   solutions form a coboundary family of dimension `floor((D−1)^2/4)`
   (`exp50`, `exp56`).  Consequence: **`Phi_M`-invariance under
   subdivision/Pachner moves is an open problem to be tested, never an
   assumption.**  The proposal's own reading — subdivision *constructs the
   dual complex* rather than preserving arithmetic (§1.8) — is the stance
   consistent with lineage 1.  The theory's three remedies (semantic
   macrofaces, transferred face cochains, correction complexes) remain
   available; "transferred face cochains" is precisely `mu`-transfer.
2. **The kernel verdict** (Work 88).  `M_total = M_v union M_h` does *not*
   generate the scalar geometric kernel (`negative_for_M_total`; the
   `K0 / G(empty)` pair stays disconnected).  Lineage 2 defines its own move
   families and cites Work 88 whenever a temptation arises to import
   lineage-1 generators.
3. **Recognition trust typing** (works 60–61, 81).  Incidence plus integral
   homology does not recognize balls or spheres: the 16-vertex/90-tetrahedron
   Poincare homology sphere passes every homology screen that the 3-sphere
   passes, and is separated only by `|Hom(pi_1, A_5)| = 121 vs 1`
   (`Z_{A5,1} = 121/60 vs 1/60`).  Ambient manifolds used as label carriers
   enter only as `CertifiedBall`-class fixtures with replayable homology and
   `pi_1` certificates, never as screen-passers.
4. **Presentation-level traps** (works 8, 46, 58, 72, 73, 75, 91).
   Categorified/graded data with the right Euler characteristic need not be
   move-invariant (CatPhi); state-space enrichments can fail to recover
   formal values (kernel contains `a − b`); a doubled filler can leave `Z/2`
   torsion; naive relabelling functoriality breaks at the first transposition
   (the failed `FI` upgrade); a homology profile is not a spectrum; and
   `2^n`-face lower bounds forbid silent succinctness claims.  Each is cited
   at the specific path it guards (Section 6).

---

## 5. Citation register from lineage 1

Nothing in `work-*.md` studied homology-as-labels.  The following are cited
as **engines** (reusable implementations), **precedents** (nearest existing
analogues), **guardrails** (binding negatives), and **methodology**.

### 5.1 Engines

| Work | Artifact / experiment | Cited for |
|---|---|---|
| W15–W21 | `apoly/squier.py`, Lean `SquierComplex.lean`; `exp30` | machine-checked chain complexes `C_k`, `partial^2 = 0`, `Acyclic`, and the **contracting homotopy `partial h + h partial = id`** of a cone (W18; ambient full-simplex scope — the transfer to genuine Squier fibres is retracted by the standing work-18 banner) — the certified form of the bounding chain `W` in `Z <-> Z + partial W` |
| W83 | `apoly/kernel_gap.py`; `exp98` | interface-graded free abelian occurrence groups, relative-evaluation matrices `dPhi`, incidence matrices `dM`, chain condition `dPhi·dM = 0`, exact Smith/Hermite normal forms with torsion and lift/no-lift certificates — the engine for intersection-pairing and realization computations (path P5, P10) |
| W60/W61 | `apoly/recognition.py`; `exp75` | pinned Regina/Sage backend and the certified fixture library: one-tetrahedron and cyclic 7-tetrahedron solid tori (boundaries = certified `T^2`), `S^2 x S^1`, `T^3`, `S^2 x I`, 16-vertex/90-tetrahedron Poincare sphere — the ambient carriers for the torus square |
| W81 | `apoly/proof_recognition.py`; `exp96` | `CertifiedBall`/`RecognizedBall` typing, replayable homology and `pi_1` certificates, positive/negative certificate discipline |
| W30 | `apoly/pachner.py`; `exp45` | guarded `1<->4`, `2<->3` moves with replayable histories — the test harness for `Phi_M` move behaviour (P6) |
| W46 | `apoly/certification.py`; `exp61` | integral chain maps/homotopies, coefficientwise cancellation, Pachner-history replay, `pi_1` finite-target enumeration |
| W26/W29 | `apoly/bfsquier.py` | Cayley 2-complex builder (universal cover of a presentation) with `b_1` measurement — reusable for the cover/cube constructions (P1, P3) |

### 5.2 Precedents

| Work | Result | Nearest analogue in lineage 2 |
|---|---|---|
| theory §6 + `exp05` | `mu_K in H^2(partial K; Z[X])`, eq. (7)/(8) | the `M = pt` base case (Section 3) |
| W9 | von Staudt gadgets (`exp24`, `apoly/incidence.py`): addition by 7-primitive parallelogram, multiplication by 4-line projectivity, negation by harmonic conjugate | lineage 1's existing *multiplication-as-geometric-construction* semantics; projective where lineage 2 is homological (P6) |
| W35/W41 | Vandermonde uniqueness; all-degree coboundary family (`exp50`, `exp56`) | the classification any face-weight enrichment must engage (P6, guardrail 1) |
| W43 | branched `Z/2` DW data: `Z_epsilon(M) = (1/2) sum_{alpha in H^1(M;F_2)} (−1)^{epsilon<alpha^3,[M]>}`, separating `RP^3` from `S^3` (`exp58`) | the corpus's only working construction that sums over `H^1(M; F_2)` with cup powers (P6) |
| W9/W40/W53 | Orlik–Solomon NBC bases; Orlik–Terao reciprocal/closure (ledger `incidence.orlik-solomon-betti`, `incidence.orlik-terao-reciprocal`, `incidence.orlik-terao-closure`) | computed cohomology rings of complements: existing "ambient topology supplies relations" instances (P6) |
| W68/W76/W77 | matroid Chow rings with pinned Poincare duality / Hard Lefschetz / Hodge–Riemann (ledger `incidence.matroid-hodge-rigidity`) | graded PD rings as alternative label targets (P6, P7) |
| W45 | equal-`Phi` pairs separated by pure linking vectors `(0,0,0)` vs `(1,0,0)`; reduced-Burau Alexander specialization (`exp60`; ledger `braid.groupoid-phi-refinement`, `link.reduced-burau-alexander`) | the corpus's one existing Layer-C result: extrinsic data strictly refines scalar `Phi` (P8, P9, P11) |
| W57 | certified integral `E8` linking lattice (diagonal `±2`, edges `+1`, signature `±8` by Sylvester), Seifert plumbing, surgery trace (`exp72`, `apoly/modular.py`) | intersection/linking forms as exact lattice geometry (P5, P9) |
| W69 | associahedral comparison, minimal Koszul coordinate, syzygies over `QQ[a,b]` (`exp84`) | defect-linearization tool if cup-product defects of `Phi_M` are computed (P6) |
| W72 | three-vertex fixture with `H_1 = Z`: primitive filler kills the class, doubled filler leaves `Z/2` (`exp87`) | the corpus's one literal instance of mod-2 homological rewrite behaviour `e + e = 0` (P4) |

### 5.3 Guardrails

| Work | Negative | Guards |
|---|---|---|
| theory §5 + `exp05` | homology/homotopy neither sound nor complete for `Phi`-equality | labels are decoration, never the invariant (Section 3) |
| W88 | `negative_for_M_total`; no diagonal all-locality certificate | no silent import of lineage-1 move generators (guardrail 2) |
| W58 | TV-type boundary state spaces cannot recover `QQ[a,b]`-valued `Phi` (kernel contains `a − b`; `End_C(1) = k` dimension obstruction) | `Phi_M` is stated as a new invariant; no "recovery of `Phi`" claims (P6, P11) |
| W8 + W46 correction | `CatPhi` has `chi = Phi` but is presentation-level, not move-invariant | any graded/homological enrichment must prove move-invariance or be typed presentation-only (P11) |
| W75 | a homology profile is not a spectrum | label/invariant separation discipline (P10, P11) |
| W73 | failed `FI` upgrade: first naive transposition breaks the degree-one chain square | relabelling homology generators is a *proved* functoriality obligation, not notation (P1, P3) |
| W91 | `2^n` active-face lower bound for `prod (1 + x_i)` circuits | no succinctness claims for homology labels without explicit size maps (P6) |
| W60/W61 correction | `|Hom(pi_1,A_5)| = 121` vs `1` separates a homology sphere from `S^3` | ambient manifolds enter as certified fixtures only (guardrail 3) |

### 5.4 Methodology

W39 (ledger schema, visible-supersession corrections), W47 (typed contracts
and trust boundary), W79 (quantifier/locality contracts, anti-forgery gates:
no evaluator-oracle guards, no target-dependent schemas, no whole-input
metavariables), W87 (preregistered falsifier discipline, timeouts are
`unknown`).  Lineage 2 adopts all four, and the review architecture: every
`work2-N` receives an independent read-only attack recorded in its log.

---

## 6. Research-path registry

Every path below carries the founding-proposal section map, its lineage-1
citations, and a first executable step.  Paths are registered in dependency
order; each is expected to consume one or more `work2-N` chunks.

### P1 — Homology cubes and the Cayley representation

**Content** (proposal §1, §4, §18, §26).  `H_k(M; F_2) = (Z/2)^r` as the
vertex set of the `r`-cube `{0,1}^r`; cube edges realize `x <-> x + z_i`;
squares express commutativity of additions; cubes express threefold
coherence; the torus square is the `r = 2` instance; adjoin the symplectic
pairing to obtain the symplectic homology cube of §21.
**Citations.**  W26/W29 (Cayley builder), W83 (SNF engine), W73 (relabelling
functoriality trap).
**First step.**  Compute certified `H_1(T^2; F_2)` with explicit cycle
representatives on a certified torus fixture (W60/W61 boundary); build the
4-vertex square with all four readings realized as data (group elements,
cover sheets, cycle subsets); check cube-edge commutativity squares.

### P2 — Potentials and flatness

**Content** (§3).  `g: V -> H_1(M; F_2)`, `lambda(e) = g(w) + g(v)`, face
flatness `sum lambda = 0`; the discrete-gauge hierarchy
`potentials -> delta -> cocycles -> delta -> 0`.
**Citations.**  W83 (cocycle checking discipline), W43 (the corpus's `H^1`
sums).
**First step.**  Implement `lambda` and the flatness certificate; classify
which labelings are exact (coboundaries) versus flat-non-exact on the torus
square fixture.

### P3 — The mod-2 homology cover

**Content** (§4).  `ker(pi_1 -> H_1(M; F_2))` and its deck group
`H_1(M; F_2)`; sheets as labels; `a`-edges switch `g -> g + a`; the square as
a local picture of the cover.
**Citations.**  W26/W29 (universal-cover construction), W61 (`pi_1`
presentations of fixtures), W73 (functoriality).
**First step.**  Construct the 4-sheet cover of the torus fixture
combinatorially; verify the deck action against the computed `pi_1 -> H_1`
map.

### P4 — Cycle representatives and the homological local move

**Content** (§2, §5, §27-Rewrite).  `F_2`-chains as subsets; symmetric
difference; `Z <-> Z + partial W` as a rewrite rule; `e + e = 0`; confluence
modulo boundaries; combination with arithmetic moves.
**Citations.**  W15–W21 (chain complexes; W18's cone contraction as the
certified `W`, consumed in its ambient-simplex scope — a genuine-Squier-fibre
contraction is *not* available and must be rebuilt if P4 needs it), W72
(doubled-filler `Z/2` fixture), W46 (chain homotopies).
**First step.**  A rewrite system on `F_2` 1-cycles of the torus fixture
with rules `Z -> Z + partial F`; check local confluence modulo boundaries and
record equivalence classes as elements of `H_1`.

### P5 — Intersection algebra and lattice geometry

**Content** (§6, §19, §20, §21).  The `4 x 4` mod-2 table on the torus; the
determinant form `(p,q)·(r,s) = ps − qr` over `Z`; primitive classes and
slope curves; unimodular pairs; genus-`g` symplectic cubes.
**Citations.**  W57 (exact lattice certification), W83 (incidence matrices),
W9 (von Staudt arithmetic — the projective sibling).
**First step.**  Compute intersection matrices on certified surface carriers;
verify the full torus table both mod 2 and integrally on primitive lattice
vectors.

### P6 — Geometric multiplication, `Phi_M`, and manifold relation ideals

**Content** (§7–§11, §25).  Cup-face evaluation `m(F) = smile ell(v)`;
`Phi_M in H^*(M; R)`; `Z(K) = PD(Phi_M(K))`; `alpha beta -> [pt]` on the
torus; relation ideals `S^2 / T^2 / T^n / RP^n`; invariance under moves as
the central open problem.
**Citations.**  theory §6 + `exp05` (base case), W35/W41 (Vandermonde
constraint), W30 (Pachner harness), W43 (`alpha^3` state sums), W40/W53/W68/
W76/W77 (relation-ideal precedents), W58 (no-recovery guardrail), W91
(succinctness guardrail).
**First step.**  Implement `Phi_M` for `M = T^2` over
`F_2[alpha,beta]/(alpha^2,beta^2)`; regress against `M = pt` (`exp05`
parity); measure its behaviour under guarded Pachner moves (expected: not
invariant without correction — that measurement is the result).

### P7 — Group-ring labels and the two-algebra comparison

**Content** (§12).  `R[H_1(M; F_2)]` with `e_g e_h = e_{g+h}`, `e_0 = 1`;
the square as a multiplication diagram; the strict distinction between
"multiplication = addition of classes" and "multiplication = intersection".
**Citations.**  W43 (pointed `Z/2` data), W68/W76/W77 (graded rings).
**First step.**  Both multiplication tables on `{0, a, b, a+b}` side by side.
The first theorem candidate of the lineage lives here: over `F_2`,
`F_2[(Z/2)^2] = F_2[x,y]/(x^2,y^2) = H^*(T^2; F_2)` as *ungraded* algebras
(via `e_a -> 1 + alpha`), but the isomorphism forgets the grading and the
intersection form, and the two algebras *separate* already at `RP^2`
(`H^*(RP^2; F_2) = F_2[x]/(x^3)` with `x^2 != 0`, versus
`F_2[Z/2] = F_2[u]/(u^2)` with `u^2 = 0`).  Characterize the manifolds where
they agree: machine-checkable on the fixture library.

### P8 — Embeddings, Heegaard data, decorated cubes

**Content** (§13, §14, §22).  The pair `([x], i_*x)`; intrinsic-versus-
extrinsic triviality; bounding chains as embedding data; Lagrangian pair
`(L_+, L_-)`; the embedding-decorated homology cube.
**Citations.**  W45 (linking separator), W57 (surgery/plumbing), W61
(`S^3`/complement fixtures), W75 (profile-vs-invariant discipline).
**First step.**  Implement `i_*` on a certified pair (torus boundary inside a
solid-torus fixture); verify a longitude bounds on one side; compute the
`(H_1, omega, L_+, L_-)` datum for a genus-1 Heegaard splitting fixture.

### P9 — Alexander duality, linking, and the dual complex `K^vee`

**Content** (§15, §16, §17).  Complement homology; meridians; dual linking
cells; linking as extrinsic multiplication for disjoint cycles; barycentric
dual cells `sigma^vee` meeting `sigma` in one point; the paired
complexes `(K, K^vee)`; subdivision as *constructor* of duality rather than
preserver of arithmetic.
**Citations.**  theory §10 + W35/W41 (the obstruction that forces this
reading), W30/W46 (move machinery), W45/W57 (linking).
**First step.**  Build `K^vee` on a small certified fixture; check the
point-incidence certificates; implement `lk(A, B)` for disjoint cycles and
verify `lk` on the W57-style plumbing data.

### P10 — Certified computability of the label algebra

**Content** (§23).  Betti numbers and torsion by Gaussian elimination /
Smith normal form; explicit cycle representatives and bounding chains;
inclusion-induced maps; intersection matrices after dualization; cup products
from diagonal data.
**Citations.**  W15–W21 (Lean floor), W81 (certificate typing), W83 (SNF
engine), W60/W61 (fixtures).
**First step.**  A certified `H^*(M; F_2)` computation with explicit
cycle/bounding certificates on the torus and `RP` fixtures; Lean surface for
the `F_2` chain algebra.

### P11 — The three-layer hierarchy and separation discipline

**Content** (§24).  Layers A/B/C; equivalences as sets of pairs
`~_embedded subset ~_ring subset ~_hom subset ~_Phi` (increasingly strong:
fewer pairs identified at each step); pairs separated at each level.
**Citations.**  W45 (a completed `~_Phi`-vs-linking separation), W58, W8/W46,
W75 (presentation-level traps), W88 (the scalar kernel verdict).
**First step.**  A fixture table: for each adjacent pair of levels, one
certified pair of complexes agreeing at the weaker level and separated at
the stronger.

### P12 — The six terminal questions

**Content** (§27).  (i) homology realization of `(H, lambda)`; (ii)
functoriality `Phi(K ox L) <-> [Z_K] bullet [Z_L]`; (iii) homology cubes as
cubical subcomplexes with an incidence relation; (iv) embedding
classification from decorated cubes; (v) the combined rewrite system;
(vi) dual polyhedral arithmetic `(K, K^vee)` with multiplication =
transverse intersection, `0 = empty`, `1 = fundamental class`.  These are
the lineage's long targets; each becomes a `work2-N` only after its
prerequisite paths have fixtures.

### Coverage check

```text
proposal §1,4,18,26 -> P1      §2,5 -> P4        §3 -> P2
§4 -> P3 (and P1)             §6,19,20,21 -> P5   §7,8,9,10,11,25 -> P6
§12 -> P7                     §13,14,22 -> P8     §15,16,17 -> P9
§23 -> P10                    §24 -> P11          §27 -> P12
```

All twenty-seven sections are registered; none is discarded.

---

## 7. Ledger and conventions proposal

New stable identifiers (prefix `homology.`), inserted only when
implementation begins (Work 2-2), following the W79 gate — no lineage-1
record is modified:

| Work | identifier |
|---|---|
| 2-2 | `homology.label-contract`, `homology.torus-square` |
| 2-3+ | `homology.potential-flatness`, `homology.homology-cover`, `homology.local-move-rewrite`, `homology.intersection-table`, `homology.cup-face-evaluation`, `homology.group-ring-labels`, `homology.algebra-comparison`, `homology.embedding-decoration`, `homology.dual-complex`, `homology.layer-separation` |

Conventions:

* logs `work2-N.md`; modules under `apoly/` (beginning with
  `apoly/homology_labels.py`) that only *read* lineage-1 modules
  (`topology`, `recognition`, `kernel_gap`, `certification`, `pachner`,
  `incidence`) and never mutate them;
* experiments numbered `exp201+` (`exp201_homology_labels.py` first), one
  deterministic fail-fast experiment per work;
* trust vocabulary unchanged (`proved`, `computed`, `finite_evidence`,
  `conditional`, `open`, `refuted`, `retracted`, `definition`, `screen`,
  `presentation_only`);
* labels attach to semantic vertices only; mesh and interior vertices are
  inert (Work 80 policy); anti-forgery gates of W79 apply to any
  homology-label move schema;
* every `work2-N` log carries status, artifacts, adversarial controls,
  nonclaims, and an independent-review block.

---

## 8. Nonclaims

* This charter proves nothing.  In particular it does not claim `Phi_M`
  exists as a move-invariant, that the dictionary of Section 2 holds, or
  that the torus square's four readings coincide beyond their verified
  fixture instances.
* It does not reopen, weaken, or reinterpret any lineage-1 record; Work 88's
  verdict, Work 35/41's classification, and theory §5 stand untouched.
* The `M = pt` base case is a *regression requirement* on implementations,
  not a theorem that `Phi` and `Phi_pt` agree in all future enriched syntaxes.
* No claim that homology labels recover, refine, or classify scalar `Phi`
  (W58 guardrail); separation results, when earned, go the other way.

---

## 9. Suggested Work 2-2 — the label contract and the torus square

The first implementation chunk fixes the object and realizes the founding
square end to end.

Implementation cut:

* freeze the typed label alphabets `A_grp`, `A_cup`, `A_alg` (Section 2),
  their equality conventions, and the inert-mesh policy; adopt the W79
  anti-forgery gates verbatim (no evaluator-oracle guards, no
  target-dependent rules);
* build the certified `T^2` fixture (boundary of the W61 cyclic solid-torus
  fixture, or a direct minimal regular-CW torus with a replayable homology
  certificate); compute `H_1(T^2; F_2) = (Z/2)^2` with explicit cycle
  representatives `z_a, z_b` via the W83/W81 engines;
* realize the square: vertices `{0, a, b, a+b}`; potentials; edge
  differences `lambda`; face-flatness certificate (P1, P2);
* both multiplication tables side by side (P7): group algebra
  `e_g e_h = e_{g+h}` and cohomology `F_2[alpha,beta]/(alpha^2,beta^2)`;
  the full mod-2 intersection table and the integral determinant form on
  primitive lattice vectors (P5);
* first theorem target (P7): the ungraded algebra isomorphism for `T^2`
  (`e_a -> 1 + alpha`) and its failure at `RP^2` — with the fixture
  computation over the W60/W61 `RP` data if available, else an abstract
  certified computation;
* `M = pt` regression against `exp05` behaviour (Section 3).

Likely artifacts: `apoly/homology_labels.py`,
`experiments/exp201_homology_labels.py`, ledger rows
`homology.label-contract` and `homology.torus-square`, `work2-2.md`.

Adversarial controls: orientation reversal of the carrier; a non-flat
potential labeling offered as flat; a mesh vertex leaking into a label; a
basis change `(a,b) -> (a, a+b)` silently treated as the identity on labels
(the W73 trap); the group-algebra table passed off as the cohomology table;
`M = pt` regression failing silently.

Exit condition: the square exists as certified data in all four readings,
both multiplication tables are checked, the flatness certificate is
replayable, and the first algebra-comparison instance is recorded with its
exact status.

Nonclaim: Work 2-2 does not define `Phi_M` on general complexes, does not
assert any move invariance, and does not touch `K^vee`, covers, or
embeddings — those belong to P3, P6, P8, P9 and later chunks.

Suggested ordering after Work 2-2: P6's `Phi_M` on the torus with the
Pachner-behaviour measurement (the lineage's first open-probe), then P4's
local-move rewrite system, interleaved with P2/P3 certificates as needed.

---

## 10. Independent review record

A read-only adversarial review of this charter verified, at file level, every
lineage-1 citation (artifacts, experiments, ledger wording, module names,
`exp201+` numbering against the existing `exp1`–`exp113` surface, the
`homology.*` namespace vacancy, and the `negative_for_M_total` scope), and
recomputed the mathematical content (the 4x4 mod-2 intersection table, the
`S^2`/`T^2`/`T^n`/`RP^n` ring presentations, the `M = pt` descent, and the
P7 change of basis `e_a -> 1 + alpha`, including its invertibility mod 2 and
the `RP^2` separation by dimension).  The coverage map of §6 was re-derived
against all twenty-seven proposal sections at content level; nothing was
found silently dropped.

Findings and repairs:

| id | finding | repair applied |
|---|---|---|
| D1 | P11's inclusion chain was inverted: as sets of pairs, stronger equivalence means *fewer* pairs, so the registered chain contradicted both §1.8 and P11's own first step | chain reversed in §1.8 and P11 to `~_embedded subset ~_ring subset ~_hom subset ~_Phi`, with the "increasingly strong / fewer pairs" gloss made explicit |
| D2 | `A_cup` coefficient/orientation typing was under-specified: `m(F)` is ordering-dependent over `Z` (graded commutativity), and the P7 separator `RP^2` is non-orientable | new §2 bullet: `F_2` default; `Z`-coefficient `A_cup` requires closed oriented `M` plus a declared ordered-face convention; `RP^2` over `F_2` only |
| D3 | the W18 citation inherited no scope caveat: the cone contraction `partial h + h partial = id` survives Audit-2 only for the ambient full simplex; the Squier-fibre transfer is retracted | scope qualifier added to the §5.1 row and to P4's citation, with the explicit obligation that P4 rebuild a fibre-level contraction if it needs one |
| D4 | §0's role-3 work range `30, 35–43, 57–58` swept in works 39–41, for which "state-sum/partition-function data" is not the accurate descriptor | range narrowed to `30, 35–38, 42–43, 57–58` with a pointer for the intervening works |

Disposition: accepted; all four repairs applied; no change to the path
registry, the citation content, the Work-2-2 scope, or any nonclaim.  The
review also confirmed as deliberate: the 2026-08-17 compilation date, the
split of proposal eq. (3) into `m(F)`/`Phi_M`, and the trust typing of the
`M = pt` descent as a regression requirement rather than a theorem.
