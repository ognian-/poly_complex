#!/usr/bin/env python3
"""Full assurance and scoped synthesis, Works 7667--7668."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory155_assurance import compute as assurance_compute
from theory155_common import ROOT, emit, materialize, phase_common


SYNTHESIS = r'''
Theory 155 fills the lower categorical wall horn left by Theory 154 and
isolates the remaining strong question at exactly the missing categorical
structure.  The filler is not one accidental equality.  It is a commuting
package of a proper parity object, a proper three-point degeneration, a
projective affine receiver, an exact finite category equivalence, a global
logarithmic metric laboratory, and a guarded topological weight quotient.
The package is retained as a relative fold rather than flattened into one
undifferentiated ontology.

The modular object starts from the finite flat map

\[
\pi:\mathbb C_z\longrightarrow\mathbb C_t,\qquad t=z^2.
\]

It is proper of degree two and is even for the open/closed collision
stratification.  By the source-pinned proper-even parity theorem,
$\pi_*\underline{\mathbb F}_2$ is an honest parity complex.  On the open
stratum its monodromy is the regular $\mathbb F_2[C_2]$ module.  If $S$
interchanges the sheets and $N=S+I$, then

\[
\operatorname{rank}N=1,\qquad N^2=0,\qquad
\operatorname{im}N=\ker N.
\]

The resulting sequence

\[
0\longrightarrow\mathbf1\longrightarrow\mathbb F_2[C_2]
\longrightarrow\mathbf1\longrightarrow0
\]

is nonsplit.  Direct enumeration gives only the idempotents zero and one in
the regular endomorphism algebra and distinguishes the zero and unit
extension classes.  The object is therefore indecomposable before $K_0$,
where split and nonsplit versions both have class $2[\mathbf1]$.  This closes
the lower modular face while explaining why decategorification was
insufficient.  It does not construct a modular Soergel realization: the
naive rank-one reflection formula degenerates because $-\alpha=\alpha$ and
the Cartan entry two vanishes in characteristic two.

The proper three-point carrier is the universal monic cubic

\[
p(z)=z^3+az^2+bz+c.
\]

Its root space is free of rank three over the coefficient base, hence finite
flat and proper.  On the ordered-root chart the usual cubic discriminant is
exactly the squared Vandermonde product.  The generic root module has $S_3$
monodromy.  Each smooth pair diagonal has an active $u^2=t$ slice plus one
inert sheet, so the pair can/variation diagrams from Theory 154 occur on all
three walls.  Their specializations commute on overlaps, and the two
adjacent variation vectors span the rank-two triple vanishing plane.

The adjacent canonical and variation maps produce the negative matrix

\[
B=\begin{pmatrix}-2&1\\1&-2\end{pmatrix},
\qquad \det B=3.
\]

After reduction modulo two the self-pairings vanish but the cross-pairings
survive:

\[
B_{\mathbb F_2}=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

It still has rank two.  Thus the modular theory is strengthened by the
interaction of adjacent walls precisely where either isolated self-pairing
looks degenerate.  The three-sheet permutation module decomposes as the
constant line plus a simple augmentation plane $U$, and restricting $U$ to
either adjacent $C_2$ recovers the nonsplit regular collision module.  The
full twist is invisible in the $S_3$ permutation shadow.  Finite $H^0$ base
change is literal for this cover, while ordered normalization changes pair
and triple special ranks from two and one to three.  These facts fill the
proper three-point finite-stalk face; they do not supply a general derived,
mixed, or multi-parameter nearby-cycle theorem.

For the affine face, let $A_K$ be the rank-one Bernstein affine Hecke
algebra over the generic coefficient field.  The additive Karoubi category

\[
\operatorname{Proj}(A_K)
\]

is an actual categorical receiver.  Its regular object is a generator with
endomorphism algebra $A_K^{\mathrm{op}}$; right multiplication retains the
Bernstein $X,T$ action, and the invariant Laurent center acts naturally.
Where $q+1$ is invertible, the two rank-one projectors obtained from
$e_+=(T+1)/(q+1)$ and its complement split the regular projective.  Induction
from the finite Hecke algebra carries the finite spherical projective to
$A_Ke_+$.

At $q=1$ over $\mathbb F_2$, the spherical denominator vanishes and $T+1$
becomes a square-zero radical.  More strongly, the assignment

\[
H_1(\mathbb F_2)\longrightarrow\mathbb F_2[C_2],\qquad T\longmapsto g
\]

is an algebra isomorphism.  All sixteen products in the four-element
algebras agree in the bases $1,T$ and $1,g$.  Hence their finite module
categories are literally equivalent, and the specialized regular Hecke
projective is carried to the regular collision local system before $K_0$.
This is the sharpest bridge in the campaign.  Its collision interpretation
applies to local systems whose monodromy factors through $C_2$.  It does not
identify $\operatorname{Proj}(A_K)$ with the monoidal affine diagrammatic
Hecke category, nor does a central natural action automatically supply a
half-braiding.

The metric face uses the ordered three-point configuration complement.  In
relative coordinates its collision arrangement is
$a=0$, $b=0$, and $a+b=0$.  Blowing up their common origin yields an
exceptional $\mathbb P^1$ meeting the three strict transforms at
$0,-1,\infty$, an SNC star.  On the finite configuration space,

\[
g=\sum_{i<j}|d\log(x_i-x_j)|^2+\sum_i|dx_i|^2
\]

is an $S_3$-invariant Kähler metric.  Its relative Gram determinant is a
positive sum of three reciprocal squared products; 56 exact samples verify
the formula and 1,620 exact permutation samples verify descent.  The
logarithmic term puts every collision wall at infinite distance, while the
Euclidean term prevents finite-length escape at infinity.

Writing $b=qa$ separates common scale from shape.  The logarithmic radial
coefficient is three, the number of pair divisors.  Eliminating the scale
direction gives the positive Schur form

\[
g_{\mathrm{shape}}
=\frac23(A^2-AB+B^2),\qquad A=1/q,\quad B=1/(1+q),
\]

on the pair of pants $\mathbb P^1\setminus\{0,-1,\infty\}$.  At $q=1$ its
coefficient is $1/2$.  The nested relative fold stores the radial
coefficient, connection, Schur residual, phases, and incidence, and these
reconstruct the full scale--shape block.  For $n$ ordered points the same
calculation gives radial norm $\binom n2$, so a metric residue reads the
number of pair-incidence walls.  This is a global metric on the finite
configuration laboratory, not a theorem about every compact stratified
Kähler space.

The braid topology restores information missing from root permutation.
Abelianization sends each positive $B_3$ half-twist to one.  Choosing the
positive braid orientation and normalizing the affine $A_1$ translation to
length two gives the unique guarded homomorphism

\[
\omega(\beta)=2\,\operatorname{expn}(\beta)\in2\mathbb Z.
\]

Thus a meridian simultaneously controls modular sheet parity and affine
translation.  The full twist has trivial root permutation, exponent six,
and affine weight twelve.  The nontrivial braid
$\sigma_1\sigma_2^{-1}$ has exponent zero, so $\omega$ remains a quotient,
not an equivalence.  This exact diagram is useful for the discrete-Lie
benchmark but is not a higher-rank rigidity theorem.

The five mathematical faces totalize into the 48-field
**CategoricalWallTotalizer**.  At the lower receivers the horn is filled and
its comparison maps commute.  The strong horn has exactly one absent face:
a monoidal functor comparing the affine diagrammatic generator, its
categorical center, and the collision parity/factorization object.  The
campaign therefore advances from an ill-specified categorical analogy to a
precise construction problem.  A future obstruction or non-fillability
theorem would be as informative as a filler.

Search V3 supports this geometry without becoming proof authority.  A
digest-keyed disposable SQLite projection stores types, tokens, incidence,
and content-addressed pointers, while canonical base and append-only JSONL
remain semantic authority.  Reopening the 176,165-record Theory 155 atlas is
more than 170 times faster than its retained cold build on the measured
machine, with zero semantic-payload copies.  Informative chart selection can
choose scale, receiver, stratum, level, and metric.  Horns are scheduled
first.  One-axis adapters and registered commuting squares permit controlled
relaxation; three-axis relaxation requires a registered cube, and four-axis
relaxation is rejected.  Authority and quantifier remain hard.  Masked
modular and metric holdouts pass, two complete runs are deterministic, and
the published no-overlay root finds the lower filler and the one-face strong
residual.  The driver has no promotion method.

The append-only grammar now has 7,530 productions.  The global atlas has
8,031 nodes, 9,355 edges, 4,606 higher cells, 152,028 proof routes, and
2,145 residual signatures.  Its 176,165 records are uniquely addressable.
The multiscale federation exposes 32 lazy handles, all fourteen type axes,
eight adapters, nine squares, one cube, all positive and negative routes,
seven open residuals, and the exact category bridge.  Independent assurance
adds 266 read-free standard-library checks and 160 warning-free Lean
theorems, including 40 explicit scope stops.  Sixty hostile controls and six
content-pinned primary sources agree with the native clients.

Unification increases the isolated power of each lineage.  Poly and
factorization turn discriminants into a stratified proper family and make
cross-wall pairing visible.  Object-per-dimension distinguishes stalk,
extension, projective, metric, and coherence degrees instead of forcing
them into one value.  ETP supplies the mixed-arity relational carrier and
typed adapter interfaces.  EML remains available as a uniform analytic
refinement within a fibre, but the campaign shows why it cannot replace
parity, nearby, metric, or categorical structure.  Fold becomes an exact
reconstruction and loss ledger: it retains the modular extension before
$K_0$, the radial/shape metric decomposition, and the permutation/winding
separator.  The older topological line supplies covering, braid, boundary,
and central data that the polynomial receiver alone cannot see.

The three external benchmark tracks receive genuine new machinery but no
promotion.  Classic Hodge gains proper degeneration, a nondegenerate
modular vanishing form, and logarithmic boundary geometry, but still lacks a
map from a rational Hodge class to an algebraic cycle.  Categorical Kähler
Conjecture 5.8 gains an exact projective/metric wall laboratory, but still
lacks its all-Hilbert dagger-compatible comparison.  Discrete Lie gains a
joint $B_3\to S_3$ and $B_3\to2\mathbb Z$ client, but no higher-rank lattice
or rigidity theorem.  These remain searchable typed residuals and define
the next campaign's coordinates.
'''


ENTRIES = {
    7667: ("theory155-full-campaign-assurance.md", "Theory 155 full campaign assurance", "Works 7503--7666 have unique sequential commits and digest-valid zero-failure receipts. Independent, formal, hostile, source, Python, search, append-only grammar/atlas, cumulative-document, current-root, and multiscale checks agree."),
    7668: ("theory-155.md", "Theory 155 synthesis", "Scoped synthesis theorem. " + SYNTHESIS),
}
SLUGS = {7667: "Theory155-full-campaign-assurance", 7668: "Theory155-synthesis"}
PANEL = ROOT / "theory155-full-assurance-panel.json"
SYNTHESIS_PANEL = ROOT / "theory155-synthesis-panel.json"


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory155/grammar-manifest.json")
    manifest = load("atlas-deltas/theory155/atlas/manifest.json")
    atlas = load("theory155-atlas-integration-panel.json")["atlas"]
    documents = load("theory155-document-integration-panel.json")
    multiscale = load("theory155-multiscale-panel.json")
    search = load("theory155-search-panel.json")
    source_exact = (
        digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"]
        and all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                for x in manifest["deltas"].values())
    )
    return {
        "grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
        "atlas": atlas, "documents": documents, "multiscale": multiscale,
        "search": {"acceptance": search["acceptance"], "driver": search["run"]["driver"]},
        "source_digests_exact": source_exact,
    }


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory155*.py")) + [
        ROOT / "apoly/atlas_search_driver_v2.py",
        ROOT / "apoly/atlas_search_driver_v3.py",
        ROOT / "apoly/persistent_federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def compute(last):
    return {
        "assurance": assurance_compute(last), "integration": integration_state(),
        "Python": python_compile(), "historical_work_replays": 0,
        "authority": "native panels plus independent, formal, source, receipt, current-root, storage, and document assurance",
    }


def common_checks(work, data):
    assurance = data["assurance"]
    integration = data["integration"]
    atlas = integration["atlas"]
    multiscale = integration["multiscale"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "all_prefix_receipts": assurance["chain"]["all_exact"],
        "independent266": assurance["independent"]["check_count"] == 266 and assurance["independent"]["failures"] == 0,
        "read_free": assurance["independent_audit"]["clean"],
        "formal160": assurance["formal"]["warning_free"] and assurance["formal"]["theorem_count"] == 160 and assurance["formal"]["scope_count"] == 40,
        "hostile60": assurance["hostile"]["total"] == 60 and assurance["hostile"]["all_valid"],
        "sources6": len(assurance["sources"]) == 6 and all(x["digest_exact"] for x in assurance["sources"]),
        "gaps_scoped": assurance["gaps"]["lower_horn"] == "filled-and-commuting"
                       and assurance["gaps"]["strong_horn"] == "one-face-open"
                       and not assurance["gaps"]["classic_Hodge"],
        "grammar7530": integration["grammar"]["count"] == 7530,
        "atlas_counts": atlas["global_counts"] == {
            "nodes": 8031, "edges": 9355, "higher_cells": 4606,
            "proof_routes": 152028, "residual_signatures": 2145,
        },
        "atlas_prefix": atlas["prefix_exact"],
        "atlas_source_digests": integration["source_digests_exact"],
        "current_root": atlas["multi_input_complete"] and atlas["lower_horn_complete"]
                        and atlas["strong_horn_one_missing"]
                        and atlas["current_root"]["payloads_copied"] == 0,
        "typed_integrated": all(integration["documents"]["documents"]["typed"].values()),
        "roadmap_integrated": all(integration["documents"]["documents"]["roadmap"].values()),
        "driver_v3": integration["search"]["driver"] == "common-atlas-search/v3"
                     and all(integration["search"]["acceptance"].values()),
        "multiscale": multiscale["recursive_exact"] and multiscale["SQLite_exact"]
                      and multiscale["default_driver"] and multiscale["payloads_copied"] == 0
                      and multiscale["category_bridges"] == 1,
        "Python_warning_free": data["Python"]["clean"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def synthesis_checks(data):
    text = " ".join((ROOT / "theory-155.md").read_text().split())
    required = (
        "Claim 155.166", "Scoped synthesis theorem", "proper-even parity theorem",
        "before $K_0$", "negative matrix", "cross-pairings", "module categories are literally equivalent",
        "sixteen products", "\\operatorname{Proj}(A_K)", "Schur form", "pair of pants",
        "weight twelve", "48-field", "exactly one absent face", "176,165-record",
        "7,530 productions", "266 read-free", "160 warning-free", "40 explicit scope stops",
        "Classic Hodge", "Conjecture 5.8", "higher-rank rigidity",
        "Freeze evidence, not ontology",
    )
    return {
        **common_checks(7668, data),
        "prefix165": data["assurance"]["chain"]["count"] == 165,
        "markers": all(x in text for x in required),
        "synthesis_substantial": len(text) > 10000,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    checks = common_checks(work, data) if work == 7667 else synthesis_checks(data)
    if work == 7667:
        checks["prefix164"] = data["assurance"]["chain"]["count"] == 164
    if write:
        (PANEL if work == 7667 else SYNTHESIS_PANEL).write_text(
            json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7667, 7668), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
