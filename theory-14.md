# Arithmetic Polyhedral Complexes — Coherent Fibered Descent

## Post–Work-242 successor theory

## Abstract

Theory 13 found the correction tower

\[
GR-SF=dQ+Qd,
\qquad
Q_{21}=Q_2R_1+S_2Q_1,
\qquad
Q'-Q=dH-Hd,
\]

but left two exact gaps. First, a homotopy-commutative square does not carry
literal kernels functorially. Second, no available extracted representation
simultaneously retained lazy indexed structure, correction \(Q\), proof
provenance, and secondary coherence \(H\).

Works 230–242 close both gaps. The correct replacement for the failed strict
kernel is the homotopy fiber

\[
\operatorname{Fib}(F)_n=C_n\oplus A_{n+1},
\qquad
d_F=\begin{bmatrix}d_C&0\\-F&-d_A\end{bmatrix},
\]

including its indispensable degree \(-1\) term. A supplied correction induces
the forced comparison

\[
N_Q=\begin{bmatrix}R&0\\-Q&S\end{bmatrix}.
\]

Corrected fiber maps compose strictly with pasted \(Q\). A supplied
degree-two \(H\) becomes a chain homotopy between direct and pasted fiber
maps. Arbitrary rectangular integral coefficient change commutes with the
fiber comparison, correction pasting, secondary homotopy, finite sparse
restriction, and compatible gluing.

This algebraic law recurs in two independently constructed virtual carriers:

- a factor-resolution carrier with a contractible coherence thickening,
  factor/ETP proof adapter, and COPY conormal boundary;
- a sheet-lifted EML/branch carrier with logarithm domains, simultaneous deck
  transport, and a rank-skipped branch filler.

Both retain \(Q\), child provenance, and nonzero \(H\) in closed observations
inside an ambient family of size \(10^{12}\) without enumerating the ambient
family. They are not semantically identified. Their recurrence establishes a
common operation on typed complexes while showing that carrier meaning lives
in separately admitted boundary structure.

The fold/HDAG line now meets this operation exactly: transition edges form an
integral resolution of the fold fiber, while missing historical fillers leave
homology. Correction-support geometry supplies useful angles, curvature
proxies, and distortion measurements, but is not a semantic classifier.
Typed extraction can finally choose direct, pasted, or full coherent lazy
representations under a declared target cost.

The resulting synthesis is

\[
\boxed{
\text{arranged computation}
=
\text{typed carrier}
+\text{fold}
+\text{resolution}
+\text{fiber}
+\text{coherence tower}
+\text{coefficient transport}
+\text{admitted semantics}.}
\tag{14.1}
\]

This is a substantial step toward a global theory. It is not yet a generic
stack, bicategory, compiler IR, or fixed operation-per-dimension ontology.

## 1. Immutable predecessor boundary

Theory and Ledger 13 remain byte-identical evidence:

```text
1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024  theory-13.md
05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759  theorem-ledger-13.json
```

Theory 14 is additive. The campaign is the linear series `Work 230` through
`Work 242`. Work 230 froze a 32-point tournament before the probes. Works
231–239 supplied the evidence. Work 240 selected the exact intersection.
Work 241 promoted it. Work 242 reconstructed the mathematics from fresh
integer matrices before comparing it with the promoted implementation.

No predecessor experiment was replayed as a trust ritual. Evidence identity
was frozen by source and report digest; new work was spent on new
constructions and falsifiers.

## 2. The discovery surface

The campaign deliberately mixed one central derivation with orthogonal
probes.

| work | question | exact outcome |
|---:|---|---|
| 231 | what replaces failed kernel transport? | homotopy fiber with forced \(-Q\) block |
| 232 | do coefficient change and restriction commute? | yes, for rectangular integral maps and literal sparse support |
| 233 | can factor data retain \(Q/H\) lazily? | yes, after a noncanonical requested-block coherence thickening |
| 234 | does the mechanism recur analytically? | yes, in an independent EML/branch local-system carrier |
| 235 | what lives in an HDAG fold fiber? | transition edges contract 34 fold classes; absent history fillers remain visible |
| 236 | can factor correction enter ETP/COPY proof geometry? | yes through a declared adapter; the anti-normal exposes parity two |
| 237 | do support metrics reveal structure? | partly; they discriminate mechanisms but do not determine meaning |
| 238 | can extraction use real lazy coherent candidates? | yes; six lazy-\(Q\) and two full-\(Q/H\) candidates exist |
| 239 | what law survives both carriers? | fiber/paste/\(H\)/coefficient/restriction interchange |
| 240 | which scope deserves promotion? | coherent fibered descent, uniquely 32/32 |
| 241 | what is the largest exact theorem? | generic algebraic spine plus two bounded semantic corollaries |
| 242 | does a clean reconstruction agree? | 23 independent checks and 11 comparisons, with zero failures |

