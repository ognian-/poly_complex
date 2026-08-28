# Arithmetic Polyhedral Complexes — Coherent Decorated Base Change

## Post–Work-229 successor theory

## Abstract

Theory 12 established strict and deformation-retract base change for typed
fold resolutions. Its main open boundary was a square that does not commute
strictly but whose failure is coherently controlled. Works 217–229 solve the
first exact form of that problem.

Given chain folds (F:C\to A) and (G:D\to B), vertical chain maps (R,S),
and a supplied degree-one correction

\[
GR-SF=dQ+Qd,
\]

the mapping-cone convention

\[
\operatorname{Cone}(F)_n=A_n\oplus C_{n-1}
\]

forces a corrected comparison

\[
M_Q=\begin{bmatrix}S&-Q\\0&R\end{bmatrix}.
\]

The sign is load-bearing. The comparison exists without being an
equivalence; degreewise integral vertical isomorphisms give an explicit
triangular inverse. Corrected squares compose by

\[
Q_{21}=Q_2R_1+S_2Q_1,
\]

and their cone maps compose strictly. A direct correction differs from the
pasted one coherently only when a supplied degree-two map (H) satisfies

\[
Q_{\rm direct}-Q_{\rm paste}=dH-Hd.
\]

The corresponding cone homotopy has sole nonzero block (-H). A nonzero
Hom-complex class shows that such a filler need not exist.

The campaign's strongest new synthesis is a rectangular coefficient-change
theorem. Any integral matrix (u:\mathbb Z^k\to\mathbb Z^\ell) transports a
corrected square by tensoring upper chains with (\mathbb Z^k), lower chains
with (\mathbb Z^\ell), and (R,S,Q) with (u). No invertibility is required,
and coefficient change commutes with correction pasting. The two-sheet EML
branch lift and the rank-one-to-rank-two COPY conormal refinement are exact
instances of this single law.

Actual factor and guarded-EML defects independently admit unique integral
corrections. Branch local systems, COPY conormals, ETP proof cells, HDAG/Work2
transition resolutions, trillion-scale indexed overlaps, and extraction
interfaces all sit over the common spine, but their meanings remain
separately admitted. The global principle is therefore

\[
\boxed{
\text{arranged computation}
=\text{typed fold}
+\text{resolution}
+\text{correction tower}
+\text{coefficient change}
+\text{admitted semantics}.}
\tag{13.1}
\]

This is a coherent substrate for a global theory, not yet a frozen
bicategory, sheaf, compiler IR, or operation-per-dimension ontology.

## 1. Immutable predecessor boundary

Theory 12 and Theorem Ledger 12 are immutable evidence:

```text
9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92  theory-12.md
ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a  theorem-ledger-12.json
```

Theory 13 is additive. It does not revise the status of earlier records. The
campaign is the linear commit series `Work 217` through `Work 229`, rooted at
the Work-216 synthesis.

Works 218–226 constructed nine orthogonal evidence lanes. Work 227 applied
the preregistered 30-point rubric before selecting a theorem. Work 228 proved
the selected intersection. Work 229 reconstructed its signs and formulas
without importing Work 228 until the independent record was sealed.

The capstone freezes hashes and report identifiers. It does not rebuild old
reports as a condition of publication.

## 2. Discovery question and evidence tournament

Theory 12 distinguished same value, semantic square, chain square, and
relative equivalence. Theory 13 inserts a new level:

\[
\text{strict chain square}
\subset
\text{homotopy chain square}
\subset
\text{parallel endpoints with no supplied coherence}.
\tag{13.2}
\]

Only the middle level supplies (Q). Parallel endpoints do not.

The frozen tournament gave a five-way score-23 tie among the factor–EML,
branch, conormal, ETP, and extraction lanes; indexed descent scored 22;
composition and HDAG/Work2 scored 19; and the generic cone lane scored 15.
The low generic score reflects the cross-line rubric rather than weakness of
the formula. Every decorated lane depends on that formula, while no one
decorated lane subsumes the others.

