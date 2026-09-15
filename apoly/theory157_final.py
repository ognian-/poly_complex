#!/usr/bin/env python3
"""Full assurance and scoped Theory 157 synthesis, Works 8099--8100."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory157_closure import compute as closure_compute
from theory157_common import ROOT, emit, materialize, phase_common


SYNTHESIS = r'''

Theory 157 asks whether the exact local coincidences accumulated through
Theory 156 can be transported across a change of carrier without erasing the
reason that transport works.  It deliberately combines eight fronts: the
affine-to-collision categorical wall, constructible nearby models, compact
and logarithmic metric geometry, graph-changing Schur reduction, below-top
Fano and Schubert algebras, higher Work2 cells, folded EML DAGs, and a bounded
two-layer reflective search.  The outcome is a guarded transport calculus,
not a declaration that these subjects are one object.

The campaign covers Works 7866--8100.  Every work has its own digest-valid
receipt and unique sequential commit.  No historical Work was replayed.
The source archive for *All elementary functions from a single operator*,
arXiv:2603.21852v2, remains pinned by SHA-256

```text
2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db
```

and contributes only the declared primitive
$E(x,y)=\exp(x)-\log(y)$, the constant one, and binary-tree syntax.  The DAG,
branch, jet, cotrace, and cost results below are native extensions.

### Relative categorical transport is the maximal elementary positive face

Let

\[
 1\longrightarrow K\cong\mathbb Z\longrightarrow D_\infty
 \longrightarrow C_2\longrightarrow1
\]

and let

\[
 F(M)=k[C_2]\otimes_{k[D_\infty]}M=M_K
\]

be translation coinvariants.  There is a canonical natural comparison

\[
 F(M\otimes N)\longrightarrow F(M)\otimes F(N),\qquad
 [m\otimes n]\longmapsto[m]\otimes[n].
\]

The relation defining diagonal coinvariants vanishes after the two separate
quotients.  Direct basis calculations verify associativity, unit, and
symmetry, so $F$ is colax symmetric monoidal.  It is not strong.  Over
$\mathbb F_2$, the two-dimensional swap module $V$ has
$\dim F(V)=1$, whereas $\dim F(V\otimes V)=2$; the comparison is surjective
with a one-dimensional kernel.

There is nevertheless an exact positive sector.  If $X$ is inflated from
$C_2$, then $K$ acts trivially on it and

\[
 F(\operatorname{Inf}X\otimes M)\cong X\otimes F(M).
\]

These projection-formula maps are coherent.  Thus $F$ is a strong
$\operatorname{Rep}(C_2)$-module functor.  The target tensor flip transports
through this isomorphism to a natural relative half-braiding between an
inflated collision object and an arbitrary affine input after coinvariants;
its relative hexagon reduces to ordinary tensor permutations.

The missing global face is measured in three independent ways.  First,
coinvariants are right exact but not left exact: an invariant line in the
swap module maps to zero after coinvariants.  Second, the derived functor for
the cyclic kernel is represented by

\[
 M\xrightarrow{\tau-1}M.
\]

For $V$ its homology profile is $(1,1)$; for $V\otimes V$ it is $(2,2)$,
while the tensor product of the two derived complexes has profile $(1,2,1)$.
The derived comparison is therefore not strong either.  Third, the standard
pairing on the modular swap module does not descend through the quotient,
because the relation line is not radical.

Finite-dimensional unitary translation representations do admit a canonical
repair: orthogonal projection identifies the coinvariant quotient with the
invariant subspace, and the relative projection formula and flip become
unitary.  This is only a relative dagger sector.  A two-dimensional unitary
$D_\infty$ representation with translation eigenvalues $i,-i$ has no
invariants, but its tensor square has two.  The tensor obstruction survives
unitarity.

### Constructible geometry realizes the residual rather than naming it

The resolved nearby laboratory is upgraded from a tuple of matrices to a
cellular constructible local system.  Three contractible charts cover the
exceptional circle and their overlap nerve is a three-cycle.  With
$C=ST$ on each edge, total holonomy is $C^3=Z$.  A gauge transformation
concentrates it in the closing edge:

\[
 (C,C,C)\sim(I,I,Z).
\]

For a stalk $V$, the cellular coboundary has three vertex and three edge
blocks.  Eliminating the first two chart variables identifies its cohomology
with the kernel and cokernel of $Z-I$.  In the permutation receiver the
nine-by-nine differential has rank six and cohomology $(3,3)$.  In the
dual-number Hecke response receiver the twelve-by-twelve differential has
rank ten and cohomology $(2,2)$.

The response filtration retains more than its total.  Its associated graded
has profile $(4,4)$, and the first response differential has rank two,
producing total profile $(2,2)$.  Modulo three the exceptional response
$3\varepsilon I$ vanishes and the circle profile jumps to $(4,4)$.  Cutting
the final edge gives an interval differential of rank six and cohomology
$(3,0)$; restoring the edge is precisely the mapping cone of $Z-I$.

Taking the exceptional circle times a strict-meridian circle gives a
two-parameter constructible torus.  Its total complex has dimensions
$3n,6n,3n$ and differentials

\[
 d_0=(\delta,B),\qquad d_1=(B,-\delta),\qquad B=S-I.
\]

Centrality makes $d_1d_0=0$.  The permutation ranks are $(7,7)$ and its
cohomology is $(2,4,2)$; the response ranks are $(11,11)$ and its cohomology
is $(1,2,1)$.  Reducing modulo three kills the exceptional response but not
the independently retained strict response, so the torus still has
$(1,2,1)$.  Coefficient, filtration, and meridian direction cannot be folded
into one flag.

The campaign's first literal unification follows.  After fixing one
monodromy module, the complexes for

* cyclic derived coinvariants,
* circle local-system cohomology,
* cut-and-reglue excision, and
* one-generator nearby Koszul totalization

are the same two-term complex

\[
 \boxed{V\xrightarrow{T-I}V}.
\]

For two commuting monodromies this extends to the three-term Koszul complex
$V\to V^2\to V$, realized by the explicit torus.  This theorem is exact at
the fixed-module chain level.  Naturality over a larger sheaf category,
proper base change, and a general mixed nearby functor remain open.

### Metric completion and graph-changing factorization

On the common open orbit write $z=e^{t+i\phi}$.  The normalized metrics are

\[
 g_{\log}=dt^2+d\phi^2,
 \qquad
 g_{\mathrm{FS}}=\operatorname{sech}^2(t)g_{\log}.
\]

This is an exact conformal transport.  The radial antiderivative for the cap
is $2\arctan(e^t)$ and its total radial length is $\pi$; its angular orbit has
circumference $2\pi\operatorname{sech}t$ and collapses at both ends.  The
logarithmic metric is an infinite flat cylinder with constant circumference.
The cap has normalized Gaussian curvature one, the cylinder curvature zero,
and the identity has no uniformly Lipschitz inverse.  They are not
quasi-isometric through this comparison.  The relative fold remains lossless
because it stores $t$, the conformal factor, angular period, and both
completion tags.

This metric difference becomes topological.  The angular generator survives
on the open logarithmic cylinder and contracts after the smooth cap point is
adjoined.  A local system with nontrivial meridian cannot extend over that
point as an ordinary local system.  It can extend constructibly if the cap is
retained as a singular stratum, with nearby residual $T-I$.  Completion,
branch monodromy, and constructible excision therefore share an exact guarded
interface.

Now give every edge from the first source of $K_{2,q}$ weight $a$ and every
edge from the second source weight $b$.  Its tree cofactor is

\[
 \Psi_{K_{2,q}}=q\,ab(a+b)^{q-1}.
\]

Eliminating all sinks by a Schur complement gives two sources joined with
effective conductance $qab/(a+b)$.  The eliminated block has determinant
$(a+b)^q$, and harmonic extension sends each eliminated potential to
$(ax_0+bx_1)/(a+b)$.  Eliminating the two sources instead gives a complete
graph on the $q$ sinks, every edge having conductance $(a+b)/q$.  Its
cofactor is $(a+b)^{q-1}/q$ and the eliminated source block contributes
$q^2ab$.  Both factorizations reconstruct the original cofactor, and both
preserve boundary Dirichlet energy after harmonic minimization.

At $a=b=1/(2q)$, the complete-graph edge is $1/q^2$, exactly the uniform
softmax Hessian graph.  Its cofactor $q^{-q}$ times the source determinant
$1/4$ equals the original $K_{2,q}$ cofactor $1/(4q^q)$.  For nonuniform
profiles $(a_i),(b_i)$ the reduced edge is

\[
 w_{ij}=\frac{a_i a_j}{A}+\frac{b_i b_j}{B}.
\]

It has a scaled rank-one softmax form precisely when every profile minor
$a_i b_j-a_j b_i$ vanishes.  Those Plücker minors are the exact residual of
the attempted factorization.

### Below-top polynomial geometry and its integral boundary

The rational Fano-quiver reducer is extended through every graded degree in
four source-guarded finite presentations.  Their Hilbert vectors are

\[
\begin{array}{c|c}
(q,m)&(\dim A^0,\ldots,\dim A^N)\\ \hline
(1,2)&(1,2,1)\\
(3,1)&(1,4,1)\\
(5,1)&(1,6,16,6,1)\\
(3,2)&(1,4,10,20,26,20,10,4,1).
\end{array}
\]

A stable-tree point class normalizes the top trace.  Multiplication followed
by that trace gives full-rank Poincaré pairings in every complementary degree.
Multiplication by the anticanonical class has full expected Lefschetz rank
through the middle.  Exact primitive kernels have dimensions
$(1,3,6,10,6)$ in the largest fixture, and the signed primitive forms are
positive definite in every tested degree.  These are full finite
Poincaré--Lefschetz--primitive--positivity laboratories, not dimension-only
shadows.

An exact Sage Smith computation finds no nonunit invariant factor in any
degree of the four defined integral candidate presentations, and their free
ranks agree with the rational reducers.  The word *candidate* is essential:
the calculation does not identify those presentations with integral Chow
rings and does not quantify over all $q,m$.

The non-toric client $\operatorname{Gr}(2,4)$ is represented by

\[
 \mathbb Z[c_1,c_2]/
 (c_1^3-2c_1c_2,\;c_1^4-3c_1^2c_2+c_2^2).
\]

It has Hilbert vector $(1,1,2,1,1)$ and no torsion in this presentation.  For
$\sigma_{11}=c_2$, $\sigma_2=c_1^2-c_2$, and the point $c_2^2$,

\[
 \sigma_2^2=\sigma_{11}^2=[\mathrm{pt}],\qquad
 \sigma_2\sigma_{11}=0,
\]

and multiplication by $c_1$ sends either degree-two Schubert class to
$\sigma_{21}$.  Also $c_1^4=2[\mathrm{pt}]$, the Plücker degree.
Writing $c_1=x_1+x_2$, $c_2=x_1x_2$ exposes the Weyl anti-invariant
$\Delta=x_1-x_2$.  For symmetric $f$,

\[
 \partial(\Delta f)=2f.
\]

The inverse divides by two over $\mathbb Q$; integrally the Weyl order is a
real residual.  This client joins Schubert partitions, Chern-root ETP
supports, Pieri factorization paths, Weyl transport, and object-per-degree
pairings without claiming a general non-toric theorem.

### Work2 becomes a full finite object-per-dimension tower

A stable $K_{2,2n+1}$ tree is encoded by a sign word with $n$ plus signs, one
zero, and $n$ minus signs.  A rank-$d$ active-block object ties $d+1$
coordinates containing the zero while fixing the outside signs.  Its facets
are the contained active blocks one rank lower.  Supporting functionals expose
these as literal orbit-polytope faces, rather than guessed fillers.

At rank three, equal active signs give tetrahedra; mixed signs give
twelve-vertex cells with four triangular and four hexagonal facets.  For
$q=5$, the ten three-cell boundaries have rank nine and fill the old
nine-dimensional $H_2$, leaving one $H_3$ class before the top cell.  For
$q=7$, seventy tetrahedral and 210 mixed cells give 280 three-cells; their
boundary rank is 209 and fills the old 209-dimensional $H_2$, leaving
$H_3$ of dimension 71 before rank four.

Continuing all active blocks gives

\[
\begin{array}{c|c|c}
q&f\text{-vector}&\operatorname{rank}(\partial_1,\ldots)\\ \hline
3&(6,6,1)&(5,1)\\
5&(30,60,40,10,1)&(29,31,9,1)\\
7&(140,420,490,280,84,14,1)&(139,281,209,71,13,1).
\end{array}
\]

Every consecutive boundary composite is zero over $\mathbb F_2$.  Each full
complex has one-dimensional $H_0$ and no positive homology; deleting its
unique top cell leaves the expected boundary sphere class.  Relative
attachment data—the active block, outside signs, vertex set, facet addresses,
and incidence boundary—reconstructs the whole tower.  Folding every vertex
to the common rational Chow point class therefore retains a lossless ranked
history fibre.

Two separators matter.  The $q=5$ f-vector
$(30,60,40,10,1)$ is not its Chow Hilbert vector $(1,6,16,6,1)$, so the top
augmentation is not a degreewise Chow duality.  And the historical native
Work2-50 packet has 157 nonliteral addressed seams and no explicit higher
fillers.  The active-block tower is a successful adjacent Work2 model, not a
solution of that different tail.

### Folded EML DAGs preserve what scalar evaluation cannot

The finite shared client is

\[
 u=E(x,1),\qquad v=E(u,u),\qquad z=E(v,u),
 \qquad E(a,b)=e^a-\log b.
\]

For real $x$, $u=e^x>0$, so both logarithmic consumers are defined on the
principal chart.  The DAG uses three EML gates; its unfolded tree uses five.
The fold is lossless only because its fibre keeps the three occurrences
$u@v.\mathrm{left}$, $u@v.\mathrm{right}$, and
$u@z.\mathrm{right}$, together with their port addresses and topological
order.

Every node uses the uniform first-jet rule

\[
 dE=e^a,da-\frac{db}{b}.
\]

Forward tangent propagation, reverse cotrace, direct differentiation, and a
directed-path sum agree at five high-precision fixtures.  Reverse copying is
the additive codiagonal: the three cotangent contributions at $u$ are summed
before multiplying by $du/dx$.  With local edge responses $a,b,c,d,e$, the
same response has expanded and factored forms

\[
 abd+acd+ae=a[d(b+c)+e].
\]

Port addresses are indispensable because the two parallel $u\to v$ edges
enter different EML arguments and carry different derivative weights.

Branch data is consumer-relative.  Give the two logarithmic uses independent
deck integers $k_v,k_z$.  Then

\[
 v=v_0-2\pi i k_v,qquad z=z_0-2\pi i k_z.
\]

The next exponential kills the inner integer $k_v$, while the outer integer
$k_z$ survives.  All branch packets have the same local first derivative.
Consequently $(k_v,k_z)=(0,0)$ and $(1,0)$ have equal output value and first
jet but different reconstructible histories.  A scalar output branch label
cannot represent this fold.

Sharing is also not intrinsically optimal.  The tree costs five E gates;
the DAG costs three E gates, one store, and three loads.  It wins exactly when

\[
 C_{\mathrm{store}}+3C_{\mathrm{load}}<2C_E.
\]

The compute-expensive fixture selects sharing, while the memory-expensive
fixture selects recomputation.  The typed fold retains both realizations and
the declared hardware cost algebra.

### One elimination calculus, several receivers

Write the three EML definitions as constraints.  With local derivatives
$a,b,c,d,e$, their internal Jacobian is unit lower triangular:

\[
 J=\begin{pmatrix}
 1&0&0\\
 -(b+c)&1&0\\
 -e&-d&1
 \end{pmatrix}.
\]

Solving $J(du,dv,dz)^{\mathsf T}=(a,0,0)^{\mathsf T}$ yields the same
three-path response.  Kron reduction and tangent-linearized EML folding are
therefore both exact block Gaussian elimination with a reconstruction map.
This is the second literal cross-lineage calculus.

The receiver stops are equally important.  Graph elimination carries a
symmetric positive semidefinite Laplacian, Dirichlet minimization, and a block
determinant.  EML elimination carries a nonsymmetric unitriangular constraint
Jacobian, analytic value, branch sheet, and path cotrace.  The shared Schur
schema transports method; it does not equate energy, determinant, value, or
branch.

The deck--nearby comparison illustrates the same principle.  Homogenizing an
affine logarithm deck translation gives a two-dimensional unipotent module
with a rank-one square-zero residual.  The four-dimensional exceptional Hecke
response has rank two, square zero, and Jordan type $(2,2)$: over
characteristic zero and after a nonzero scale normalization it is two copies
of the deck residual.  Modulo three the Hecke residual vanishes.  The complex
analytic deck action has no declared mod-three receiver, so the bridge stops
at its coefficient guard.

### Stability is a graded fold, not just a count

For $q=2n+1$, grade every $K_{2,q}$ tree by how many noncentral sinks choose
the first source.  Stability selects the central grade $n$.  The full
polynomial

\[
 q,ab(a+b)^{2n}
\]

contains the stable polynomial

\[
 q\binom{2n}{n}(ab)^{n+1}
\]

as that central coefficient.  At $a=b$, the stable fraction is
$\binom{2n}{n}/2^{2n}$ and the stable count is
$q(n+1)\operatorname{Cat}_n$.  This is a guarded enumerative adapter to the
Catalan/associahedral sector, not a canonical cell bijection.

The grading explains a loss in graph transport.  Ordinary Kron reduction
preserves the total determinant and boundary energy but forgets which source
choice produced a tree.  It therefore forgets stability unless the imbalance
grading is placed in the residual fibre.  Conversely, the contractible
Work2 tower augments all stable-tree vertices to the common top Chow class
and resolves the histories of that equality.  Stable coefficient extraction,
factorization, softmax determinant, Chow point, Catalan shadow, and Work2
history now form a single reconstructible packet under the odd-$q$ and
grading guards.

### Reflective discovery and publication

The V2 feedback driver composes the common V3 atlas search with depth-ten
recursive saturation, complete proof forests, 21 two-rule macro views, a
first and second meta-grammar layer, semantic echo rejection, feature-novelty
scores, and delayed candidate re-entry.  It starts from twenty native typed
carriers and 25 registered candidate rules.  Four requested rounds are
available; the actual additions are

\[
 9,\quad3,\quad0,
\]

so the third round is a measured local plateau.  No fact, macro, or candidate
cap is reached.  Five masked holdouts recover the cone, Kron, Hodge, Work2,
and EML targets.  Removing the corresponding seed blocks exactly the expected
downstream family in four ablations.  Sixteen hostile authority/quantifier
casts are rejected.

The loop exposes twelve candidates and performs zero promotions.  Native
adjudication then proves the fixed-module residual-cone theorem, retains the
deck/nearby and Schur-fold questions with guards, and rejects a
determinant--primitive--history rank analogy because it has no canonical map.
Search made these possibilities visible; it did not confer theorem status.

The append-only grammar has 8,282 productions, a Theory 157 delta of 412.
The current global atlas contains

\[
\begin{array}{c|r}
\text{nodes}&8,574\\
\text{edges}&9,936\\
\text{higher cells}&4,639\\
\text{proof routes}&152,760\\
\text{residual signatures}&2,193.
\end{array}
\]

Every one of the 225 pre-publication Works, ten phase packets, twenty native
search carriers, twenty interaction results, 25 rules, 21 macros, twelve
temporary candidates, 64 negative controls, and fifteen open successor ports
is represented.  Three live current-root searches pass through the lazy
SQLite index with zero copied semantic payloads.  A 244-record multiscale
federation exposes 63 lazy handles, all feedback diagnostics, six exact
interaction bridges, and the default proposal-only driver.  Longer proof
paths remain present even when a macro offers a shorter view.

Independent assurance is deliberately heterogeneous.  A read-free
standard-library reconstruction performs 1,103 checks from fresh definitions:
modular coinvariant ranks, constructible circle and torus matrices, 55 exact
rational $K_{2,q}$ determinant fixtures, 33 conformal samples, profile-minor
controls, the full $q=3,5,7$ active-block complexes, 21 EML value/jet
fixtures, 49 branch packets, 360 hardware-cost comparisons, stable Catalan
coefficients, and a bounded fixed-point chart.  It imports no project code and
reads no artifact.  A separate Lean module proves 188 formal shadows,
including 36 explicit carrier, coefficient, receiver, and authority
separations, and compiles with warnings as errors.  Neither mechanism is
treated as a replacement for source or geometric proof.

### Consequences for the formerly separate lineages

**Poly complex.**  It now has below-top graded multiplication, trace,
Lefschetz, primitive, Smith-candidate, and non-toric Schubert receivers.  The
top polynomial state-sum is no longer its only usable output.

**Factorization.**  It gains two graph-changing Schur factorizations,
determinant residuals, profile Plücker obstructions, a central stability
grading, and an EML path-factorization client.  Factorization history can be
transported rather than merely expanded.

**ETP.**  It operates on nullary constants, binary analytic constraints,
copy/cotrace wiring, graph reductions, Chern-root supports, constructible
transitions, and ranked incidence.  Operation arity and cell dimension are
separate typed data.

**EML.**  It gains its first fully lossless tree-to-DAG fold.  Uniform
microscopic syntax now coexists with consumer-relative branches, forward and
reverse response, factorized paths, and hardware-dependent sharing.  It also
becomes a nonlinear client of the common elimination calculus.

**Fold.**  It gains four concrete relative residuals: metric completion,
Schur reconstruction and determinant, branch occurrence history, and ranked
Work2 face incidence.  A fold is exact when its fibre reconstructs what its
base forgets; exactness is no longer synonymous with scalar preservation.

**Object-per-dimension.**  It becomes literal on an entire finite family of
orbit polytopes.  Higher rank records attachment and coherence, while the top
augmentation connects the tower to Chow.  The below-top mismatch now states
exactly what a future chain-to-Chow construction must add.

**Work2.**  The stable-tree adjacent model progresses from a two-complex with
large $H_2$ to complete contractible rank towers.  This is strong evidence for
higher history cells as semantic objects, while the native addressed tail
remains a distinct frozen frontier.

**Topology and nearby geometry.**  The same meridian is visible as a deck
class, a constructible transition, a cone differential, a metric-completion
obstruction, and a Koszul generator.  The framework can now state where those
views coincide literally and where coefficient or completion prevents
transport.

### Benchmark verdict and successor frontier

The three continuing benchmarks all gain machinery and none is closed.
Classic Hodge gains exact finite Poincaré, Lefschetz, positivity, integral
candidate, non-toric Schubert, and stable top-history laboratories, but no
mechanism sends an arbitrary rational Hodge class to an algebraic cycle.
Categorical-Kähler Conjecture 5.8 gains a relative module half-braiding and a
small unitary dagger sector, but no global diagrammatic all-Hilbert comparison.
The discrete-Lie track gains a rank-two $\mathbb Z^2$ Koszul carrier and an
$\mathrm{SL}_2$-shaped Plücker-minor packet, but no higher-rank lattice
rigidity invariant.

The next high-value frontier is consequently constructive:

1. naturalize the fixed-module residual cone over a declared morphism class;
2. define a compositional typed elimination operad carrying reconstruction,
   determinant, symmetry, branch, and cotrace fields;
3. lift Kron reduction to the imbalance-graded tree polynomial and compute
   whether central extraction commutes with elimination;
4. build a genuine filtered chain-to-Chow map whose top augmentation is the
   known Work2 fold;
5. identify an actual integral Chow presentation and extend the non-toric
   Weyl client;
6. replace the single EML DAG by a branch sheaf of addressed DAGs with higher
   jets and nested sharing;
7. determine the maximal relative unitary dagger subcategory and test one
   diagrammatic lift; and
8. teach reflection to search naturality squares, elimination interfaces, and
   grading-preservation horns while retaining external adjudication.

The mature statement is therefore a scoped one.  Mathematical operations
arranged on a typed complex can share exact chain, elimination, grading, and
reconstruction calculi across very different subjects.  Higher cells record
why alternative histories agree; residual fibres record what a projection
forgets; typed guards say where a transport is legal; and the global atlas
keeps successes, failures, and partial similarities available for later
discovery.  The framework has moved closer to a global theory because it can
now manufacture exact cross-lineage theorems and exact counterexamples with
the same machinery—not because every remaining frontier has been collapsed.

> **Freeze evidence, not ontology.**
'''


ENTRIES = {
    8099: (
        "theory157-full-assurance.md", "Theory 157 full assurance",
        "All 233 preceding campaign receipts, nine native phase panels, sixty-four hostile controls, the pinned EML source, independent and formal reconstructions, append-only grammar and atlas, cumulative documents, multiscale federation, and open benchmark ports agree before synthesis.",
    ),
    8100: (
        "theory-157.md", "Theory 157 -- guarded transport across typed carriers",
        "Scoped synthesis theorem. " + SYNTHESIS,
    ),
}
SLUGS = {8099: "Theory157-full-assurance", 8100: "Theory157-synthesis"}
PANEL = ROOT / "theory157-full-assurance-panel.json"
SYNTHESIS_PANEL = ROOT / "theory157-synthesis-panel.json"


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory157/grammar-manifest.json")
    manifest = load("atlas-deltas/theory157/atlas/manifest.json")
    atlas = load("theory157-atlas-integration-panel.json")["atlas"]
    documents = load("theory157-document-integration-panel.json")["documents"]
    multiscale = load("theory157-multiscale-panel.json")
    feedback = load("theory157-feedback-panel.json")
    source_exact = (digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"]
                    and all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                            for x in manifest["deltas"].values()))
    return {"grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
            "atlas": atlas, "documents": documents, "multiscale": multiscale,
            "feedback": feedback, "source_digests_exact": source_exact}


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory157*.py")) + [
        ROOT / "apoly/atlas_feedback_loop_v2.py", ROOT / "apoly/atlas_search_driver_v3.py",
        ROOT / "apoly/persistent_federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def compute(last):
    return {"closure": closure_compute(last), "integration": integration_state(),
            "Python": python_compile(), "historical_work_replays": 0,
            "authority": "native panels plus pinned source, independent reconstruction, formal shadow, receipt chain, current-root storage, and hostile separators"}


def common_checks(work, data):
    closure, integration = data["closure"], data["integration"]
    atlas, multiscale, feedback = integration["atlas"], integration["multiscale"], integration["feedback"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "all_prefix_receipts": closure["chain"]["all_exact"],
        "independent1103": closure["independent"]["check_count"] == 1103 and not closure["independent"]["failures"],
        "read_free": closure["independent_audit"]["clean"],
        "formal188": closure["formal"]["warning_free"] and closure["formal"]["theorem_count"] == 188 and closure["formal"]["scope_count"] == 36,
        "hostile64": closure["hostile"]["count"] == 64 and closure["hostile"]["all_pass"],
        "source_pinned": closure["source"]["digest_exact"],
        "gaps_scoped": len(closure["gaps"]["open"]) == 15 and not any(closure["gaps"][x] for x in ("classic_Hodge", "categorical_Kahler_5_8", "discrete_Lie_rigidity", "native_Work2_50", "EML_equational_completeness")),
        "grammar8282": integration["grammar"]["count"] == 8282,
        "atlas_counts": atlas["global_counts"] == {"nodes": 8574, "edges": 9936, "higher_cells": 4639, "proof_routes": 152760, "residual_signatures": 2193},
        "atlas_prefix": atlas["prefix_exact"],
        "atlas_source_digests": integration["source_digests_exact"],
        "current_root": len(atlas["current_root"]["queries"]) == 3 and atlas["current_root"]["payloads_copied"] == 0,
        "typed_integrated": all(integration["documents"]["typed"].values()),
        "roadmap_integrated": all(integration["documents"]["roadmap"].values()),
        "feedback": feedback["loop"]["promotion_count"] == 0 and len(feedback["loop"]["candidates"]) == 12 and feedback["loop"]["fixed"],
        "multiscale": multiscale["recursive_exact"] and multiscale["SQLite_exact"] and multiscale["default_driver"] and multiscale["payloads_copied"] == 0 and multiscale["lazy_handles"] == 63,
        "Python_warning_free": data["Python"]["clean"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def synthesis_checks(data):
    text = " ".join((ROOT / "theory-157.md").read_text().split())
    required = (
        "Claim 157.235", "Scoped synthesis theorem", "colax symmetric monoidal",
        "one-dimensional kernel", "relative half-braiding", "not strong either",
        "overlap nerve is a three-cycle", "$(3,3)$", "$(2,2)$", "$(2,4,2)$", "$(1,2,1)$",
        "V\\xrightarrow{T-I}V", "mapping cone", "\\operatorname{sech}^2(t)",
        "radial length is $\\pi$", "no uniformly Lipschitz inverse", "qab/(a+b)", "$q^2ab$",
        "Plücker minors", "$(1,6,16,6,1)$", "Poincaré", "Lefschetz",
        "candidate presentations", "$\\operatorname{Gr}(2,4)$", "280 three-cells",
        "157 nonliteral", "three EML gates", "reverse cotrace", "abd+acd+ae",
        "shared Schur", "central coefficient", "9,\\quad3,\\quad0",
        "zero promotions", "8,282 productions", "152,760", "1,103 checks",
        "188 formal shadows", "Poly complex", "Factorization", "ETP", "EML",
        "Object-per-dimension", "Work2", "Classic Hodge", "Conjecture 5.8",
        "discrete-Lie", "Freeze evidence, not ontology",
    )
    return {**common_checks(8100, data),
            "prefix234": data["closure"]["chain"]["count"] == 234,
            "markers": all(x in text for x in required),
            "synthesis_substantial": len(text) > 24000}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    checks = common_checks(work, data) if work == 8099 else synthesis_checks(data)
    if work == 8099:
        checks["prefix233"] = data["closure"]["chain"]["count"] == 233
    if write:
        (PANEL if work == 8099 else SYNTHESIS_PANEL).write_text(
            json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8099, 8100), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
