# Theory 51 — Geometric inside–outside charts for the global relation complex

Status: promoted with explicit bounded and open clauses.

Date: 2026-09-02.

> **Freeze evidence, not ontology.**

## 1. Executive statement

The project's lineages admit a common compositional carrier without being
collapsed to one kind of mathematical object. A geometric relation chart is a
boundary-indexed collection of typed local relations. It composes them by
natural join, closes internal interfaces by existential projection, retains
all exact derivations with the same semantic key, and lets typed outside
contexts act on the result:

\[
\boxed{\text{incidence hypergraph}
\xrightarrow{\text{inside chart}}\text{typed boundary relations}
\xrightarrow{\text{outside action}}\text{observations}.}
\tag{51.1}
\]

This is CYK-like only in its dynamic-programming role. Intervals are replaced
by arbitrary separators, grammar nonterminals by typed semantic objects, and
parse ambiguity by higher-dimensional relation fibers.

Three independently reconstructed laws organize the framework:

\[
\boxed{h\text{ descends through }q
\iff h\text{ is constant on }X\times_YX,}
\tag{51.2}
\]

\[
\boxed{\text{regular ambiguity 2-cell}
\Longleftarrow\text{connected 2-regular oriented semantic link},}
\tag{51.3}
\]

and

\[
\boxed{\text{multivalued transport}
=\text{total semantics-commuting span}.}
\tag{51.4}
\]

Spans compose by join and projection. Equations (51.2)--(51.4), rather than a
shared noun, are the mature content of the unification.

## 2. Chart objects

An item with exposed boundary `B` has the typed packet

\[
\mathcal C_B=(B,\tau,\Gamma,Z,\mathcal R,
\operatorname{Res},M,\operatorname{Der},\operatorname{Cost}).
\tag{51.5}
\]

Here `tau` is the interface type, `Gamma` contains domain, branch, orientation,
positivity, and coefficient guards, `Z` is a relation or other typed
denotation, `R` is realization evidence, `Res` records lost directions, `M`
is optional metric data, `Der` is the packed derivation fiber, and `Cost` is
observer-dependent extraction data.

For finite relations `R(A,B)` and `S(B,C)`, gluing and closing are

\[
(S\circ R)(a,c)\iff\exists b\,[R(a,b)\wedge S(b,c)].
\tag{51.6}
\]

Natural join is associative and commutative up to canonical port order;
projection removes only declared internal ports. Hence elimination order does
not change the denotation, although it changes maximum exposed frontier. The
four-factor cyclic control has the same two-row boundary relation under three
orders, while frontier widths differ between three and four:

\[
\boxed{\text{meaning is order independent; cost is separator dependent}.}
\tag{51.7}
\]

No global treewidth or tractability theorem is claimed.

## 3. Rank-skip exactification

A missing incidence path can be replaced by a private two-term contractible
helper at every skipped level. There are explicit inclusion and collapse maps
`i,q` and a homotopy `H` satisfying

\[
qi=1,\qquad iq-1=dH+Hd.
\tag{51.8}
\]

The helper quotient is acyclic, so normalization does not change the chain
homotopy type. The original semantic edge remains a distinguished readout;
exactification changes resolution, not meaning. Both endpoint and intermediate
targets are checked through skip depth seven.

Private helpers may not be shared automatically. If

\[
D=d+\sum_i\delta_i,
\]

then the mixed obstruction is

\[
\Omega_{ij}=\delta_i\delta_j+\delta_j\delta_i.
\tag{51.9}
\]

Sharing requires every relevant `Omega_ij` to vanish and the relative shared
attachment to remain acyclic. In the 28-pair atlas, 20 pairs are square-zero,
but only eight are also acyclic; twelve compatible pairs create homology.
Orientation enables eight nontrivial cross cancellations. A rank-`r` curvature
defect needs at least `r` linear helper channels.

These are algebraic normalization theorems. They do not manufacture a
geometric cell.

## 4. Realization is a ladder

The chart records the strongest separately established level:

\[
\begin{aligned}
&\text{formal incidence}\to\text{signed chain}
\to\text{homology-neutral}\to\text{polygraph}\\
&\to\text{cellular boundary}\to\text{regular CW cell}
\to\text{convex polyhedral cell}\to\text{metric realization}.
\end{aligned}
\tag{51.10}
\]

