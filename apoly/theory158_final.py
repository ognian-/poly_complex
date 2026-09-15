#!/usr/bin/env python3
"""Scoped synthesis, successor frontier, and final closure, Works 8328--8330."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory158_assurance import chain, independent_audit
from theory158_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


SYNTHESIS = r'''

Theory 158 studies what happens when a computational or geometric fold keeps
the visible result but loses how that result was attached.  The campaign
starts from Theory 157's two literal common calculi--the monodromy residual
cone and Schur-style elimination--and tests them against Kähler deformation,
toric Klyachko filtrations, the higher Work2 tower, and branch-sensitive EML.
The result is a compositional theory of typed residuals.  It does not assert
that all residuals are one algebra, or that the three global benchmarks have
been solved.

The campaign covers Works 8101--8330.  The Kähler source archive for
arXiv:2609.14435v1 is pinned by SHA-256

```text
483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b
```

and the toric source archive for arXiv:2609.14315v1 is pinned by

```text
6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e
```

Source theorem statements, native finite reconstructions, heuristic
candidates, independent checks, and formal shadows remain distinct authority
classes.

### The residual cone is natural on its correct category

Let an object be a finite-dimensional vector space with an endomorphism,
$(V,T)$, and let a morphism $S:(V,T)\to(W,U)$ satisfy $ST=US$.  Then

\[
 \mathcal R(V,T)=[V\xrightarrow{T-I}V],\qquad
 \mathcal R(S)=(S,S)
\]

defines a functor to two-term complexes.  The intertwiner equation is exactly
the chain-map square.  This naturalizes the common object that had appeared
as cyclic derived coinvariants, cellular circle cohomology, cut-and-reglue
excision, and a one-variable nearby Koszul model.  The punctured swap client
has homology $(1,1)$; the identity disc has $(2,2)$, so filling a puncture is
not invisible.  Integral multiplication by two becomes zero after tensoring
with $\mathbb F_2$ and exposes a Tor class rather than commuting naïvely with
base change.

For commuting $T_1,T_2$, the construction extends to the ordinary rank-two
Koszul complex.  If they do not commute, the composite is the commutator.  A
two-dimensional fixture gives

\[
 d_1d_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\]

Thus curvature is the exact obstruction to square zero.  Higher-rank
iteration must retain commutators and their coherences rather than regarding
every list of residuals as a complex.

Residuals also compose through exact sequences.  For surjections
$V\xrightarrow f W\xrightarrow g X$,

\[
0\longrightarrow\ker f\longrightarrow\ker(gf)
\longrightarrow\ker g\longrightarrow0.
\]

The tested dimensions are $1+1=2$.  Two explicit sections differ by an
element of $\ker f$, proving that a splitting is not canonical.  Determinant
lines compose canonically and therefore retain a useful multiplicative
shadow without inventing a direct-sum identification.  An operad organizes
interface substitution; a double category organizes carrier maps,
forgetting maps, and naturality squares.  Both descriptions are earned, but
neither supplies a universal untyped residual algebra.

### Elimination needs its reconstruction fibre

For a block matrix with invertible hidden block $D$, the visible operator is

\[
 S=A-BD^{-1}C.
\]

The exact symmetric four-variable fixture gives

\[
S=\begin{pmatrix}57/11&-15/11\\-15/11&52/11\end{pmatrix}.
\]

Eliminating hidden variables in orders $2,3$ and $3,2$ produces the same
visible operator but different pivot histories $(4,11/4)$ and $(3,11/3)$.
Each pivot product is $11$, reconstructing the full determinant $249$; the
hidden stationary solution $(5/11,9/11)$ reconstructs energy $340/11$.
Block elimination repairs a case where both available scalar pivots vanish.
A nonsymmetric analytic Jacobian still admits elimination, but it does not
inherit the graph Laplacian's symmetry or Dirichlet receiver.

The campaign then finds a sharp negative result.  Two source profiles have
identical ordinary conductance $11/6$, hidden determinant $18$, and tree
total $33$, yet their imbalance-graded central coefficients are $16$ and
$17$.  Consequently

\[
\boxed{\text{central extraction does not factor through ordinary Kron reduction}.}
\]

This is not merely an implementation detail.  The source grading is a fibre
over the reduced operator, and any fold that intends to reconstruct stability
must retain it.  The same lesson applies to Klyachko filtration ranks and EML
branch addresses: a scalar or matrix shadow may be exact while still being
insufficient for a later observer.

### Kähler deformation contributes a transport architecture

The source arXiv:2609.14435v1 proves deformation invariance of canonical
nefness for a smooth Kähler morphism over a disc.  Theory 158 does not reprove
the source theorem.  It extracts and finitely tests the proof architecture:

1. parallel transport carries the boundary class and a hard-Lefschetz
   operator across the family;
2. a proper relative Barlet component confines the charged curve family;
3. Kuranishi and contraction bounds retain a transverse response that the
   reduced central germ does not see;
4. semismallness, incidence, and minimality close an ordered inequality cycle
   with $n+\ell\le n$ and $\ell>0$.

This supplies a geometric residual type: motion is killed on one quotient,
but one transverse dimension survives and forces contradiction.  Properness,
reducedness, minimal degree, and the single transverse base direction are not
optional decorations.  The architecture is potentially reusable wherever a
flat operator, proper moduli carrier, transverse response, and closing
dimension cycle can be constructed.  It does not furnish the all-Hilbert
dagger comparison required by categorical Kähler Conjecture 5.8.

### Klyachko filtrations make support and fibres separately visible

For a smooth complete toric threefold, a lattice weight $u$ is addressed by
the active rays satisfying $\langle u,v_\rho\rangle=-1$.  If their span has
rank $i(u)$, the local exterior factor is

\[
q^{i(u)}(1+q)^{3-i(u)}.
\]

Exact enumeration on $\mathbb P^3$ gives active-rank strata
$(1,12,18,4)$ and polyvector dimensions $(1,15,45,35)$.  Star-subdividing
the positive octant gives the point blow-up, with strata $(1,9,15,6)$ and
dimensions $(1,12,36,31)$.  Exterior bases independently realize every
predicted filtration intersection.  Wedge products close at summed weight,
and all degree-one Laurent-torus brackets land in the predicted vector-field
spaces.

The blow-up residual is more informative than a dimension difference:

\[
(0,3,9,4)=\underbrace{(0,0,3,4)}_{\text{four deleted weights}}
+\underbrace{(0,3,6,0)}_{\text{six filtration-rank shifts}}.
\]

The new fan changes both the support of the character and the coefficient
fibre on surviving weights.  The weightwise Klyachko inclusion makes this a
finite mapping-cone/cokernel theorem, independently adjudicated after search
proposed it.  This is also a concrete many-ary ETP operation: global sections
are intersections of all addressed ray filtrations.  Exterior degree is a
genuine object-per-dimension rank, with a controlled skip below $i(u)$ and
rank laws $k+\ell$ for wedge and $k+\ell-1$ for Schouten.  General fans,
higher cohomology, and the full higher Schouten/HKR comparison remain open.

### Work2 reaches Chow through response, not through bare value

The active-block face towers at $q=5$ and $q=7$ admit integral signed
boundaries with $\partial^2=0$.  A rank-$d$ face is labelled by the greatest
common monomial factor of its stable-tree vertices and lands in reversed
Chow degree $q-1-d$.  Degree by degree these labels span the complete tested
Hilbert profiles

\[
(1,6,16,6,1),\qquad(1,8,29,64,29,8,1).
\]

They do not form a chain map through bare Chow.  The residual dimensions are
$(0,0,4,4,0)$ and $(0,0,6,26,34,6,0)$.  At $q=5$, a four-term combination
of rank-two faces has zero Chow label and nonzero attachment response

\[
(-2,2,0,0,0,0).
\]

This witness rules out any differential determined by the bare image alone.

For a graded observer $\phi:C\to V$, define instead

\[
J_d(C,\phi)=\operatorname{im}(\phi_d,\phi_{d-1}\partial),
\qquad D(v,r)=(r,0).
\]

This is the smallest linear quotient retaining both value and first
attachment response.  It is a complex because $D^2=0$, and it is functorial
for chain maps with commuting observer squares.  The two finite clients have

\[
\begin{array}{c|c|c}
q&\dim J_\bullet&H_\bullet(J)\\\hline
5&(1,6,20,10,1)&(1,0,6,1,0)\\
7&(1,8,35,90,63,14,1)&(1,0,1,21,14,7,0).
\end{array}
\]

The simultaneous value-response kernel is a subcomplex, giving a short exact
sequence $0\to K\to C\to J\to0$.  Because the full active-block complexes
are acyclic in positive degree, the long exact sequence yields the forgotten
kernel profiles $(0,6,1,0,0)$ and $(0,1,21,14,7,0,0)$.  Search made this
relationship visible; an independent mathematical argument promoted it.
These classes locate missing presentation relations and syzygies.  They are
not yet higher-Chow cycles, and they do not solve the native Work2 composite
tail.

### Branch-sheaf EML is an analytic kernel-composition client

Two slit charts cover $\mathbb C^\times$.  Their logarithms agree on the
upper overlap and differ by $2\pi i$ on the lower overlap.  If one shared
input has three logarithmic consumer ports, the local branch fibre is a
$\mathbb Z^3$ torsor and base monodromy acts by the diagonal vector
$(1,1,1)$.  The quotient retains a rank-two relative branch lattice.

For the nested shared-input EML chain

\[
a_0=1,\qquad a_j=E(a_{j-1},y),\quad j=1,2,3,
\]

all 54 bounded chart/branch sections glue in value, first response, and second
response.  The scalar output depends only on the last sheet: the first two
deck shifts are annihilated by intervening exponentials.  One final
exponential kills the last sheet as well.  Every positive-order derivative
is blind to locally constant deck shifts.  Thus history-to-visible-to-global
has kernel ranks

\[
2+1=3.
\]

The last-port address gives a splitting, but after forgetting consumer
addresses there is no distinguished permutation-invariant section.  The
compatible local sections form an ETP equalizer.  The same addressed DAG,
its unfolded tree, and direct propagation agree through the Hessian at five
inputs.  This strengthens EML as a branch-aware analytic representation and
fold as a lossless local compression, while showing precisely why finite jets
alone cannot recover branch history.

### One response pattern, five residual coefficient types

The campaign distinguishes five literal residual kinds:

* kernel extensions of modules or lattices;
* boundary-response relifts in graded chain complexes;
* support plus coefficient-fibre changes in toric characters;
* determinant-line reconstruction under elimination;
* transverse excess in a proper geometric family.

They share the pattern

\[
\text{carrier}\xrightarrow{\text{observer}}\text{visible value},
\qquad
\text{forgotten fibre}\rightsquigarrow\text{response/reconstruction},
\]

but their coefficients, variance, and receivers are not interchangeable.
At nonlinear EML constraints the internal Jacobian is unit lower triangular.
It solves first response directly; at second order the same matrix solves a
new right-hand side containing the constraint Hessian.  Curvature therefore
enters as retained forcing, not as a new elimination topology.

At the toric fixed point, evaluation
$\mathfrak{sl}_4\to T_{[1:0:0:0]}\mathbb P^3$ has rank three and a
twelve-dimensional parabolic kernel, exactly matching
$0\to H^0(T_{\operatorname{Bl}_p\mathbb P^3})\to H^0(T_{\mathbb P^3})
\to T_p\mathbb P^3\to0$.  The higher polyvector losses $(3,9,4)$ are not
$(3,3,1)$, so this exact degree-one response cannot replace the Klyachko
support--fibre calculation.  In the algebraic-cycle sector,
$\mathbb P^3$ and its point blow-up have even Betti profiles $(1,1,1,1)$
and $(1,2,2,1)$; for $L=H-E/2$, $L^3=7/8$, hard Lefschetz has full rank,
and the primitive class $H-4E$ has signed value $7$.

### Reflection discovers candidates but does not legislate truth

The bounded run begins with 26 native carriers and horns, uses 30 guarded
rules, three meta layers, depth at most twelve, and finite caps on facts,
macros, and candidates.  It produces 16 temporary candidates and 27
lossless proof-compression views.  Three masked holdouts recover response,
toric, and EML carriers; four causal ablations change the expected candidate
sets.  The first round fills all three layers, a delayed third-layer wave
appears after candidate re-entry, and the third round reaches a fixed plateau
without contacting a cap.  No candidate is automatically promoted.

Independent adjudication proves two finite candidates: the toric weightwise
mapping-cone cokernel and the Work2 forgotten-kernel homology shift.  A
Kähler transverse-response analogy stays guarded, branch-to-Hodge remains an
open comparison, the SL4 parabolic remains a finite discrete-Lie port, and a
same-rank proposal is rejected for lack of a map.  This is successful
reflectivity: it focuses rigorous work on plausible missing edges and also
preserves exact reasons not to draw them.

The append-only grammar contains 8,728 productions.  The current global atlas
contains 8,851 nodes, 10,213 edges, 4,661 higher cells, 153,206 proof routes,
and 2,316 residual signatures.  Its persistent index exposes all 179,247
records to current-root search without copying semantic payloads.  The theory
is independently reconstructed by 663 read-free checks and shadowed by 155
warning-free Lean theorems, including 32 explicit scope separators.

The resulting typed unit is

\[
\boxed{(
\text{carrier and addressed interface},
\text{observer and response},
\text{operation, grading, and coefficient fibre},
\text{domain/branch/stratum/metric},
\text{forgetting and reconstruction},
\text{composable residual exact sequence},
\text{proof forest, separator, and authority}
).}
\]

Poly supplies exact value and graded coefficient shadows; factorization
supplies reconstruction factors and determinant lines; ETP supplies
many-ary intersections and sheaf equalizers; EML supplies a uniform analytic
DAG with branch and jet fibres; fold supplies controlled quotient and relift;
object-per-dimension supplies the attachment ranks; Work2 supplies a full
oriented incidence resolution.  Their unification is stronger because each
lineage now inherits the others' observers without losing its native
receiver.

Classic Hodge remains open at the arbitrary rational-class-to-algebraic-cycle
pass.  Categorical Kähler Conjecture 5.8 remains open at the global
all-Hilbert dagger-compatible linking comparison.  Higher-rank discrete-Lie
rigidity remains open at an actual lattice invariant.  General toric derived
polyvectors, higher-Chow realization, EML equational completeness, a global
response sheaf, and native Work2 composite fillers are likewise successor
ports.  Theory 158 makes those gaps composable and searchable; it does not
erase them.

> **Freeze evidence, not ontology.**
'''


FRONTIER = r'''

Theory 158 makes the next frontier unusually concrete.  The successor should
not add another broad family of analogous residuals.  It should force the new
observer--response calculus to compose in three exact laboratories, then use
their failures to decide which broader line deserves expansion.

### A. Three-stage residual composition

Construct a finite diagram

\[
C\xrightarrow{F}D\xrightarrow{G}E\xrightarrow{H}Q
\]

with declared observers at every stage.  Compute the response image for each
map, the response of each composite, and the connecting maps among their
kernels and cokernels.  Compare the two parenthesizations of the three-stage
composition.  The desired positive result is an explicit natural comparison
two-cell; the desired negative result is the first nonzero associator or
extension class.  Determinant lines should be tracked in parallel as the
multiplicative shadow.  This is the smallest decisive test of the proposed
residual bicategory.

### B. Work2 presentation-syzygy lift

Start with the q=5 four-term witness whose Chow value is zero and whose
boundary response is $(-2,2,0,0,0,0)$.  Build an explicit presentation
complex for the finite Chow quotient rather than reducing directly to its
normal-form vector space.  Lift the common-factor observer into that complex,
compute the mapping cone, and determine whether the six-dimensional and
one-dimensional response homology classes become presentation boundaries or
genuine second syzygies.  Only then attempt a Bloch/higher-Chow or regulator
representative for the first surviving class.  q=7 is a validation target,
not the first search space.

This experiment simultaneously tests poly, factorization, Work2,
object-per-dimension, and classic Hodge.  A chain-level cycle map with a
commuting period square would be a real benchmark advance; another rank match
would not.

### C. Composable toric modifications

Choose a second smooth star subdivision following the point blow-up.  Compute
the anticanonical supports, every active-ray rank, Klyachko character, and the
two support--fibre residual packets for both steps and their composite.  Ask
whether the composite cokernel is an extension of the two stepwise cokernels,
whether the deleted-weight and filtration-shift decomposition is additive,
and whether the three mapping cones fit an octahedral diagram.  Include a
blow-down direction to test variance.  Extend the bracket audit by one higher
Schouten degree if the coefficient spaces remain small.

This is the best immediate test of whether residual composition survives a
genuinely geometric sequence rather than only linear surjections.

### D. Singular branch descent as the orthogonal probe

Build one three-chart cover around an algebraic branch point, with a declared
discriminant stratum and at least two shared logarithmic or root consumers.
Compute Čech compatibility of value, branch torsor, first and second jets,
and cotrace.  Then compare the deck-module cone with the portwise kernel
sequence.  The goal is not EML equational completeness; it is a first
singular-domain sheaf client in which branch collision can create or destroy
a response class.

### E. Benchmark adapters

Run the three long-term benchmarks as adversarial receivers of the new
constructions:

* Classic Hodge receives only a chain-level higher-Chow/regulator map and its
  period comparison.
* Categorical Kähler receives the four-part transport checklist--functorial
  operator, proper moduli carrier, transverse response, closing exactness or
  inequality--and remains open until an all-Hilbert dagger comparison exists.
* Discrete-Lie receives the SL4 parabolic response as a local coefficient on
  an actual higher-rank lattice/building quotient; compute cohomology or a
  spectral boundary response rather than another finite Lie dimension.

### F. Reflective experiment

Publish the new maps and failed squares as typed grammar productions, then
run the same bounded three-layer engine with three masked targets: the
three-stage comparison, the toric composite cone, and the q=5 syzygy class.
Add a homological sieve only over explicit chain matrices.  Retain all proof
forests and negative controls, compare against response/toric/branch
ablations, and allow no automatic promotion.  The question is whether the
new diagrams create a fresh delayed wave after Theory 158's plateau.

The campaign should stop if none of the three primary laboratories constructs
a comparison map or a sharper obstruction; that result would redirect effort
toward a richer coefficient or derived receiver.  It should deepen whichever
laboratory first yields a composable exact sequence.  In either case, the
evidence is frozen and the ontology remains open.

> **Freeze evidence, not ontology.**
'''


ENTRIES = {
    8328: (
        "theory-158.md", "Theory 158 -- composable residuals and response geometry",
        "Scoped synthesis theorem. " + SYNTHESIS,
    ),
    8329: (
        "theory158-successor-frontier.md", "Theory 158 successor frontier",
        "The immediate successor combines a three-stage residual-coherence test, q=5 Chow-presentation syzygy lift, composable toric star subdivisions, singular branch descent, three adversarial benchmark adapters, and bounded reflection over the constructed maps." + FRONTIER,
    ),
    8330: (
        "theory158-closure-theorem.md", "Theory 158 closure theorem",
        "All 229 preceding campaign receipts, nine native phase panels, two pinned sources, 663 independent checks, 155 warning-free formal shadows, eighty-nine hostile controls, the 8,728-production grammar, 179,247-record persistent atlas, cumulative documents, bounded proof forest, and explicit successor ports agree. The scoped theorem is observer--response composition with typed residual coefficients; every global benchmark remains open.",
    ),
}
SLUGS = {8328: "Theory158-synthesis", 8329: "Theory158-successor-frontier",
         8330: "Theory158-closure-theorem"}
PANELS = {8328: ROOT / "theory158-synthesis-panel.json",
          8329: ROOT / "theory158-successor-frontier-panel.json",
          8330: ROOT / "theory158-closure-panel.json"}
SOURCE_PINS = (
    (ASSIST / "sources/arxiv/2609.14435v1/source.tar",
     "483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b"),
    (ASSIST / "sources/arxiv/2609.14315v1/source.tar",
     "6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e"),
)


def load(path):
    return json.loads((ROOT / path).read_text())


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory158*.py")) + [
        ROOT / "apoly/atlas_feedback_loop_v2.py", ROOT / "apoly/atlas_search_driver_v3.py",
        ROOT / "apoly/persistent_federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"files": len(files), "returncode": run.returncode, "stdout": run.stdout,
            "stderr": run.stderr, "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def integration_state():
    grammar = load("atlas-deltas/theory158/grammar-manifest.json")
    manifest = load("atlas-deltas/theory158/atlas/manifest.json")
    atlas = load("theory158-atlas-integration-panel.json")["atlas"]
    documents = load("theory158-document-integration-panel.json")["documents"]
    source_exact = (digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"] and
                    all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                        for x in manifest["deltas"].values()))
    return {"grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
            "atlas": atlas, "documents": documents, "source_digests_exact": source_exact}


def gaps():
    return {
        "closed": [
            "natural fixed-endomorphism residual-cone functor",
            "rank-two commuting Koszul and explicit curvature obstruction",
            "kernel-composition exact sequence and determinant shadow",
            "nested exact Schur reconstruction with pivot histories",
            "sharp no-factorization of central grading through ordinary Kron",
            "canonical-nefness four-part transport architecture",
            "finite P3 and point-blowup Klyachko polyvector reconstruction",
            "star-subdivision support--fibre residual split",
            "integral q5 and q7 active-block boundaries",
            "degreewise Work2-to-Chow span and bare-descent no-go",
            "minimal observer-response chain relift",
            "forgotten-kernel homology shift",
            "two-chart port-addressed branch-sheaf EML through second jets",
            "finite SL4 parabolic and toric Hodge interaction clients",
            "bounded three-layer search with two independent adjudications",
        ],
        "open": [
            "universal typed residual bicategory coherence",
            "higher curved Koszul coherence",
            "graded Schur functor and commutation criterion",
            "Chow presentation-syzygy resolution",
            "higher-Chow geometric cycle map",
            "native Work2 composite fillers",
            "arbitrary smooth fan Klyachko transport",
            "derived polyvector and HKR comparison",
            "composable toric modification octahedron",
            "singular-domain branch sheaf",
            "EML equational completeness",
            "global observer-response sheaf",
            "classic Hodge arbitrary cycle pass",
            "categorical Kähler all-Hilbert dagger comparison",
            "higher-rank discrete-lattice rigidity invariant",
            "self-certifying reflective theory",
        ],
        "classic_Hodge": False, "categorical_Kahler_5_8": False,
        "discrete_Lie_rigidity": False,
    }


def compute(last):
    assurance = load("theory158-assurance-panel.json")
    reflection = load("theory158-reflection-panel.json")
    integration = integration_state()
    sources = [{"path": str(path), "sha256": sha256(path), "expected": expected,
                "exact": path.exists() and sha256(path) == expected}
               for path, expected in SOURCE_PINS]
    return {
        "chain": chain(last), "independent": load("theory158-independent-reconstruction.json"),
        "independent_audit": independent_audit(), "formal": load("theory158-formal-panel.json"),
        "hostile": {"count": assurance["hostile_count"], "all_pass": assurance["all_hostile_pass"]},
        "sources": sources, "reflection": {
            "candidates": len(reflection["loop"]["candidates"]),
            "macros": len(reflection["loop"]["macros"]),
            "rounds": len(reflection["loop"]["rounds"]),
            "promotions": reflection["loop"]["promotion_count"],
            "caps": reflection["cap_contact"], "adjudications": reflection["adjudication"],
        },
        "integration": integration, "Python": python_compile(), "gaps": gaps(),
        "historical_work_replays": 0,
        "authority": "native panels, pinned sources, independent reconstruction, formal shadow, sequential receipt chain, and external mathematical adjudication",
    }


def common_checks(work, data):
    atlas = data["integration"]["atlas"]
    documents = data["integration"]["documents"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "prefix_exact": data["chain"]["all_exact"],
        "independent663": data["independent"]["check_count"] == 663
                           and not data["independent"]["failures"]
                           and data["independent_audit"]["clean"],
        "formal155": data["formal"]["warning_free"] and data["formal"]["theorem_count"] == 155
                     and data["formal"]["scope_count"] == 32,
        "hostile89": data["hostile"] == {"count": 89, "all_pass": True},
        "sources_pinned": len(data["sources"]) == 2 and all(x["exact"] for x in data["sources"]),
        "grammar8728": data["integration"]["grammar"]["count"] == 8728,
        "atlas_counts": atlas["global_counts"] == {"nodes": 8851, "edges": 10213,
            "higher_cells": 4661, "proof_routes": 153206, "residual_signatures": 2316},
        "atlas_exact": atlas["prefix_exact"] and data["integration"]["source_digests_exact"],
        "persistent_current_root": atlas["lazy"]["indexed_records"] == 179247
                                   and atlas["lazy"]["semantic_payloads_copied"] == 0
                                   and atlas["current_root"]["payloads_copied"] == 0,
        "documents": all(all(v for k, v in documents[name].items() if k != "digest")
                         for name in ("typed", "roadmap")),
        "reflection": data["reflection"]["candidates"] == 16
                      and data["reflection"]["macros"] == 27
                      and data["reflection"]["rounds"] == 3
                      and data["reflection"]["promotions"] == 0
                      and not any(data["reflection"]["caps"].values()),
        "gaps_open": len(data["gaps"]["closed"]) == 15 and len(data["gaps"]["open"]) == 16
                     and not data["gaps"]["classic_Hodge"]
                     and not data["gaps"]["categorical_Kahler_5_8"]
                     and not data["gaps"]["discrete_Lie_rigidity"],
        "Python_warning_free": data["Python"]["clean"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def synthesis_checks(data):
    text = " ".join((ROOT / "theory-158.md").read_text().split())
    required = (
        "Claim 158.228", "Scoped synthesis theorem", "finite-dimensional vector space with an endomorphism",
        "commutator", "splitting is not canonical", "$(4,11/4)$", "$16$ and $17$",
        "arXiv:2609.14435v1", "relative Barlet", "arXiv:2609.14315v1",
        "(0,3,9,4)", "many-ary ETP", "(-2,2,0,0,0,0)",
        "J_d(C,\\phi)", "forgotten kernel", "$\\mathbb Z^3$ torsor", "54 bounded chart",
        "five literal residual kinds", "$\\mathfrak{sl}_4", "16 temporary candidates",
        "two finite candidates", "8,728 productions", "179,247", "663 read-free checks",
        "155 warning-free Lean", "Poly supplies", "factorization", "EML supplies",
        "object-per-dimension", "Work2 supplies", "Classic Hodge", "Conjecture 5.8",
        "Higher-rank discrete-Lie", "Freeze evidence, not ontology",
    )
    return {**common_checks(8328, data), "prefix227": data["chain"]["count"] == 227,
            "markers": all(x in text for x in required), "substantial": len(text) > 14000}


def frontier_checks(data):
    text = " ".join((ROOT / "theory158-successor-frontier.md").read_text().split())
    required = (
        "Claim 158.229", "Three-stage residual composition", "two parenthesizations",
        "Work2 presentation-syzygy lift", "$(-2,2,0,0,0,0)$", "mapping cone",
        "Composable toric modifications", "second smooth star subdivision", "octahedral",
        "Singular branch descent", "three-chart cover", "Benchmark adapters",
        "Classic Hodge", "Categorical Kähler", "Discrete-Lie", "Reflective experiment",
        "homological sieve", "no automatic promotion", "Freeze evidence, not ontology",
    )
    return {**common_checks(8329, data), "prefix228": data["chain"]["count"] == 228,
            "markers": all(x in text for x in required), "substantial": len(text) > 4500}


def closure_checks(data):
    text = " ".join((ROOT / "theory158-closure-theorem.md").read_text().split())
    return {**common_checks(8330, data), "prefix229": data["chain"]["count"] == 229,
            "closure_markers": all(x in text for x in ("Claim 158.230", "663 independent checks",
                "155 warning-free formal shadows", "8,728-production grammar",
                "179,247-record persistent atlas", "every global benchmark remains open"))}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    checks = synthesis_checks(data) if work == 8328 else frontier_checks(data) if work == 8329 else closure_checks(data)
    if write:
        PANELS[work].write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8328, 8329, 8330), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
