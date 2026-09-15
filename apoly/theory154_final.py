#!/usr/bin/env python3
"""Full assurance and scoped synthesis, Works 7501--7502."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory154_assurance import compute as assurance_compute
from theory154_common import ROOT, emit, materialize, phase_common


SYNTHESIS = r'''
Theory 154 constructs the first source-bounded categorical lift of the finite
$A_2$ braid shadow and discovers an exact lower bridge between Hecke
degeneration, collision monodromy, and modular extension.

In the type-$A_2$ reflection realization, the positive Rouquier complexes
$F_s=[B_s\to R(1)]$ and $F_t=[B_t\to R(1)]$ expand into labelled cubical
total complexes with term counts $1,3,3,1$.  Their native tensor-sign
differentials square to zero.  Rouquier's braid categorification and the
Elias--Krasner Reidemeister-III maps source-bound
$F_sF_tF_s\simeq F_tF_sF_t$ and its contractible comparison cone.
Alternating graded $K_0$ maps this comparison exactly to the Theory 153
$H_q(S_3)$ braid, including the 216 associativity census, KL lower terms,
and the $q^3$ full-twist matrix shadow.  The category, grading convention,
differential, homotopy, and cone remain above that receiver.  In particular,
the result does not identify Rouquier complexes with the shifted derived-BGP
cell or with Bott--Samelson resolution profiles.

The collision laboratory is the finite normal slice $z^2=t$.  Its generic
nearby state space has basis $e_+,e_-$ and swap monodromy $S$.  The exact
maps

\[
\operatorname{sp}(c)=(c,c),\qquad
\operatorname{can}(x,y)=x-y,\qquad
\operatorname{var}(c)=(-c,c)
\]

satisfy $\operatorname{can}\operatorname{sp}=0$,
$\operatorname{var}\operatorname{can}=S-I$, and
$\operatorname{can}\operatorname{var}=-2$.  Over $\mathbb Q$, the
projectors $(I\pm S)/2$ split the invariant and sign lines.  Over
$\mathbb F_2$, the integral swap lattice instead gives
$N=S-I$, $\operatorname{rank}N=1$, $N^2=0$, with image equal to kernel and
no invariant complement.  It is the nonsplit sequence

\[
0\longrightarrow \mathbf1\longrightarrow \mathbb F_2[C_2]
\longrightarrow \mathbf1\longrightarrow0,
\]

and $\dim\operatorname{Ext}^1_{\mathbb F_2[C_2]}(\mathbf1,\mathbf1)=1$.
At $q=1$ modulo two, the rank-one Hecke relation is
$(T-1)^2=0$, and $T\mapsto S$ is literal.  Thus the Hecke radical and the
collision extension are the same finite operator in this guarded receiver.

The Hecke eigenvalue gap is $q+1$, so its discriminant is $(q+1)^2$.
Restricting to $q=1$ yields the pair-monodromy discriminant $4$ and locates
the modular loss of semisimplicity at $(q-1,2)$.  This explains rather than
erases the difference between rational and characteristic-two fibres.  A
quadratic base change kills generic monodromy, but normalization splits the
special carrier and changes vanishing rank from one to zero; this is an
explicit obstruction to a naïve normalization/base-change claim.

The metric wall records the lost geometry.  Real-oriented blowup writes
$a=r e^{i\theta}$ with boundary circle $r=0$.  The moment map
$\lambda=r^2$ and Euclidean metric $dr^2+r^2d\theta^2$ forget or collapse
phase.  The logarithmic metric

\[
g_b=\frac{dr^2}{r^2}+d\theta^2=d\rho^2+d\theta^2
\]

retains the phase cylinder, puts the wall at infinite $b$-distance, and has
finite renormalized condition residue $r\lambda^{-1/2}=1$.  On the collision
cover, $\theta_t=2\theta_z$ realizes swap monodromy by a boundary half-turn.
This is a local stratified receiver, not an ordinary smooth metric extension.

The minimal affine control is the rank-one Bernstein algebra with Laurent
coordinate $X$, Hecke generator $T$, and normal form $a+bT$.  Its exact cross
relation

\[
Tf=s(f)T+(q-1)\frac{f-s(f)}{1-X^{-2}}
\]

has Laurent-polynomial Demazure quotient on every tested monomial.  All
1,000 triples in the ten-element test basis associate.  The element
$X+X^{-1}$ is central; $C=T+1$ satisfies $C^2=(q+1)C$, so the spherical
idempotent requires localization at $q+1$.  At $q=1$ the client is the
infinite-dihedral crossed-product shadow, with affine translation by two.
It supplies the fourth algebraic face but not an affine Hecke category.

Together these data form the 32-field **CategoricalWallFibre**.  Its nested
relative fold retains microscopic can/variation, nilpotent, and extension
data; mesoscopic Rouquier homotopy and Hecke shadow; macroscopic three-point
factorization incidence; and boundary phase, deck, metric, and residue data.
The polynomial/factorization line supplies discriminants and diagonals;
object-per-dimension separates chain, Ext, metric-boundary, and coherence
degrees; ETP hosts mixed-arity operations; EML remains a guarded analytic
refinement option; fold records receiver loss.  Boundary winding and affine
translation meet at a common $\mathbb Z$ receiver, but no natural
winding--weight isomorphism is asserted.

The common atlas driver now indexes fourteen axes.  Every relaxed mismatch
must traverse a directed adapter with guard, cost, residual, and authority;
authority and quantifier are hard.  It supports coarse-to-fine charts,
bounded four-input joins, residual continuation, and rank-skipping horn
search.  Three masked-label targets are recovered, the four-lineage join is
complete, and the categorical wall horn returns exactly one absent face.
Two full passes are deterministic and copy zero semantic payloads.  After
publication a no-overlay query succeeds on the current Theory 154 root.
The driver has no promotion method.

Independent assurance consists of 126 read-free checks and 102 warning-free
Lean theorems, including 25 scope stops.  Fifty-one hostile controls and six
content-pinned sources agree with the native panels.  The append-only grammar
has 7,311 productions.  The lazy global atlas contains 7,842 nodes, 9,156
edges, 4,591 higher cells, 151,323 proof routes, and 2,136 residual
signatures: 175,048 addressable records without semantic-payload copying.

The remaining four-face horn is precise: finite categorical braid, pair
nearby/vanishing data, and local metric boundary are populated; an affine
categorical face is absent.  Proper three-point nearby gluing, a modular
categorical lift, a global stratified Kähler metric, a natural
winding--weight adapter, ramified Langlands parameters, and the classic
Hodge cycle pass remain open.  Those residuals are successor coordinates,
not failures to be hidden.
'''


ENTRIES = {
    7501: ("theory154-full-campaign-assurance.md", "Theory 154 full campaign assurance", "Works 7359--7500 have unique sequential commits and digest-valid zero-failure receipts. Independent, formal, hostile, source, Python, search, append-only grammar/atlas, cumulative-document, current-root, and multiscale checks agree."),
    7502: ("theory-154.md", "Theory 154 synthesis", "Scoped synthesis theorem. " + SYNTHESIS),
}
SLUGS = {7501: "Theory154-full-campaign-assurance", 7502: "Theory154-synthesis"}
PANEL = ROOT / "theory154-full-assurance-panel.json"
SYNTHESIS_PANEL = ROOT / "theory154-synthesis-panel.json"


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory154/grammar-manifest.json")
    manifest = load("atlas-deltas/theory154/atlas/manifest.json")
    atlas = load("theory154-atlas-integration-panel.json")["atlas"]
    documents = load("theory154-document-integration-panel.json")
    multiscale = load("theory154-multiscale-panel.json")
    search = load("theory154-search-panel.json")
    source_exact = (
        digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"]
        and all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values())
    )
    return {
        "grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
        "atlas": atlas, "documents": documents, "multiscale": multiscale,
        "search": search, "source_digests_exact": source_exact,
    }


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory154*.py")) + [
        ROOT / "apoly/atlas_search_driver_v2.py", ROOT / "apoly/federated_atlas.py",
    ]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)], cwd=ROOT, text=True, capture_output=True)
    return {
        "returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
        "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr,
    }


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
    current = atlas["current_root"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "all_prefix_receipts": assurance["chain"]["all_exact"],
        "independent126": assurance["independent"]["check_count"] == 126 and assurance["independent"]["failures"] == 0,
        "read_free": assurance["independent_audit"]["clean"],
        "formal102": assurance["formal"]["warning_free"] and assurance["formal"]["theorem_count"] == 102 and assurance["formal"]["scope_count"] == 25,
        "hostile51": assurance["hostile"]["total"] == 51 and assurance["hostile"]["all_valid"],
        "sources6": len(assurance["sources"]) == 6 and all(x.get("sha256", x.get("source_sha256")) for x in assurance["sources"]),
        "gaps_scoped": len(assurance["gaps"]["closed"]) == 6 and len(assurance["gaps"]["open"]) == 7 and not assurance["gaps"]["classic_Hodge"],
        "grammar7311": integration["grammar"]["count"] == 7311,
        "atlas_counts": atlas["global_counts"] == {"nodes": 7842, "edges": 9156, "higher_cells": 4591, "proof_routes": 151323, "residual_signatures": 2136},
        "atlas_prefix": atlas["prefix_exact"], "atlas_source_digests": integration["source_digests_exact"],
        "current_root": any(x["arity"] == 4 and not x["missing"] for x in current["multi_input"]) and current["payloads_copied"] == 0,
        "typed_integrated": all(integration["documents"]["documents"]["typed"].values()),
        "roadmap_integrated": all(integration["documents"]["documents"]["roadmap"].values()),
        "driver_v2": integration["search"]["default_driver"] and all(integration["search"]["acceptance"].values()),
        "multiscale": multiscale["recursive_exact"] and multiscale["SQLite_exact"] and multiscale["default_driver"] and multiscale["payloads_copied"] == 0,
        "Python_warning_free": data["Python"]["clean"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def synthesis_checks(data):
    text = " ".join((ROOT / "theory-154.md").read_text().split())
    required = (
        "Claim 154.144", "Scoped synthesis theorem", "1,3,3,1", "Elias--Krasner",
        "operator in this guarded receiver", "$(q-1,2)$", "r\\lambda^{-1/2}=1",
        "1,000 triples", "32-field", "fourteen axes", "no promotion method",
        "126 read-free", "102 warning-free", "7,311", "175,048",
        "affine categorical face is absent", "classic Hodge cycle pass remain open",
        "Freeze evidence, not ontology",
    )
    return {
        **common_checks(7502, data),
        "prefix143": data["assurance"]["chain"]["count"] == 143,
        "markers": all(x in text for x in required),
        "synthesis_substantial": len(text) > 5000,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(work - 1)
    checks = common_checks(work, data) if work == 7501 else synthesis_checks(data)
    if work == 7501:
        checks["prefix142"] = data["assurance"]["chain"]["count"] == 142
    if write:
        (PANEL if work == 7501 else SYNTHESIS_PANEL).write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7501, 7502), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
