# Smooth weighted relation charts

Status: campaign charter.  Date: 2026-09-02.

> **Freeze evidence, not ontology.**

## 1. Purpose

Theory 51 supplies a finite geometric inside–outside chart for typed relations.
This campaign asks whether that chart admits useful **smooth families of
weights and realizations** while retaining a separate topological shadow for
coherence and homological search.

The proposed object has three layers:

\[
\boxed{
\text{discrete typed relation chart}
\quad+\quad
\text{smooth plots of realizations}
\quad+\quad
\text{topological/homological shadow}.}
\]

None of these layers is identified with another.  A typed adapter must state
what it transports and what residual it leaves.

## 2. Two external stimuli

### 2.1 Harmonic Catalan series

Adegoke, Frontczak, and Goy, *Harmonic Catalan Number Series via Half-Integer
Binomial Coefficients*, arXiv:2608.29354v1 (29 August 2026), develops exact
parameterized Catalan convolutions.  One central identity is

\[
 \sum_{k=0}^{n}\binom{2k+x}{k}C_{n-k}
 =\binom{2n+x+1}{n}.
\tag{SW.1}
\]

Differentiation in the complex parameter produces harmonic-number identities;
higher derivatives introduce higher harmonic or polygamma terms.  The paper
does not construct associahedra.  Here its role is an exact analytic fixture
for a weighted Catalan inside chart, not evidence about face incidence or
metric realization.

### 2.2 Diffeological/topological sheaves

Noda, *An adjunction of the categories of sheaves related to a topology and a
diffeology*, arXiv:2609.00770v1 (1 September 2026), starts from

\[
D:\mathsf{Diff}\rightleftarrows\mathsf{Top}:C,
\qquad D\dashv C,
\]

and constructs corresponding sheaf functors by explicit limit, colimit, and
sheafification operations, with unit/counit corrections.  The absence of a
naive natural functor between the two sites is a positive lesson for the typed
complex: comparison requires an adapter, not identification.

This campaign reconstructs only a finite generated-plot model and finite
sheaf descent tests.  It does not claim to reproduce the paper's general
topos-level theorem.

## 3. Weighted inside/outside object

For a boundary item `b`, let `Parse(b)` be its finite set of derivations and
let each local production carry a smooth weight.  Define

\[
 Z_b(\theta)=\sum_{\pi\in\operatorname{Parse}(b)}w_\theta(\pi).
\tag{SW.2}
\]

The inside recursion evaluates `Z`.  Its first and second jets obey the sum and
product rules.  Outside propagation evaluates sensitivity of a root value to
an internal item or production.  On a positive real domain,

\[
 \nabla\log Z=\mathbb E[\nabla\log w],
\qquad
 \nabla^2\log Z
 =\mathbb E[\nabla^2\log w]
  +\operatorname{Cov}(\nabla\log w).
\tag{SW.3}
\]

For signed or complex weights this is an algebraic logarithmic-derivative
identity, not a probability statement.

## 4. Finite generated diffeology

A plot is a typed map

\[
p:U\longrightarrow X,
\qquad U\subseteq\mathbb R^d\text{ open},
\]

from a declared Euclidean chart.  The generated plot family is closed under:

1. constant maps;
2. smooth reparameterization;
3. locality/gluing on the declared finite cover.

Products, sums, subspaces, and quotient folds are represented by finite plot
schemas.  A quotient plot must locally lift through the quotient map.  This is
a bounded executable model of the relevant axioms, not a decision procedure
for arbitrary smooth maps.

The `D`-shadow declares a subset open exactly when every admitted plot has open
preimage in its domain.  Finite samples certify only the generated model.

## 5. Plot sheaves and typed transport

A plot sheaf assigns local semantic data to each plot domain and supplies
restriction and compatible gluing.  Intended fibers include:

- exact values and relations;
- domains and branch sheets;
- first and second jets;
- metric, orientation, and volume data;
- proof certificates and residuals.

The finite adapters are

\[
\widetilde C:\text{topological local data}\to\text{plot local data},
\qquad
\widetilde D:\text{plot local data}\to\text{compatible shadow data}.
\tag{SW.4}
\]

Their comparison maps are recorded explicitly.  Neither is assumed to be an
equivalence.

## 6. Differential typing discipline

For a smooth semantic map `F`, the following are distinct objects:

| object | required structure |
|---|---|
| differential `dF` | smooth plots |
| derivative/Jacobian map `J_F` | tangent models or coordinates |
| gradient `grad_g F` | a nondegenerate metric `g` |
| second jet `j²F` | smooth plots and two-jet equivalence |
| Hessian `Hess_∇ F` | a connection `∇`, or a critical-point restriction |
| Jacobian determinant | matched finite dimension and volume/orientation |

For composites,

\[
J_{G\circ F}=J_GJ_F,
\tag{SW.5}
\]

\[
H_{G\circ F}[u,v]
=H_G[J_Fu,J_Fv]+J_GH_F[u,v].
\tag{SW.6}
\]

The second term in (SW.6) must not be discarded.  It is a candidate residual
for nonlinear folds.

## 7. Fold, metric, and ramification observers

For a fold `q:X→Y` and semantic map `F`, plotwise descent means that `F` is
constant on the kernel pair.  Infinitesimally this implies

\[
\ker J_q\subseteq\ker J_F,
\tag{SW.7}
\]

but the converse requires local/global hypotheses and is a frozen near-miss.

A metric turns `dF` into a gradient.  Under a non-isometric fold, gradient
transport carries the already established residual/Schur data; it is not raw
pushforward.  Rank drop of `J_q` defines a finite ramification candidate.  A
divisor claim additionally requires regularity, codimension one, and an
intrinsic determinant-line section.

