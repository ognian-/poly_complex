#!/usr/bin/env python3
"""Full assurance and scoped synthesis, Works 7864--7865."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory156_closure import compute as closure_compute
from theory156_common import ROOT, emit, materialize, phase_common


SYNTHESIS = r'''
Theory 156 starts from the one missing strong categorical face of Theory 155,
but it does not treat that face in isolation.  It combines a categorical
obstruction laboratory, resolved finite multi-nearby charts, compact and
logarithmic metric geometry, a source-pinned Fano-quiver degree calculation,
stable-tree Work2 histories, and a bounded reflective feedback loop.  The
campaign's central discovery is a same-carrier unification: once the weighted
graph is fixed, determinant, spanning tree, cotree factorization, stability,
Chow point class, Catalan coefficient, Weyl anti-invariant, and exchange
history become different ranked views of one reconstructible object.  The
failure of cross-graph or cross-receiver transport remains part of that object
rather than being hidden.

### The strong categorical face becomes an obstruction diagram

Over $\mathbb F_2$, let $A$ have basis

\[
  1,u,u^2,t,ut,u^2t
\]

and relations

\[
  u^3=0,\qquad t^2=1,\qquad tu=(u+u^2)t.
\]

The substitution $\sigma(u)=u+u^2$ is an involution modulo $u^3$, and direct
basis multiplication verifies all 216 associativity triples.  Killing $u$ and
sending $t$ to $g$ gives a surjective algebra map

\[
  A\longrightarrow\mathbb F_2[C_2].
\]

Its kernel is four-dimensional.  If $x=1+u$, the invariant $x+x^{-1}=u^2$ is
nonzero and central upstairs and is killed by the quotient.  Both
$g\mapsto t$ and $g\mapsto xt$ are algebra sections, but their two reflection
restrictions are not naturally interchangeable: a two-dimensional module on
which one reflection acts trivially and the other swaps coordinates has fixed
dimensions two and one.

The quotient supplies a canonical strong inflation functor in the direction

\[
  \operatorname{Rep}(C_2)\longrightarrow
  \operatorname{Rep}(C_2*C_2),
\]

opposite to the desired affine-to-collision comparison.  Restriction along a
chosen reflection has the desired direction and is strong, but the choice is
additional structure.  Translation coinvariants remove that choice and are
left adjoint to inflation, but a direct tensor-square test shows that they are
not strong monoidal: the selected module has one-dimensional coinvariants,
whereas its tensor square has two-dimensional coinvariants instead of one.

The collision target itself is not deficient.  Its representation category
is symmetric monoidal, and the regular object carries the tensor flip as an
honest half-braiding; the unit, naturality, and hexagon equations hold on the
basis.  Consequently the missing face has split into precise requirements:
one still needs a translation-sensitive diagrammatic affine-Hecke realization
and a coherent source-to-target half-braiding comparison.  An algebra quotient,
a module-category equivalence, or target symmetry cannot impersonate either.
This is a useful no-go result for the naive construction, not a proof that no
lax, relative, derived, or correspondence-valued comparison can exist.

### Resolution localizes nearby curvature

On the three-root permutation module, adjacent transposition meridians $S,T$
satisfy the $A_2$ braid relation but do not commute.  For

\[
  A=S-I,\qquad B=T-I,
\]

the naive two-direction Koszul composite is

\[
  d_1d_0=BA-AB,
\]

of rank two over $\mathbb Q$, $\mathbb F_2$, and $\mathbb F_3$.  This cleanly
separates braided compatibility from strict multi-parameter compatibility.

The full twist $Z=(ST)^3$ is central.  It becomes the identity in the root
permutation receiver, but after blowing up the triple collision it is the
exceptional meridian.  Each chart pairs $Z$ with one strict-transform
meridian, $S$ or $T$.  These pairs commute, their Koszul curvature vanishes,
the two charts are conjugate, and their homology dimensions are

\[
  (2,4,2).
\]

Swapping the two Koszul directions gives an explicit chain isomorphism for
the resolved pair.  Thus the order obstruction has not mysteriously vanished;
it has been localized in the unresolved overlap and replaced by central plus
strict directions on the wonderful chart.

A dual-number Hecke lift reveals why the exceptional direction must be
retained.  At first order near $q=1$ its full-twist response is

\[
  Z-I=3\varepsilon I.
\]

The corresponding four-dimensional response Koszul complex has differential
ranks $(3,3)$ and homology dimensions $(1,2,1)$.  Erasing the exceptional
response returns the $(2,4,2)$ value profile.  Reducing modulo three kills the
central response while leaving the strict jet.  Coefficient, filtration, and
chart are therefore independent type axes.  These are exact finite
monodromy/Koszul receivers; they do not construct sheaf-theoretic derived
multi-nearby cycles, a mixed filtration comparison, or global descent.

### Metric completion and graph determinant become visible together

For simplex coordinates $p_i$, the log-sum-exp moment Hessian is

\[
  H=\operatorname{diag}(p)-pp^{\mathsf T}.
\]

This is exactly the weighted complete-graph Laplacian.  It has the constant
vector as kernel, rank $q-1$ in the positive simplex, and each principal
cofactor is the weighted spanning-tree sum.  In the normalized complete-graph
case that cofactor is $\prod_i p_i$.  The metric determinant is therefore not
merely analogous to a grove invariant: it is a matrix-tree receiver.

Completion remains a separate datum.  In the binary toric chart, the
Fubini--Study radial direction reaches the boundary in finite length and its
angular orbit collapses.  In the collision complement, the $d\log$ metric is
an infinite cylinder and its phase orbit does not collapse.  A relative fold
stores the shared incidence and angular/radial variables together with this
completion residual.  It does not claim an isometry between the cap and the
cylinder.

For $q$ ordered points under common radial scaling, every pair difference
contributes one $d\log$ term, giving radial residue

\[
  \binom q2.
\]

The full twist has exponent $q(q-1)$, and under the campaign's length-two
affine normalization its weight is

\[
  2q(q-1)=4\binom q2.
\]

Thus pair incidence, logarithmic radial energy, braid winding, and affine
weight share an exact integer skeleton while retaining different receivers.

### The Fano-quiver laboratory

The source archive for Pengcheng Zhang's *Degrees of Fano Quiver Moduli*,
arXiv:2609.13599v1, is pinned by SHA-256

```text
291714c394e1201c1f6e363221bf17fca4378e1cc6a41a369ebe1290c07270d4
```

and its statements remain separate from native calculations.  For
$K_{2,q}^m$, the campaign reconstructs the rational Chow presentation from
one gauge relation, the arrow-pair products, and the majority-subset unstable
products.  The quotient dimension is

\[
  N=2qm-q-1,
\]

and the anticanonical class is reduced in the same sparse homogeneous quotient
as a stable-tree point class.  The standard-library reducer independently
obtains

\[
\begin{array}{c|c}
(q,m)&(-K)^N\\ \hline
(1,2)&8\\
(3,1)&6\\
(3,2)&12128256\\
(5,1)&230.
\end{array}
\]

An independently transcribed finite partition sum also gives

\[
  4678810092768240\quad\text{for }(q,m)=(3,3),
  \qquad 23548\quad\text{for }(7,1).
\]

All six stable tree shapes for $q=3$ and all thirty for $q=5$ have equal
classes in the tested rational top Chow quotient.  This is quotient equality,
not equality of their free polynomial representatives.

For odd $q=2n+1$, the corrected central MacMahon formula is

\[
  \sum_{i=0}^{n}(-1)^{n-i}
  \binom{2n+1}{n-i}(2i+1)^{2n}.
\]

It reproduces the source table through $q=13$:

\[
  1,6,230,23548,4675014,1527092468,743288515164.
\]

Two apparent source inconsistencies are retained as source-separator paths.
The binomial coefficient printed in the main displayed conjecture is constant
in $i$ and gives $24$ at $q=3$, whereas the table and appendix formula give
$6$.  The $q=1,m=2$ prose gives only the binomial factor $2$, while the
proposition code and anticanonical geometry include $m^{2m-2}$ and give $8$.
The project neither silently edits the source nor promotes these observations
to authorial errata.

Splitting the rank-two vertex of the subspace quiver yields the opposite of
$K_{2,q}^1$ with a Weyl involution exchanging $x_1,x_2$.  The anti-invariant
channel is divisible by

\[
  \Delta=x_2-x_1.
\]

Multiplication and division by $\Delta$ are permitted only in this retained
rational channel.  The toric Stanley--Reisner, ETP support, factorization-tree,
and object-per-dimension adapters consequently share input data without
claiming that every toric variety is a quiver moduli or that rational Chow
equality is integral equality.

### Stable-tree topology reactivates Work2

A spanning tree of $K_{2,q}$ has one sink joined to both sources and chooses
one source at every other sink.  Canonical stability for $q=2n+1$ keeps exactly
$n$ choices on either side.  It is therefore encoded by a word with
multiplicities

\[
  (1^n,0,(-1)^n).
\]

Swapping the zero with a sign is exactly one basis exchange.  The exchange
graph is the one-skeleton of the corresponding multipermutohedral orbit; it
has

\[
  V=q\binom{q-1}{n},\qquad E=\frac{V(q-1)}2.
\]

If the two active signs agree, the local rank-two orbit is a triangle.  If
they differ, it is a hexagon carrying the $A_2$ braid face.  Exact bitset
boundary matrices give

\[
\begin{array}{c|rrrrr|rr}
q&V&E&F_3&F_6&\operatorname{rank}\partial_2&H_1&H_2\\ \hline
3&6&6&0&1&1&0&0\\
5&30&60&20&20&31&0&9\\
7&140&420&280&210&281&0&209.
\end{array}
\]

Triangles alone leave $H_1$ dimensions $11,71$ at $q=5,7$; hexagons alone
leave $12,100$.  Both face types are necessary to kill the graph cycle space.
The surviving $H_2$ records relations among local history laws and asks for
three-cells.  Folding to the common Chow point class preserves that scalar
base while the relative fibre retains tree choice, edge path, polygon
certificates, and $H_2$ class.

This is substantial new progress in the Work2 style: topology now organizes
alternative factorizations rather than only evolution sequences.  It is not a
replay or solution of the native Work2-50 frontier.  That older lineage's 157
composite-tail laws and missing coherent three-cells remain a separately typed
residual, available for a future boundary comparison.

### The same-graph unification theorem

Let

\[
  \Psi_G(w)=\sum_{T\text{ spanning tree}}\prod_{e\in T}w_e.
\]

Its cotree complement polynomial is exactly

\[
  C_G(w)=\left(\prod_{e\in E(G)}w_e\right)\Psi_G(w^{-1}).
\]

This elementary reciprocity is the hinge that lets the metric and
factorization receivers meet without identifying different graph families.
For $K_{2,q}$, giving all first-source edges weight $a$ and all second-source
edges weight $b$ yields

\[
  \Psi_{K_{2,q}}(a,b)=q\,ab(a+b)^{q-1}.
\]

When $q=2n+1$, stability extracts its central coefficient

\[
  q\binom{2n}{n}=q(n+1)C_n.
\]

The stable fraction among all trees is

\[
  \frac{\binom{2n}{n}}{4^n},
\]

and the stable cotree sum is

\[
  q\binom{2n}{n}(ab)^n.
\]

Every term represents the same tested rational Chow point class, so its orbit
fold is $q\binom{2n}{n}[\mathrm{pt}]$.  The polynomial is symmetric in $a,b$;
multiplication by $b-a$ gives the Weyl anti-invariant needed by the covering
quiver.  The fibre of the fold is precisely the Work2 exchange complex.

Accordingly one ranked packet can store:

1. edge weights, Chern roots, and moment coordinates;
2. graph edges, arrow differences, and exchanges;
3. spanning trees, cotree monomials, and polygon histories;
4. Kirchhoff sum, stable coefficient, and Chow orbit fold;
5. Weyl anti-invariant, metric determinant, and $H_2$ residual;
6. degree integration, history-forgetting quotient, and benchmark ports.

This is the campaign's strongest global-theory evidence.  It is an exact
object-per-dimension totalizer with reconstructible folds, not a chain of
numerical coincidences.  Its decisive guard is **same weighted graph**.  The
softmax Hessian naturally uses a complete graph, whereas the Fano stable trees
use $K_{2,q}$; equal formulas or counts do not construct a cross-graph functor.

### Orchestrated reflective feedback

Theory 156 introduces the requested common feedback loop without modifying
Search V3 itself:

\[
\boxed{
\text{V3 retrieval}
\to\text{guarded recursive saturation}
\to\text{one frozen meta layer}
\to\text{temporary overlay}
\to\text{V3 re-entry}.}
\]

The immutable parent root is queried every round.  Sixteen native seed records
carry all fourteen type axes.  Eighteen registered rules saturate to a fixed
point with depth at most eight and at most 256 facts.  Every conclusion retains
all premise tuples, rule identifiers, guards, residuals, and depths.  Eighteen
two-rule macros are proof-compression views only; none replaces its source
paths.  A meta template sees only the fixed point frozen at the start of its
round, so a new candidate cannot recursively justify itself in the same round.

The first round proposes the tree--metric history totalizer.  Re-entry makes a
Weyl--tree--metric fold candidate visible.  Its re-entry makes an exceptional
Weyl--metric--nearby candidate visible.  The fourth round yields nothing new.
That is a measured local plateau under explicit caps, not mathematical closure.
Semantic candidate identities ignore display and round identifiers, so
rediscovery does not multiply ontology.

Five label-masked holdouts recover the intended metric-tree, covering-Weyl,
Work2, resolved-nearby, and compact-completion records.  Removing the stable
tree or polygon seed blocks the first and all later candidates; removing
Vandermonde blocks the second and third; removing central response blocks only
the third.  A hostile request to infer universal integral Chow equivalence
from finite rational fixtures is rejected by hard authority and quantifier
axes.  External native panels adjudicate the candidates: the first gains an
exact same-graph subcase, the second gains an exact symmetric-to-anti-invariant
polynomial shadow, and the third remains an open comparison request.  The loop
records zero promotions and exposes no promotion method.

This validates an orchestrated feedback loop as an aid to discovery.  It does
not make reflection the source of truth.  Its value is that a speculative path,
its negative controls, and its residuals all become visible to later work,
while rigorous mathematics decides whether any edge changes status.

### Publication, assurance, and lineage consequences

The append-only grammar now has 7,870 productions.  Theory 156 contributes all
187 preceding Work receipts, 48 curated results, 18 recursive rules, 18 macro
views, three candidate traces, 54 hostile separators, and twelve open ports.
The global atlas adds 255 nodes, 278 edges, sixteen higher cells, 340 proof
routes, and fifteen residual signatures, reaching

\[
\begin{array}{c|r}
\text{nodes}&8286\\
\text{edges}&9633\\
\text{higher cells}&4622\\
\text{proof routes}&152368\\
\text{residual signatures}&2160.
\end{array}
\]

All 177,069 records are uniquely indexed by the digest-keyed disposable SQLite
projection, while append-only JSONL and addressed native evidence retain
authority.  The multiscale federation uses 68 zero-copy lazy handles and
publishes every rule, macro, candidate, hostile control, open residual,
feedback round, holdout, ablation, and native client.  Current-root queries see
the new tree unifier, candidate trace, and open comparison chart without an
overlay.

Independent assurance reconstructs 588 checks using only the Python standard
library and no project reads.  It rebuilds the finite affine algebra, nearby
matrices, Hessian cofactors, weighted $K_{2,q}$ identities, exchange boundary
ranks, MacMahon values, feedback dependencies, ablations, and scope stops.
The Lean kernel compiles with warnings as errors and contains 189 theorems,
including forty explicit type separations.  Fifty-four hostile controls keep
categorical, derived, metric, coefficient, graph, Work2, benchmark, and search
authority overreach rejected.  No historical Work was replayed.

The isolated lineages become more useful in different ways:

* **Poly complex** gains a rational Chow quotient, graph-polynomial determinant
  sector, and explicit source/quotient distinction.
* **Factorization** gains cotree reciprocity, stable central extraction, and a
  topological complex of alternative factorizations.
* **ETP** gains typed toric support, multi-arity nearby charts, metric
  operations, and categorical obstruction carriers.
* **Object-per-dimension** gains its clearest six-rank realization: value on
  the base, histories and coherences in fibres, and unresolved $H_2$ one rank
  higher.
* **Fold** gains both a completion-sensitive metric example and a
  history-preserving factorization example.  A fold is now demonstrably more
  than quotienting: its residual can reconstruct what the base forgets.
* **Work2** gains a finite exact multipermutohedral history complex and a
  possible future interface to its native three-cell frontier.
* **EML** gains no new functional-completeness theorem.  It remains a uniform
  analytic DAG refinement whose value, jet, domain, branch, factorization
  history, and recomputation decisions can now be placed in the stronger
  ranked packet.  Testing that folded EML object is a named successor, not a
  retroactive claim.

The three continuing external tracks remain benchmarks rather than trophies.
Classic Hodge gains explicit algebraic point cycles, top-degree integration,
covering anti-invariants, and a cycle-factorization complex, but still lacks a
construction taking an arbitrary rational Hodge class to an algebraic cycle.
Categorical Kähler Conjecture 5.8 gains a moment-Hessian tree determinant,
compact/log wall laboratory, and a sharper categorical obstruction, but still
lacks its all-Hilbert dagger-compatible comparison.  Discrete Lie gains the
$B_q$ full-twist family, Weyl exchange, finite quotient history complexes, and
coefficient seams, but no higher-rank lattice rigidity theorem.

The next frontier should therefore test transport rather than collect more
untyped parallels: construct a lax or relative collision functor on the first
tensor square; lift the resolved chart to a derived sheaf comparison; transport
metric shape while retaining completion; compute below-top and integral Fano
information; seek Work2 three-cells for the measured $H_2$; and run one folded
EML DAG through the tree/history totalizer.  The feedback loop should deepen
only when native adjudication shows that its additional layer improves useful
yield rather than merely increasing candidate volume.

Theory 156 does not finish the global theory.  It establishes a stronger
criterion for one: diverse mathematics becomes globally related when the
same carrier admits exact typed observers, changes of observer have explicit
kernels, folds retain enough residual to reconstruct, and search preserves
all plausible paths without confusing visibility with truth.
'''


ENTRIES = {
    7864: (
        "theory156-full-campaign-assurance.md",
        "Theory 156 full campaign assurance",
        "Works 7669--7863 have unique sequential commits and digest-valid zero-failure receipts. Native, source, independent, formal, hostile, Python, append-only grammar/atlas, cumulative-document, current-root search, and multiscale checks agree while every named global residual remains open.",
    ),
    7865: (
        "theory-156.md",
        "Theory 156 synthesis",
        "Scoped synthesis theorem. " + SYNTHESIS,
    ),
}
SLUGS = {7864: "Theory156-full-campaign-assurance", 7865: "Theory156-synthesis"}
PANEL = ROOT / "theory156-full-assurance-panel.json"
SYNTHESIS_PANEL = ROOT / "theory156-synthesis-panel.json"


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory156/grammar-manifest.json")
    manifest = load("atlas-deltas/theory156/atlas/manifest.json")
    atlas = load("theory156-atlas-integration-panel.json")["atlas"]
    documents = load("theory156-document-integration-panel.json")
    multiscale = load("theory156-multiscale-panel.json")
    feedback = load("theory156-feedback-panel.json")
    source_exact = (
        digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"]
        and all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values())
    )
    return {
        "grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
        "atlas": atlas, "documents": documents, "multiscale": multiscale,
        "feedback": feedback, "source_digests_exact": source_exact,
    }


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory156*.py")) + [
        ROOT / "apoly/atlas_feedback_loop_v1.py", ROOT / "apoly/atlas_search_driver_v3.py",
        ROOT / "apoly/persistent_federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def compute(last):
    return {
        "closure": closure_compute(last), "integration": integration_state(),
        "Python": python_compile(), "historical_work_replays": 0,
        "authority": "native panels plus pinned source, independent reconstruction, formal shadow, receipt chain, current-root storage, and hostile separators",
    }


def common_checks(work, data):
    closure, integration = data["closure"], data["integration"]
    atlas, multiscale, feedback = integration["atlas"], integration["multiscale"], integration["feedback"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "all_prefix_receipts": closure["chain"]["all_exact"],
        "independent588": closure["independent"]["check_count"] == 588 and closure["independent"]["failures"] == 0,
        "read_free": closure["independent_audit"]["clean"],
        "formal189": closure["formal"]["warning_free"] and closure["formal"]["theorem_count"] == 189 and closure["formal"]["scope_count"] == 40,
        "hostile54": closure["hostile"]["count"] == 54 and closure["hostile"]["all_pass"],
        "source_pinned": closure["source"]["digest_exact"] and closure["source"]["both_retained"],
        "gaps_scoped": len(closure["gaps"]["open"]) == 12 and not any(closure["gaps"][x] for x in ("classic_Hodge", "categorical_Kahler_5_8", "discrete_Lie_rigidity", "native_Work2_50")),
        "grammar7870": integration["grammar"]["count"] == 7870,
        "atlas_counts": atlas["global_counts"] == {"nodes": 8286, "edges": 9633, "higher_cells": 4622, "proof_routes": 152368, "residual_signatures": 2160},
        "atlas_prefix": atlas["prefix_exact"], "atlas_source_digests": integration["source_digests_exact"],
        "current_root": len(atlas["current_root"]["queries"]) == 3 and atlas["current_root"]["payloads_copied"] == 0,
        "typed_integrated": all(integration["documents"]["documents"]["typed"].values()),
        "roadmap_integrated": all(integration["documents"]["documents"]["roadmap"].values()),
        "feedback": feedback["loop"]["promotion_count"] == 0 and len(feedback["loop"]["candidates"]) == 3 and feedback["loop"]["fixed"],
        "multiscale": multiscale["recursive_exact"] and multiscale["SQLite_exact"] and multiscale["default_driver"] and multiscale["payloads_copied"] == 0 and multiscale["lazy_handles"] == 68,
        "Python_warning_free": data["Python"]["clean"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def synthesis_checks(data):
    text = " ".join((ROOT / "theory-156.md").read_text().split())
    required = (
        "Claim 156.197", "Scoped synthesis theorem", "four-dimensional",
        "not strong monoidal", "honest half-braiding", "rank two over",
        "$(2,4,2)$", "$(1,2,1)$", "\\operatorname{diag}(p)-pp^{\\mathsf T}",
        "finite length", "infinite cylinder", "12128256", "4678810092768240",
        "743288515164", "291714c394e1201c1f6e363221bf17fca4378e1cc6a41a369ebe1290c07270d4",
        "source inconsistencies", "multipermutohedral", "$H_1$ dimensions",
        "C_G(w)", "q\\,ab(a+b)^{q-1}", "same weighted graph",
        "V3 retrieval", "zero promotions", "7,870 productions", "177,069 records",
        "588 checks", "189 theorems", "forty explicit type separations",
        "Poly complex", "Factorization", "ETP", "Object-per-dimension", "Fold", "Work2", "EML",
        "Classic Hodge", "Conjecture 5.8", "Discrete Lie", "Freeze evidence, not ontology",
    )
    return {**common_checks(7865, data),
            "prefix196": data["closure"]["chain"]["count"] == 196,
            "markers": all(x in text for x in required),
            "synthesis_substantial": len(text) > 18000}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    checks = common_checks(work, data) if work == 7864 else synthesis_checks(data)
    if work == 7864:
        checks["prefix195"] = data["closure"]["chain"]["count"] == 195
    if write:
        (PANEL if work == 7864 else SYNTHESIS_PANEL).write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7864, 7865), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