An oriented bigon is a regular CW disk but not a convex 2-polytope. A
coefficient-two boundary is square-zero and rationally contractible but not a
unit-incidence regular cell. Two disjoint cycles do not form the boundary of
one 2-cell. The arrows are proof obligations, not automatic coercions.

## 5. Inside/outside is a category action

An outside context attaches to an exposed boundary. In every typed
representation it obeys identity, composition, and congruence. The concrete
actions remain different:

\[
\begin{array}{c|c}
\text{observer}&\text{context action}\\ \hline
\text{polynomial}&\text{spectator multiplication}\\
\text{proof path}&\text{two-sided whiskering}\\
\text{analytic jet}&\text{chain-rule substitution}\\
\text{fold}&\text{outer-map composition}\\
\text{metric}&\text{contravariant Gram pullback}.
\end{array}
\tag{51.11}
\]

The lineages are representations of a context category, not instances of one
literal operation. Equal inside denotations remain equal under every
well-typed outside join; unequal inside relations remain distinguishable.

## 6. Grammar and recognition

The seed grammar has 21 types and 30 productions across the poly, ETP, EML,
fold, factorization, object-per-dimension, Work2 topology, metric, positive
geometry, virtual-index, path-integral, and dynamics lineages. Nine productions
carry nontrivial guards. Positive residue and stable-dynamics folds remain
explicitly provisional.

A bounded candidate-blind matcher recovers a signed diamond, context square,
fold fiber, and Koszul filler from opaque names amid near-miss decoys. It uses
typed incidence first and semantic certification second. This is recognition,
not grammar completeness.

## 7. Packed ambiguity and associahedral proof geometry

For a rooted convex `n`-gon, interval items satisfy

\[
I(i,j)=\sum_{i<k<j}I(i,k)I(k,j).
\tag{51.12}
\]

The root has `C_(n-2)` derivations. At `n=14`, 208,012 triangulations are
represented by 91 items and 364 split alternatives, and any representative can
be unranked exactly. For a diagonal of gap `g`,

\[
\operatorname{Inside}=C_{g-1},\qquad
\operatorname{Outside}=C_{n-g-1};
\tag{51.13}
\]

their product counts global uses of that inside object.

Removing two diagonals and grouping triangulations by common partial core
derives the associahedral 2-faces. Independent flips give square fibers;
interacting flips give pentagon fibers. Through the decagon all induced links
are the expected closed cycles. At `n=10` the chart derives 5,005 squares and
2,002 pentagons.

A higher cell is therefore a regular ambiguity link over a common core, not
merely an equation between endpoints. An open path fails closure, while a
figure eight is closed as a chain but is not one regular 2-cell boundary.

## 8. Quotients, folds, metrics, and costs

For a surjective linear fold `F` with source Gram `G`,

\[
Q=(FG^{-1}F^{\mathsf T})^{-1},\qquad
S_*=G^{-1}F^{\mathsf T}Q.
\tag{51.14}
\]

If `S=S_*+kr` with `k in ker F`, then

\[
S^{\mathsf T}GS-Q=(k^{\mathsf T}Gk)r^{\mathsf T}r.
\tag{51.15}
\]

Metric failure under a fold is retained as positive residual energy. A phantom
enlargement

\[
\widetilde H=
\begin{pmatrix}H+BB^{\mathsf T}&B\\B^{\mathsf T}&I\end{pmatrix}
\]

returns `H` exactly by Schur complement; deleting helpers does not.

Cost remains outside semantic equality. A multiobjective Pareto frontier may
retain several representatives, with hardware-specific functionals choosing
among them. The finite six-realization panel has three nondominated choices
and three different extractions.

## 9. Object-per-dimension is a double complex

On the nonconstant square diagram, face coefficients lie in `Q[x,y]`, edge
maps substitute `x=0,1` or `y=0,1`, and vertex maps compose substitutions.
Each cell carries the restricted Koszul complex `K(1,x,y)`. Restriction is a
Koszul chain map:

\[
d_K\rho=\rho d_K.
\tag{51.16}
\]

With relative degree `p`,

\[
D=\partial_{\rm rel}+(-1)^p d_K,\qquad D^2=0.
\tag{51.17}
\]

All 432 basis probes satisfy the relative, internal, commuting-square, and
total identities. The unit generator contracts every local Koszul cycle. This
promotes the square case of Theory 50's open relative/Koszul construction;
arbitrary secondary geometries remain open.

## 10. Nonlinear and positive relations