The central result was therefore not chosen because it sounded global. It was
the only candidate that simultaneously survived exact algebra, falsifiers,
independent recurrence, lazy coherence, interchange, topological contact,
geometric scrutiny, and bounded auditability.

## 3. Definitions

### Definition 14.3.1 — typed homotopy square

Let \(C,A,D,B\) be bounded finite free integral chain complexes. A typed
homotopy square consists of chain maps

\[
F:C\to A,
\quad G:D\to B,
\quad R:C\to D,
\quad S:A\to B,
\]

and a supplied degree-\(+1\) map

\[
Q_n:C_n\to B_{n+1}
\]

satisfying

\[
GR-SF=d_BQ+Qd_C.
\tag{14.2}
\]

The equation checks \(Q\); it does not infer \(Q\) from endpoints. Carrier
roles, basis interfaces, and semantic meaning are part of the surrounding
type.

### Definition 14.3.2 — homotopy fiber

For \(F:C\to A\), define

\[
\operatorname{Fib}(F)_n=C_n\oplus A_{n+1},
\tag{14.3}
\]

with differential

\[
d_{operatorname{Fib}(F)}
=
\begin{bmatrix}
d_C&0\\
-F&-d_A
\end{bmatrix}.
\tag{14.4}
\]

The degree range begins at \(-1\). In particular,

\[
\operatorname{Fib}(F)_{-1}=A_0.
\]

This lower coordinate stores the explicit nullhomotopy data that a literal
kernel discards.

### Definition 14.3.3 — corrected fiber comparison

For a typed homotopy square, define

\[
N_Q=
\begin{bmatrix}
R&0\\
-Q&S
\end{bmatrix}
:
\operatorname{Fib}(F)\to\operatorname{Fib}(G).
\tag{14.5}
\]

It is called a comparison. It is not called an equivalence without separate
isomorphism, retract, or quasi-isomorphism data.

### Definition 14.3.4 — pasted correction

For composable corrected squares \(1\) and \(2\), set

\[
Q_{21}=Q_2R_1+S_2Q_1.
\tag{14.6}
\]

The order is typed. It is exactly the lower-left block forced by multiplying
the two fiber comparisons.

### Definition 14.3.5 — secondary fiber coherence

Let \(Q_{\rm direct}\) and \(Q_{\rm paste}\) fill the same outer square. A
secondary comparison is a supplied degree-\(+2\) map

\[
H_n:C_n\to B_{n+2}
\]

with

\[
Q_{\rm direct}-Q_{\rm paste}=dH-Hd.
\tag{14.7}
\]

It induces a degree-\(+1\) fiber homotopy \(T_H\) whose sole nonzero
off-diagonal block is \(H\). A closed correction discrepancy need not admit
such an \(H\); its Hom-complex class is retained as an obstruction.

### Definition 14.3.6 — rectangular coefficient transport

For an arbitrary integral matrix

\[
u:\mathbb Z^k\to\mathbb Z^\ell,
\]

tensor upper complexes and folds with \(\mathbb Z^k\), lower complexes and
folds with \(\mathbb Z^\ell\), and vertical data \(R,S,Q,H\) with \(u\).
The map \(u\) may be zero, rectangular, or noninvertible.

### Definition 14.3.7 — closed sparse coherent observation

A finite observation names typed basis roles and is closed when every
differential, fold, comparison, correction, provenance, and secondary cell
needed by its declared columns remains in the observation or its explicit
halo. Two observations are compatible when their typed entries and integral
coefficients agree literally on the overlap.

Compatible observations have a unique sparse union. This is an algebraic
support statement; semantic gluing requires an independently admitted carrier
law.

### Definition 14.3.8 — admitted semantic carrier

A semantic carrier supplies constructors and guards interpreting the generic
chain data. Examples include factor occurrences, ETP proof signatures, COPY
conormal modules, EML occurrence diamonds, logarithm domains, sheet/deck
actions, HDAG histories, metric structures, and extraction costs.

Admission is directional:

\[
\text{semantic carrier}\longrightarrow\text{coherent chain spine}.
\]