The theorem was selected as the intersection of:

- exact correction in all nine lanes;
- independent recurrence in factor and EML;
- composition/coherence in five lanes;
- non-chain decoration content in seven lanes;
- one exact interacting indexed schema;
- exact, reopenable controls throughout.

The tournament did not select an ontology or a canonical representation.

## 3. Definitions

### Definition 13.3.1 — typed homotopy square

A typed homotopy square consists of bounded finite free integral chain
complexes (C,A,D,B), chain maps

\[
F:C\to A,
\qquad
G:D\to B,
\qquad
R:C\to D,
\qquad
S:A\to B,
\]

and a supplied degree-(+1) map

\[
Q_n:C_n\to B_{n+1}
\]

satisfying

\[
GR-SF=d_BQ+Qd_C.
\tag{13.3}
\]

The source, target, degree, basis interfaces, and meaning of (Q) are part of
the type. Equation (13.3) is checked; it does not solve for or infer (Q).

### Definition 13.3.2 — corrected mapping-cone comparison

Use

\[
\operatorname{Cone}(F)_n=A_n\oplus C_{n-1},
\qquad
d_F=\begin{bmatrix}d_A&F\\0&-d_C\end{bmatrix}.
\tag{13.4}
\]

The corrected comparison associated to (Q) is

\[
M_Q=\begin{bmatrix}S&-Q\\0&R\end{bmatrix}.
\tag{13.5}
\]

It is called a comparison unless a separately named isomorphism, retract, or
quasi-isomorphism witness is supplied.

### Definition 13.3.3 — pasted correction

For composable homotopy squares (\alpha=(R_1,S_1,Q_1)) and
(\beta=(R_2,S_2,Q_2)), their pasted correction is

\[
Q_{\beta\alpha}=Q_2R_1+S_2Q_1.
\tag{13.6}
\]

The order follows the typed sources and targets and cannot be reversed by
commutative notation.

### Definition 13.3.4 — secondary comparison

For two corrections with the same boundary square, their difference is a
degree-one cycle in the Hom complex. A secondary comparison is a supplied
degree-two map

\[
H_n:C_n\to B_{n+2}
\]

such that

\[
Q'-Q=dH-Hd.
\tag{13.7}
\]

When no such (H) exists, the Hom-complex cohomology class is retained as an
obstruction.

### Definition 13.3.5 — rectangular coefficient change

Let (u:\mathbb Z^k\to\mathbb Z^\ell) be an integral matrix. The coefficient
change of a homotopy square tensors:

\[
(C,A,F)\quad\text{with }\mathbb Z^k,
\]

\[
(D,B,G)\quad\text{with }\mathbb Z^\ell,
\]

and

\[
(R,S,Q)\quad\text{with }u.
\tag{13.8}
\]

The map (u) is admitted data and need not be square or invertible.

### Definition 13.3.6 — compatible sparse restriction

Two finite restrictions are compatible when their chain bases, incidences,
and every typed map coefficient—including (Q)—agree literally on the common
interface. They are closed when the support of every differential and map
column stays in the declared observation/halo.

Compatible sparse maps have a unique union entry by entry. This definition
does not assert that arbitrary local semantic formulas are compatible.

### Definition 13.3.7 — decorated admission

A decoration is admitted over the chain spine by an explicit structure map
or constructor. Examples include a local-system coefficient action, a
conormal module map, an ETP boundary adapter, a history-transition basis, an
observation closure rule, or an extraction interface.

Decorated admission transports supplied meaning. It does not infer one
semantic layer from another.

## 4. The corrected-cone theorem

### Theorem 13.4.1 — homotopy-square cone comparison

Every typed homotopy square in Definition 13.3.1 induces the chain map
(13.5).

#### Proof

Write the unknown cone comparison as

\[
M=\begin{bmatrix}S&X\\0&R\end{bmatrix}.
\]

The upper-right block of (d_GM) is

\[
d_BX+GR,
\]