## 8. Coherence, curvature, and the sieve

The associahedral square and pentagon are exact ambiguity links.  A smooth
connection on transported observer data may attach edge transports `T_e`.
For a closed link `γ`, define holonomy

\[
\operatorname{Hol}(\gamma)=\prod_{e\in\gamma}T_e.
\tag{SW.8}
\]

Identity holonomy is stronger than endpoint equality.  Nonidentity holonomy is
a residual, not automatically a failure of the underlying semantic equality.

The homological sieve may rank cycles using support, persistence, residual
energy, curvature, or Hessian coupling.  It may make candidates visible.  It
cannot certify or ingest a relation.

## 9. Falsifiable targets

| id | target | success witness | decisive near-miss |
|---|---|---|---|
| S1 | Catalan two-jet chart | exact (SW.1) and two derivatives on a bounded grid | values agree but a derivative fails |
| S2 | quotient plot descent | local lifts, kernel-pair descent, and compatible restrictions | tangent kernel condition without descent |
| S3 | smooth/topological sheaf adapter | finite unit/counit triangles and gluing | same underlying set advertised as same sheaf |
| S4 | metric-gradient transport | exact covector law plus metric residual | raw gradient pushforward under a non-isometry |
| S5 | intrinsic ramification | chart-independent rank-drop witness with determinant-line typing | coordinate determinant used across unequal ranks |
| S6 | coherence holonomy | square/pentagon transport with gauge-conjugate holonomy | endpoint equality advertised as flatness |
| S7 | reflective sieve | blinded enrichment over topology-only ranking | known labels leak into ranking |

## 10. Strong controls

The campaign must detect at least these failures:

1. replace Catalan convolution by pointwise multiplication;
2. omit the product-rule cross term from a second jet;
3. use signed weights as probabilities;
4. accept a quotient plot without a local lift;
5. infer global descent only from a Jacobian kernel;
6. call a differential a gradient without a metric;
7. treat a raw coordinate Hessian as natural;
8. drop the nonlinear Hessian correction in (SW.6);
9. call every rank drop a divisor;
10. infer flat connection from equal endpoints;
11. let corpus labels enter the sieve features;
12. promote a high-scoring cycle without independent reconstruction.

## 11. Work map

| Work | scope |
|---:|---|
| 758 | charter and falsifiers |
| 759 | exact harmonic-Catalan parameter adapter |
| 760 | weighted inside/outside two-jet algebra |
| 761 | harmonic-Catalan chart benchmark |
| 762 | finite generated diffeology and quotient plots |
| 763 | plot sheaves and descent |
| 764 | D-topological shadow and homological comparison |
| 765 | smooth fold and Jacobian-kernel laws |
| 766 | metric gradient and adjoint residual |
| 767 | second jets, Hessians, and connection correction |
| 768 | ramification and discriminant probes |
| 769 | associahedral transport and holonomy |
| 770 | integrated smooth weighted chart |
| 771 | candidate-blind homological sieve |
| 772 | cross-lineage discovery panel |
| 773 | independent reconstruction and adversarial gate |
| 774 | Lean formal spine |
| 775 | Theory 52, ledger, and observer atlas |
| 776 | read-only campaign seal |

## 12. Nonclaims

The campaign does not assume that the global relation complex is a manifold,
that one finite generated diffeology is canonical, that the sheaf adjunction is
an equivalence, that every combinatorial weight has a probability
interpretation, that Hessian magnitude proves mathematical importance, that
the homological sieve is complete, or that a reflective candidate is true.

## 13. Theory 52 closure

Works 758–774 executed this charter. All seven falsifiable targets survived in
their declared bounded scopes, and all twelve required controls were detected
(the clean room added a thirteenth sheaf mismatch). The campaign produced:

- exact harmonic-Catalan weighted jets and an invertible finite-truncation
  parameter-shift connection;
- finite generated plots, plot sheaves, D-topological shadows, and homology;
- kernel-pair versus tangent descent, induced metric gradients, full second
  chains, and connection-corrected Hessians;
- determinant-line and maximal-minor ramification gates;
- gauge-covariant associahedral holonomy with metric residuals;
- a 25-node, 25-adapter residual observer lattice;
- candidate-blind visibility followed by independent reconstruction; and
- a 23-theorem Lean spine.

The decisive synthesis is the typed path-groupoid representation. It unifies
transport syntax while preserving rational-linear, metric, permutation, and
additive coefficient objects. The charter is executed, not frozen as a final
ontology. Publication and operational routing live in
[theory-52.md](theory-52.md) and
[smooth-weighted-chart-observer-atlas.md](smooth-weighted-chart-observer-atlas.md).

## 14. Theory 53 generative continuation

The smooth weighted observer lattice now participates in a reflective
meta-grammar. Inside/outside first and second derivatives provide route
attribution, but candidate comparison remains Pareto-valued and typed. A
positive log-weight chart admits covariance language; a signed chart retains
only its algebraic derivative identity.

The homological sieve has been sharpened by path-groupoid escalation. Cycle
rank chooses probes, while linear, permutation, additive, or metric transport
decides whether a particular attaching word fills. In particular, an
abelianly trivial commutator can carry nontrivial holonomy.

The transfer probe adds an exact weighted fold law. Strong lumpability
preserves the full path polynomial and every formal action jet. Its failure is
the local operator residual `TQ-QB`, whose effects telescope through all
iterates. The new atlas and scoped synthesis are
[reflective-meta-grammar-observer-atlas.md](reflective-meta-grammar-observer-atlas.md)
and [theory-53.md](theory-53.md).