No inverse reconstruction is assumed.

## 4. Coherent Fibered Descent Theorem

### Theorem 14.4.1 — corrected homotopy-fiber transport

Every typed homotopy square in Definition 14.3.1 induces the chain map
\(N_Q\) in (14.5).

#### Proof

Equation (14.4) squares to zero because \(F\) is a chain map. In the equality

\[
d_{\operatorname{Fib}(G)}N_Q
=
N_Qd_{\operatorname{Fib}(F)},
\]

the upper-left and lower-right blocks are the chain-map laws for \(R\) and
\(S\). The lower-left blocks are

\[
-GR+d_BQ
\quad\text{and}\quad
-Qd_C-SF.
\]

They are equal precisely by (14.2). The zero upper-right block is automatic.
Thus \(N_Q\) is a chain map. \(\square\)

### Boundary 14.4.2 — why the degree \(-1\) term matters

In the interval fixture, \(F=0\) and \(G=R=1\). The element \(c=1\) lies in
\(\ker F\), while \(Rc\notin\ker G\). As a degree-zero fiber cycle,

\[
(c,0)=(1,0),
\]

it maps to

\[
N_Q(1,0)=(1,-1),
\]

whose boundary in degree \(-1\) is zero. If the \(-Q\) coordinate is erased,
the image is not a cycle. The homotopy fiber repairs naturality without
pretending that the strict kernel survived.

### Theorem 14.4.3 — strict composition

For composable corrected squares,

\[
N_{Q_2}N_{Q_1}=N_{Q_{21}},
\qquad
Q_{21}=Q_2R_1+S_2Q_1.
\tag{14.8}
\]

#### Proof

The diagonal blocks compose as \(R_2R_1\) and \(S_2S_1\). The lower-left
block of the product is

\[
(-Q_2)R_1+S_2(-Q_1)
=
-(Q_2R_1+S_2Q_1).
\]

This is exactly the lower-left block of \(N_{Q_{21}}\). \(\square\)

### Theorem 14.4.4 — secondary fiber homotopy

If (14.7) holds, then

\[
N_{Q_{\rm direct}}-N_{Q_{\rm paste}}
=
dT_H+T_Hd,
\tag{14.9}
\]

where \(T_H\) has sole lower-left block \(H\).

#### Proof

The difference of the fiber maps has sole lower-left block

\[
-(Q_{\rm direct}-Q_{\rm paste})=-dH+Hd.
\]

Multiplying the signed fiber differentials against the lower-left block
\(H\) gives the same expression. \(\square\)

### Theorem 14.4.5 — coefficient interchange

Rectangular coefficient transport preserves Theorems 14.4.1, 14.4.3, and
14.4.4. Sequential maps \(u:\mathbb Z^k\to\mathbb Z^\ell\) and
\(v:\mathbb Z^\ell\to\mathbb Z^m\) use \(vu\).

#### Proof

Every identity is integral matrix addition and multiplication. Kronecker
extension is additive and satisfies

\[
(XY)\otimes(vu)
=
(X\otimes v)(Y\otimes u).
\]

Likewise,

\[
(dH-Hd)\otimes u
=
d(H\otimes u)-(H\otimes u)d.
\]

The block order in the fiber is retained explicitly; no permutation or
inverse of \(u\) is required. \(\square\)

### Lemma 14.4.6 — sparse restriction and gluing

For compatible finite typed supports, restriction commutes with coefficient
transport, and their union is unique. A conflicting coefficient on an
overlap is rejected.

#### Proof

Both restriction and coefficient transport act entry by entry on a typed
token. Literal agreement is preserved under tensoring. Union is forced at
each key. \(\square\)

### Scope 14.4.7

Theorems 14.4.1–14.4.5 are generic algebraic statements for bounded finite
free integral chains. Lemma 14.4.6 is a generic finite-support statement. It
does not prove that arbitrary semantic carriers satisfy closure or gluing.

## 5. First independent carrier: factor resolution

The Work-225 factor schema already had nonzero correction, but its two-degree
chain had no target for a nonzero degree-two \(H\). Work 233 did not declare
that failure permanent. It added one three-term contractible coherence
thickening per requested factor block—not per ambient block.

The result contains:

- the original graph correction;
- two child correction cells;
- their pasted correction;
- a separately chosen direct correction;
- a nonzero \(H\) comparing direct and pasted choices;
- closed support roles for graph \(Q\), child provenance, paste, and \(H\).