The exact target-corank-two fixture has fifteen Plücker coordinates, all
quadratic in four lift parameters. Its correct chart object is a quadratic
divisor hypergraph, not an affine wall matrix. Its fifteen ternary relation
cells are

\[
\Delta_{ij}\Delta_{kl}-\Delta_{ik}\Delta_{jl}
+\Delta_{il}\Delta_{jk}=0.
\tag{51.18}
\]

All vanish identically. This gives the missing type and a bounded exact
realization, while nonlinear Gale/positive classification remains open.

At presentation level, positive boundary transport is represented by a span

\[
P\longleftarrow R\longrightarrow B
\tag{51.19}
\]

whose projections are total and whose semantic folds commute. The finite
control has 14 rows and five multivalued parent presentations. A termwise
deletion is false, but semantic residue is single-valued after folding.

## 11. EML, branches, jets, and integration

EML remains a uniform refinement target rather than the source of raw
equations. On a chosen germ, rational formal series compute

\[
E(x,y)=e^x-\log y,\qquad dE=e^x dx-y^{-1}dy
\tag{51.20}
\]

through order ten, together with exact `exp-log`, local `log-exp`, and root
relations. A branch index `k` is a local-system coordinate:

\[
\log_k y=\log_0y+2\pi i k,\qquad E_k=E_0-2\pi i k.
\tag{51.21}
\]

Overlap indices obey a Čech cocycle and loops record monodromy. Guards and
branch data are part of the chart key.

Integration is the affine fiber

\[
D^{-1}(f)=F+\ker D.
\tag{51.22}
\]

On an oriented interval, formal differentiation/integration, Stokes/the
fundamental theorem, and integration by parts agree exactly. This is finite
formal calculus, not global analysis or measure theory.

## 12. Reflective discovery and independent ingestion

Twenty source-blind records produced 35 exact feature implications and twenty
competing quotient-cover hypotheses. Their multiplicity showed that the corpus
could not select the theorem. Independent reconstruction then exhausted 1,924
finite descent cases, 33,864 ambiguity graphs, and 4,096 triples of binary
spans; fourteen attacks were caught and ten Lean theorems compiled with
warnings as errors.

\[
\boxed{\text{chart search makes relations visible}
\;\not\Rightarrow\;\text{chart search promotes them}.}
\tag{51.23}
\]

Promotion requires source objects, a qualified statement, reconstruction,
counterexamples to nearby shortcuts, and an external/formal checker.

## 13. Consequences for the lineages

* **Poly complex:** exact local algebraic denotations and a normal-form sector.
* **ETP:** directed derivations and proof-relevant ambiguity-link cells.
* **EML:** uniform guarded analytic refinement with functorial finite jets and
  branch local systems.
* **Fold:** quotient/descent; its kernel pair, residual, or fiber is the exact
  information-loss object.
* **Factorization:** presentation fibers retained by packing; positive
  restriction becomes a correspondence.
* **Object-per-dimension:** genuine multigrading with a working
  relative/Koszul totalization.
* **Work2 topology:** attachment maps, realization gates, local links, and the
  distinction between chain and homotopy data.
* **Metrics:** transported contravariantly and placed on residual directions;
  they do not certify descent alone.
* **Positive geometry:** nonlinear divisors, Plücker syzygies, residue spans,
  and presentation fibers.

The essence is not “everything is a complex.” It is

\[
\boxed{\text{arranging operations in a complex exposes interfaces, kernel
pairs, ambiguity links, and residuals that composition alone hides}.}
\tag{51.24}
\]

## 14. Explicit frontier

1. Characterize geometric realizability of general phantom exactifications.
2. Prove separator/treewidth complexity bounds for the relational chart.
3. Extend and test the seed grammar beyond the constructed corpus.
4. Determine which higher links generate global relation-space coherence.
5. Identify the finite positive span with genuine amplituhedron residue data.
6. Develop nonlinear Gale duality for quadratic divisor hypergraphs.
7. Extend relative/Koszul totalization to general cellular ring diagrams.
8. Build global sheaf/monodromy and convergence-aware analytic semantics.
9. Make residual metrics functorial across nonlinear and positive spans.
10. Test whether geometric packing improves real search/optimization systems.

These are reopening hooks, not failures of the promoted core.

## 15. Evidence boundary

Theory 51 is supported by Works 739--755, seventeen frozen archives with 408
passing checks, an independent finite checker, fourteen adversarial mutations,
and a ten-theorem Lean spine. Every quantitative statement above is bounded as
stated. No historical Work was replayed during this campaign.