while that of (Md_F) is

\[
SF-Xd_C.
\]

Equality is equivalent to

\[
GR-SF=-d_BX-Xd_C.
\]

Comparing with (13.3) forces (X=-Q). The remaining blocks are exactly the
chain-map laws for (R) and (S). (\square)

### Corollary 13.4.2 — strict specialization

When (Q=0), Theorem 13.4.1 recovers the block-diagonal strict cone map of
Theory 12.

### Corollary 13.4.3 — degreewise integral inverse

If (R) and (S) are degreewise unimodular, then (M_Q) is a degreewise
integral chain isomorphism with

\[
M_Q^{-1}=
\begin{bmatrix}
S^{-1}&S^{-1}QR^{-1}\\
0&R^{-1}
\end{bmatrix}.
\tag{13.9}
\]

#### Proof

Both products with (M_Q) are block identity matrices. Because (M_Q) is a
chain map, its two-sided degreewise inverse is a chain map. (\square)

### Boundary 13.4.4 — comparison is not equivalence

A strict square with vertical multiplication by two gives a valid cone chain
map but no integral degreewise inverse. Equation (13.3) does not imply cone
equivalence.

### Boundary 13.4.5 — cone repair is not kernel repair

On the non-strict interval fixture, (F=0) and (G=R=1). A nonzero element lies
in (\ker F) but its (R)-image does not lie in (\ker G). The map (Q) makes the
failure a cone boundary; it does not create a literal kernel map.

Thus strict kernel transport from Theory 12 does not extend verbatim to
homotopy squares. A homotopy-fiber replacement is an open direction.

## 5. Composition and secondary coherence

### Theorem 13.5.1 — strict composition of corrected cones

For composable typed homotopy squares,

\[
Q_{21}=Q_2R_1+S_2Q_1
\]

satisfies the composite homotopy-square equation, and

\[
M(Q_2)M(Q_1)=M(Q_{21}).
\tag{13.10}
\]

Pasting is associative whenever the chain interfaces are literally
composable.

#### Proof

Insert and subtract (S_2G_1R_1):

\[
G_2R_2R_1-S_2S_1F_1
=(G_2R_2-S_2G_1)R_1+S_2(G_1R_1-S_1F_1).
\]

Substituting the two homotopy equations and using that (R_1,S_2) are chain
maps yields

\[
d(Q_2R_1+S_2Q_1)+(Q_2R_1+S_2Q_1)d.
\]

Block multiplication of (13.5) gives (13.10). Associativity follows from
associativity of typed matrix composition and addition. (\square)

### Theorem 13.5.2 — secondary cone homotopy