Four observations

\[
\{0,1\},\quad\{1,2\},\quad\{1\},\quad\{0,1,2\}
\]

inside \(10^{12}\) virtual blocks satisfy exact intersection and union laws.
The largest observation materializes only its requested ranks. The thickening
is a successful constructor, not a claim that factor coherence must have
that form.

Work 236 closes a formerly open proof boundary by supplying a factor-specific
ETP adapter. Under the COPY coefficient map

\[
j=\begin{bmatrix}1\\1\end{bmatrix},
\]

the factor correction and its proof cell transport on the diagonal. The
anti-diagonal covector \((1,-1)\) annihilates that image and exposes the
relative normal direction. Diagonal and anti-diagonal coordinates have
determinant \(-2\): the anti vector is twice a primitive quotient class, so
there is no swap-symmetric integral complement. This is coefficient-sensitive
structure, not an anomaly to erase.

## 6. Second independent carrier: EML and branch topology

The EML/branch carrier was constructed without importing the factor carrier.
Its local geometry is different:

- internal EML nodes are occurrence diamonds for
  \(E(x,y)=e^x-\operatorname{Log}y\);
- the chain data is lifted to a two-sheet permutation module;
- a deck step acts simultaneously on the compatible sheet data;
- logarithm inputs carry explicit nonzero-domain guards;
- degree-zero branch interfaces, degree-one route corrections, and a
  degree-two filler form a rank-skipped coherence sector.

It yields the same external \(Q\)/paste/\(H\)/fiber signature as the factor
carrier and the same four-observation meet/join law at \(N=10^{12}\). The
route by which it does so is genuinely different.

One-sided deck action leaves a nonzero correction residual. Simultaneous deck
transport works. The discriminant \(y=0\) remains excluded. The two branches
have distinct values and first derivatives. Thus the chain law transports
admitted branch data but does not manufacture a logarithm chart.

This gives EML a stronger role than universal syntax alone. EML supplies a
uniform microscopic operation; the branch carrier supplies domain and
monodromy; coherent fibered descent supplies comparison across refinements;
and typed extraction determines how much of that structure a realization
must retain.

## 7. Fold and HDAG: the fiber is the lost distinction

The 40-to-6 HDAG lineage fold has raw fiber homology of rank 34. Exactly 34
same-realization transition edges form a forest contraction of those classes,
giving a minimal integral resolution. This makes the earlier slogan precise:

\[
\boxed{
\text{the fold is the released DAG essence;
the fiber records what release forgot;
transitions resolve that fiber}.}
\tag{14.10}
\]

Pairwise histories without a joint history leave a rank-one \(H_1\) class.
A formal 2-cell can kill that class algebraically, but it does not create a
historical witness. In the full Čech panel, 334 edges have boundary rank 34,
leaving 300 cycles; 3118 triangles have rank 300 and kill those cycles, while
the truncated complex retains a large \(H_2\). These are exact distinctions
between relation, coherence, and semantic history.

This offers theorem transfer in both directions:

- the HDAG project gains a homotopy-fiber language for the information lost
  by a fold and an integral criterion for a transition resolution;
- the poly-complex project gains a real topological carrier where correction
  degrees mean transitions and histories rather than algebraic syntax.

## 8. Geometry of correction support

Work 237 equipped actual correction supports with unit edge lengths, column
angles, a Forman-style curvature proxy, degree span, and distortion.

Several signals are useful:

- factor \(Q\) has a star-like support;
- the EML correction can be a single edge;
- the COPY conormal support is a parallel rank-one \(K_{3,2}\)-type pattern;
- the branch support is a rank-two orthogonal matching;
- HDAG transitions separate same-fiber \(60^\circ\) contacts from cross-fiber
  \(90^\circ\) contacts and exhibit a nonuniform curvature census.

But factor and EML \(H\) supports can have identical active graphs while
carrying different shapes and meanings. Geometry is therefore a feature
layer after typing, not a replacement for typing. The promising next metric
direction is dynamic: measure how supports change under paste, restriction,
coefficient transport, and extraction, rather than trying to classify a
static semantic object by one graph.

## 9. Typed extraction and computational meaning

The Work-226 extraction query had no candidate carrying both corrected and
lazy indexed interfaces. Work 238 closes that exact gap.

For each of the factor and EML/branch families there are now three real
representations:

1. a direct lazy \(Q\) macro;
2. child corrections plus pasted \(Q\);
3. the full direct/pasted/\(H\)/provenance bundle.

Semantic family and required interfaces filter candidates before cost. A
compact-local illustrative cost chooses the direct macro, while a
reuse-diagnostic cost chooses the full bundle. A full-coherence query forces
the full candidate under either cost.

This realizes a concrete fragment of the proposed multiscale compiler:

\[
\text{semantic macrocell}
\rightleftarrows
\text{lazy coherent refinement}
\rightleftarrows
\text{target extraction}.
\tag{14.11}
\]

No ambient billion- or trillion-cell graph is constructed. The exact object
survives as a symbolic family; only requested blocks and proof interfaces are
materialized. The tested costs are policies, not benchmarked CPU/GPU claims.

## 10. What has unified

The formerly separate lineages now meet as follows.

| lineage | what it contributes | how it meets the spine | what remains independent |
|---|---|---|---|
| polynomial complex | local sum/product semantics, incidence, factor loci | factor fold and resolution carrier | polynomial evaluation and factor completeness |
| factorization | competing presentations and COPY diagonals | nonzero \(Q\), factor fiber, conormal coefficient transport | proof adapters and prime/factor semantics |
| ETP | typed rewrite and proof cells | \(Q\) as rewrite:2, \(H\) as rewrite:3 | declaration, trace, orientation, signature |
| EML | one uniform elementary-function primitive | occurrence-diamond carrier and lazy macro refinement | analytic domain and elementary-function semantics |
| branch topology | sheets, deck action, discriminant | coefficient local system and rank-skipped \(H\) | branch admission and continuation |
| fold/HDAG/Work2 | released DAG essence and transition histories | homotopy fiber and integral transition resolution | historical witness semantics |
| polyhedral indexing | virtual iteration families and closed halos | sparse restriction/gluing at \(N=10^{12}\) | general affine scheduling and arbitrary covers |
| support geometry | lengths, angles, curvature, distortion | post-type discriminator and extraction feature | a semantic metric theorem |
| compiler extraction | target-dependent representation choice | direct/pasted/full coherent candidates | measured hardware cost and approximate semantics |

The common object is not “a polynomial,” “an EML tree,” or “a DAG.” It is a
typed arranged computation together with the maps that forget, refine,
compare, and coherently compare its presentations.

## 11. Object-per-dimension gains real traction

The campaign does not prove that one mathematical object must live in each
geometric dimension. It does, however, reveal a stable degree pattern:

| degree/dimension role | recurrent object |
|---|---|
| 0 | states, values, occurrences, realization vertices |
| 1 | folds, dependencies, transitions, ordinary maps |
| 2 | correction \(Q\), rewrite witnesses, relations between routes |
| 3 | secondary \(H\), homotopies between corrections, proof/coherence fillers |
| higher | relations among fillers, cover coherence, transformation cubes |

The important advance is that this is no longer only analogy. The signs and
degree shifts in the homotopy fiber force the positions of \(Q\) and \(H\),
and both factor and EML/branch carriers realize them differently.

The safe formulation is therefore **object-per-coherence-degree**, with
geometric dimension as a candidate realization. Fixed dimension ontology
remains open because rank skips, contractible thickenings, and formal versus
semantic fillers all show that different carriers may realize the same
coherence duty with different cell geometry.

## 12. The global-theory consequence

The strongest consequence is a separation of responsibilities:

\[
\begin{array}{rcl}
\text{syntax/carrier} &:& \text{what local operations and interfaces exist},\\
\text{fold} &:& \text{what observable result or essence is released},\\
\text{resolution} &:& \text{which distinctions are retained},\\
\text{fiber} &:& \text{what the fold forgets},\\
Q &:& \text{how a presentation change fails to commute strictly},\\
H &:& \text{how choices of correction agree or obstruct},\\
\text{coefficient transport} &:& \text{how sheets, normals, and other modules change},\\
\text{sparse descent} &:& \text{what can stay virtual and glue locally},\\
\text{admission} &:& \text{what the data means in a chosen mathematical domain},\\
\text{extraction} &:& \text{which equivalent realization is useful for a target}.
\end{array}
\tag{14.12}
\]

This decomposition is rich enough to hold polynomial, factor, ETP, EML,
branch, HDAG, and compiler questions at once. It is also disciplined enough
to state exactly why they are not yet one category or one semantics.

In particular, the global theory is now plausibly about **coherent descent of
arranged computation through folds**, rather than about one privileged
arithmetic encoding. The polyhedral complex supplies geometry, the fold
supplies observable essence, and the correction tower supplies higher
comparison data.