If (Q'-Q=dH-Hd), then the two corrected cone maps differ by the chain
homotopy

\[
L_H=\begin{bmatrix}0&-H\\0&0\end{bmatrix}.
\tag{13.11}
\]

#### Proof

Only the upper-right block can be nonzero. Expanding (dL_H+L_Hd) with the
shifted negative differential produces (-(dH-Hd)), exactly the difference
between the (-Q') and (-Q) cone blocks. (\square)

### Boundary 13.5.3 — a correction cycle need not be fillable

For (\mathbb Z[0]\oplus\mathbb Z[1]) with zero differential, a nonzero
degree-one map is closed. With no degree-two target, every boundary of the
form (dH-Hd) is zero. The resulting Hom-complex class is an exact obstruction
to secondary coherence.

## 6. Coefficient base change

### Theorem 13.6.1 — rectangular coefficient transport

Let (u:\mathbb Z^k\to\mathbb Z^\ell) be any integral matrix. Applying
Definition 13.3.5 to a typed homotopy square preserves:

1. the four chain-map laws;
2. the homotopy-square equation;
3. the corrected cone comparison;
4. correction composition;
5. secondary comparison after tensoring (H) compatibly.

No injectivity, surjectivity, or invertibility of (u) is required.

#### Proof

Kronecker products preserve addition and multiplication:

\[
(XY)\otimes(vu)=(X\otimes v)(Y\otimes u).
\tag{13.12}
\]

Therefore

\[
\begin{aligned}
&(G\otimes I_\ell)(R\otimes u)
-(S\otimes u)(F\otimes I_k)\\
&=(GR-SF)\otimes u\\
&=(dQ+Qd)\otimes u\\
&=(d\otimes I_\ell)(Q\otimes u)
+(Q\otimes u)(d\otimes I_k).
\end{aligned}
\]

The same identity applied to (Q_2R_1+S_2Q_1) proves compatibility with
pasting. The cone and secondary formulas follow blockwise. (\square)

### Corollary 13.6.2 — two-sheet EML branch lift

Taking (u=I_2) recovers the actual two-sheet lift of the Work-219 EML
correction. A strict deck square composes with it literally. Simultaneous
deck action is essential; holding the target action fixed leaves residual
rank profile `(1,0,0)`.

The coefficient theorem transports the chain square. The affine EML value
correction

\[
e^{-y}-e^y-(1-2s)\pi i
\]

and its value/jet/constant decomposition remain separately analytic data.

### Corollary 13.6.3 — COPY conormal refinement

For

\[
\delta_1=m-x_L,
\qquad
\delta_2=x_R-m,
\qquad
\delta=\delta_1+\delta_2,
\]

the conormal coefficient map is

\[
u=\begin{bmatrix}1\\1\end{bmatrix}:
I/I^2\longrightarrow J/J^2.
\tag{13.13}
\]

The actual factor correction transported by (13.13) is exactly the generic
coefficient change of Theorem 13.6.1. It occupies the diagonal normal line;
the anti-diagonal internal normal remains unresolved.

The two integral retractions `[1 0]` and `[0 1]` recover the coarse factor
correction. No swap-invariant integral retraction exists because it would
require (2a=1).

### Significance 13.6.4

Branch and conormal data were previously adjacent but separate. They are now
two semantic interpretations of one exact chain transport law. This is the
first campaign theorem to unify EML/branch and factor/COPY without identifying
their carriers.

## 7. Independent factor and EML sectors

### Corollary 13.7.1 — actual factor correction

The old factor subdivision control has a unique integral correction

\[
Q_0=
\begin{bmatrix}
-1&-1&-1&0\\
0&0&0&0
\end{bmatrix}.
\]

The corrected cone map is a quasi-isomorphism between acyclic cones but not a
degreewise isomorphism. Missing or wrong-sign (Q) leaves defect ranks
`(1,1)`.

### Corollary 13.7.2 — actual guarded-EML correction

The EML triangular split has the unique integral correction

\[
Q_0=
\begin{bmatrix}
0&0&-1&0&0\\
0&0&0&0&0
\end{bmatrix}.
\]

Its corrected cone map is a degreewise integral isomorphism. The positivity
guard and occurrence interfaces remain independent hypotheses.

### Consequence 13.7.3

The recurrence across geometric factor subdivision and analytic EML
occurrence splitting promotes the corrected-cone law beyond a synthetic
matrix identity. The distinct equivalence strengths prevent carrier
identification.

## 8. HDAG/Work2 transition resolution

The bounded lineage carrier has 40 words and six semantic realizations. The
raw discrete fold cone carries free profile `(0,34,0)`. Adding 34
same-realization transition edges makes those loss classes boundaries and
gives an acyclic transition cone.

### Proposition 13.8.1 — transition resolution of fold fibers

Same-realization transition trees resolve the raw kernel of the 40-to-6 fold.
The inclusion is a strict (Q=0) corrected square, but the induced cone map is
not a quasi-isomorphism because the target presentation contains the missing
boundaries.

### Proposition 13.8.2 — formal relation versus semantic witness

An unfilled triangle of three pair histories has one free degree-two cone
class. Adding a formal comparison 2-cell kills it. This does not create a
source history witnessing all three elements jointly.

These results give object-per-dimension a precise role: degree zero stores
states, degree one witnessed changes, and degree two relations among changes.
The duties are carrier-relative, not universal meanings of dimension.

## 9. ETP proof realization

The actual EML correction is admitted by a declared dg-chain-homotopy
boundary adapter as a `rewrite:2` cell. It stores literal routes, endpoint and
matrix digests, address traces, orientation, (Q), and the corrected cone law.

Two such cells paste by (13.6) while retaining child digests. A supplied
(H) is admitted as a `rewrite:3` cell and verifies (13.11).

### Boundary 13.9.1

The actual factor (Q) and a native non-Boolean triangle have parallel
boundaries but no appropriate adapter/declaration. They remain unfilled. An
integral correction matrix is not itself proof syntax.

The relative proof cokernel for four named boundaries and two fillers is
(\mathbb Z^2). The new secondary cell kills only its declared boundary.

## 10. Indexed corrected descent

On the cyclic interacting schema at (N=10^{12}), use

\[
s_i\mapsto m_i,
\qquad
t_i\mapsto t_{1,i}+t_{0,i+1},
\qquad
Q(p_{i,a})=-t_{0,i}.
\tag{13.14}
\]

The edge formula requires a one-block target halo.

### Proposition 13.10.1 — bounded exact overlap

For

\[
U=\{0,1\},
\qquad
V=\{1,2\},
\]

the closed intersection and union are represented exactly. Eight basis roles
and nine map roles, including (Q), satisfy literal intersection and union.
The union is the unique sparse gluing, four restricted squares satisfy the
corrected cone law, no ambient index is enumerated, and the largest
observation materializes 80 basis cells.

Changing one common coefficient is rejected. Omitting the halo makes the map
undefined. Replacing literal shared incidence with disjoint copies does not
model the same descent problem.

### Boundary 13.10.2

This is one cyclic schema plus a generic finite-support gluing lemma. A second
interacting schema and a general closure argument are still required for a
generic descent theorem.

## 11. Coherence-aware extraction

Four realizations share the guarded scalar function

\[
E(e^x,e^x)=e^{e^x}-x
\]

and its first tangent:

1. a direct corrected macro;
2. child correction cells plus their paste;
3. the paste and direct route with secondary (H);
4. a seven-node scalar term/e-graph baseline.

Typing precedes costing. A scalar query admits all four. Corrected branch
transport rejects the scalar term. Child provenance rejects the direct macro.
Secondary coherence admits only the full bundle.

Two declared costs select opposite valid corrected-map realizations. The
scalar query selects the term baseline under both. No cost is canonical.

### Boundary 13.11.1 — first failed universal extension

No candidate simultaneously carries the lazy indexed interface and the
correction/coherence bundle. This is the first failed datum for the larger
universal-decoration theorem:

```text
the lazy-indexed-correction extraction query has no admissible candidate
```

The correct response is to retain the gap, not weaken the query.

## 12. Independent reconstruction and promotion

Work 229 first rebuilt, using an independent matrix implementation:

- the cone differential and forced (-Q) sign;
- missing and wrong-sign residuals `(1,1)`;
- the explicit cone inverse;
- failure of literal kernel transport;
- correction composition and strict cone composition;
- the (-H) secondary sign;
- rectangular coefficient transport and its composition;
- unique sparse union and a conflicting-overlap rejection.

Seventeen reconstruction checks passed. Only after sealing that record did
the reviewer dynamically import Work 228. Eight public formula/scope fields
agreed with zero failures. The immutable Theory/Ledger 12 hashes remained
unchanged.

The review promotes Theorems 13.4.1, 13.5.1, 13.5.2, and 13.6.1 at their
stated scopes, together with the explicitly bounded sector corollaries.

## 13. Relation among the unified lines

### 13.1 Poly complex and fold

The poly complex arranges occurrences, products, sums, boundaries, and
geometric incidence. The fold retains the released arithmetic meaning. The
cone records what a chosen arrangement retains relative to that fold.

### 13.2 Factorization

Factorization contributes occurrence multiplicity, the COPY diagonal, its
conormal module, and observers. Correction transport sees the total diagonal
normal while preserving an unresolved internal anti-diagonal direction.

### 13.3 EML

EML provides a uniform analytic operation and occurrence geometry. Its
non-strict split uses the same (Q)-law as factor subdivision. Its branch lift
becomes a coefficient instance, while its analytic guard and monodromy remain
additional.

### 13.4 ETP

ETP upgrades a matrix correction to proof relevance only when routes,
orientation, signature, and declaration are supplied. It is the syntax/proof
layer over the chain spine, not a consequence of chain equality.

### 13.5 HDAG/Work2

The HDAG fold identifies semantic realization; transition and history cells
resolve fibers and relations above it. This supplies the clearest model of
the fold as bare essence plus chosen higher structure.

### 13.6 Indexed virtual computation

Indexed schemas show that the spine can remain symbolic and local at enormous
ambient scale. Halos and shared incidence are semantic interface data, not
mere scheduling annotations.

### 13.7 Extraction

Extraction chooses which coherent structure a target needs to retain. Scalar
normal form, corrected map, proof provenance, and secondary coherence are
different typed outputs, not progressively more expensive versions of one
untyped expression.

## 14. Consequences toward a global theory

The campaign significantly narrows the global-theory question.

What is now common is not one operation or one carrier. It is a pattern:

\[
\text{presentation}
\xrightarrow{\text{fold}}
\text{released meaning},
\]

\[
\text{comparison of presentations}
\xRightarrow{Q}
\text{comparison compatible with the fold},
\]

\[
\text{comparison of comparison choices}
\xRightarrow{H}
\text{coherence or obstruction},
\]

with coefficient and semantic fields transported only by declared maps.

This suggests, but does not yet define, a global object whose local data
resembles a filtered or enriched family of fold resolutions. The current
evidence supports the following design constraints:

1. folds and resolutions are separate;
2. transformations may commute only up to supplied correction;
3. higher relations may be obstructed;
4. coefficient change may be rectangular and noninvertible;
5. semantic layers require admission;
6. indexed observation requires closure and literal overlap;
7. extraction requests determine which coherence must survive;
8. dimension records duty and depth, not operation ontology.

## 15. Frozen failures and reopening data

The following are refuted at their stated scopes:

- every square defect is nullhomotopic;
- a corrected cone comparison is automatically an equivalence;
- homotopy commutation gives a literal kernel map;
- every closed correction discrepancy has a secondary filler;
- equal HDAG fold endpoints identify resolutions;
- a formal history filler certifies joint history;
- first jets determine branch constants;
- branch transport extends through the discriminant;
- COPY conormal collapse is canonically symmetric over (\mathbb Z);
- finite modular observers determine factorization;
- a (Q)-matrix automatically supplies an ETP cell;
- equal local formulas determine shared incidence or descent;
- coherence determines a canonical extraction winner;
- one chain theorem infers every decoration.

Each failure has a local reopening datum in the coherent base-change atlas.
None is frozen permanently as ontology.

## 16. Next frontier

The nearest theorem-strength continuation is the missing interaction among
coefficient change, indexed gluing, and coherence-aware extraction:

\[
\boxed{
\text{Does rectangular coefficient transport commute with lazy overlap
descent while preserving selected }Q/H\text{ provenance?}}
\]

A high-value discovery campaign should pair that spine with orthogonal cheap
probes:

- a factor ETP adapter and its relation to the anti-diagonal conormal class;
- a homotopy-fiber replacement for the failed literal kernel map;
- metrics on correction support and transition geometry;
- a second interacting indexed carrier, preferably HDAG or EML rather than
  another cyclic factor family;
- target extraction among scalar, corrected, proof-relevant, and fully
  coherent indexed representations.

The purpose is not to confirm a predetermined category. It is to discover
whether one emerges from repeated exact transport laws and independently
recurring obstructions.