## 13. Exact boundaries

The following statements remain refuted or unproved.

### Boundary 14.13.1 — literal kernel naturality

A non-strict homotopy square need not map \(\ker F\) to \(\ker G\). The fiber
comparison is the repair, not a proof of the failed statement.

### Boundary 14.13.2 — automatic secondary fillers

A closed difference of corrections can represent a nonzero Hom-complex
class. \(H\) must be supplied or constructed.

### Boundary 14.13.3 — generic semantic descent

Two carriers and four observations per carrier do not prove a sheaf or stack
theorem. A generic result needs an admitted support functor, closure axioms,
and a proof for arbitrary covers.

### Boundary 14.13.4 — semantic inference

Chain data does not infer logarithm domains, branch sheets, factor proofs,
ETP declarations, HDAG histories, metric meaning, or hardware cost.

### Boundary 14.13.5 — coefficient transport is not equivalence

The diagonal map \([1,1]^T\) and the zero map are legitimate coefficient
transports but are not invertible.

### Boundary 14.13.6 — metric classification

Isometric support graphs can have different shapes and semantics.

### Boundary 14.13.7 — formal filler versus witness

A proof 2-cell can kill homology without creating a historical or analytic
witness.

### Boundary 14.13.8 — frozen dimension ontology

Contractible thickening and rank skipping realize the same coherence duty in
different geometries. No unique cell dimension is forced globally.

## 14. Independent reconstruction

The Work-242 reviewer had no module-level dependency on Work 241 or any
campaign constructor. From fresh integral matrices it reconstructed:

- the degree \(-1\) homotopy fiber;
- the forced \(-Q\) sign and its two sign falsifiers;
- the repaired fiber cycle and failed literal-kernel image;
- strict pasted fiber composition;
- the lower-left \(H\) fiber homotopy;
- rectangular coefficient composition and coefficient/\(H\) interchange;
- unique sparse union, coefficient/restriction interchange, and conflict
  rejection.

All 23 independent checks passed. Only after sealing that record did the
review dynamically import Work 241. Eleven theorem and scope fields agreed
with zero failures.

The review identifier and digest are:

```text
Coh_poly/work242-clean-fibered-descent-review/v1
c5d201d057d5e89dfd904d1d815aa727cc285bb013644293cce190036fdd0a12
```

## 15. High-value frontier

The next wide frontier should not immediately add another capstone theorem.
It should seek a third, structurally different carrier and a genuinely higher
descent test.

### Probe A — intrinsic versus adjoined coherence

Construct a carrier in which nonzero \(H\) is intrinsic, rather than supplied
by contractible thickening or branch rank skip. Tensor contraction,
differential forms/Stokes, or a genuine ETP proof complex are candidates.
Compare which parts of \(H\) survive minimal resolution.

### Probe B — higher-cover coherence

Move from four binary observations to a finite triple-overlap or Čech nerve.
Test whether pairwise glued \(Q\) data has a nontrivial triple obstruction and
whether \(H\) is exactly its filler. Keep semantic admission separate.

### Probe C — dynamic geometry

Measure support geometry before and after paste, coefficient change,
restriction, Morse contraction, and extraction. Look for monotone or
subadditive quantities, and attack them with isometric/permuted controls.

### Probe D — EML/factor macro equivalence

Compile a small polynomial factor identity to guarded EML macrocomplexes and
compare it with the factor-resolution carrier through a declared semantic
adapter. Ask whether monodromy or conormal data survives the comparison.

### Probe E — HDAG theorem transfer

Apply the fiber-resolution criterion to one of the external HDAG fold
constructions. Conversely, interpret a poly-complex correction path as a
history complex and test which formal fillers correspond to actual joint
histories.

### Probe F — coefficient-sensitive regimes

Repeat the conormal and branch panels over \(\mathbb Z[1/2]\), finite fields,
and small chain coefficient complexes. Determine which parity obstructions
vanish and which new torsion appears.

### Probe G — symbolic scheduling

Add schedule decoration to a virtual indexed carrier and test one affine
interchange or tiling law together with algebraic \(Q/H\) transport. This is
the cheapest serious bridge to the proposed compiler geometry.

The governing rule remains:

> **Freeze evidence, not ontology.**

We now have a strong common operation. The next task is to discover which
higher structures it naturally generates, not to decree their final names in
advance.
