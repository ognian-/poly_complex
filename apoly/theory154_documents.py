#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 7498--7499."""
from __future__ import annotations

import argparse
import json

from theory154_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    7498: ("theory154-typed-complex-integration.md", "Theory 154 typed-complex integration", "The cumulative typed-complex map now includes the Rouquier receiver tower, pair can/variation client, modular collision extension, oriented b-metric boundary, affine Bernstein control, thirty-two-field wall fibre, and fourteen-axis adaptive search with their scope boundaries."),
    7499: ("theory154-roadmap-integration.md", "Theory 154 roadmap integration", "The roadmap now prioritizes the missing affine categorical face, proper three-point nearby gluing, modular categorical lift, global stratified metric, natural winding/weight comparison, current-root search latency, and the continuing Hodge, categorical-Kähler, and discrete-Lie benchmarks."),
}
SLUGS = {7498: "Theory154-typed-complex-integration", 7499: "Theory154-roadmap-integration"}
PANEL = ROOT / "theory154-document-integration-panel.json"


TYPED = r'''## Theory 154 -- categorical wall transport and witnessed horn search

Theory 154 lifts the finite $A_2$ braid shadow one categorical level.  In the
type-$A_2$ reflection realization, the positive Rouquier complexes

\[
F_s=[B_s\longrightarrow R(1)],\qquad
F_t=[B_t\longrightarrow R(1)]
\]

produce labelled $1,3,3,1$ tensor cubes.  Their native cubical sign
differential squares to zero.  Rouquier's theorem and the explicit
Elias--Krasner Reidemeister-III maps source-bound a chain-homotopy
equivalence $F_sF_tF_s\simeq F_tF_sF_t$; its alternating graded
$K_0$ class is exactly the six-dimensional Hecke braid already checked in
Theory 153.  This is neither termwise equality, a derived-BGP equivalence,
nor equality of Bott--Samelson resolution profiles.

The pair-collision normal slice $z^2=t$ has two-point nearby module with
swap monodromy $S$.  Over $\mathbb Q$, the projectors $(I\pm S)/2$ split
invariant and sign lines.  Over $\mathbb F_2$,

\[
N=S-I,\qquad \operatorname{rank}N=1,\qquad N^2=0,
\]

and the nearby module is the nonsplit self-extension of the trivial
$\mathbb F_2[C_2]$ module, with one-dimensional $\operatorname{Ext}^1$.
At $q=1$ modulo two, the Hecke quadratic is $(T-1)^2=0$ and $T\mapsto S$
is a literal representation.  The Hecke eigenvalue gap $q+1$ has
discriminant $(q+1)^2$; on $q=1$ it becomes $4$, so the ideal $(q-1,2)$
is the exact intersection where the collision representation ceases to be
semisimple.  This lower receiver theorem does not construct a modular
Rouquier equivalence.

The same collision becomes geometric on the real oriented blowup.  Writing
$a=r e^{i\theta}$, the scalar moment coordinate $\lambda=r^2$ forgets
$\theta$, and the Euclidean pullback $dr^2+r^2d\theta^2$ collapses it.  The
$b$-metric

\[
\frac{dr^2}{r^2}+d\theta^2=d\rho^2+d\theta^2,
\qquad \rho=-\log r,
\]

retains a cylindrical phase boundary and the finite residue
$r\lambda^{-1/2}=1$.  For $z^2=t$, the boundary map
$\theta_t=2\theta_z$ realizes swap monodromy as a deck half-turn.  This is a
local logarithmic metric receiver, not a smooth global Kähler completion.

A minimal affine control uses the rank-one Bernstein normal form
$a(X,q)+b(X,q)T$ with

\[
Tf=s(f)T+(q-1)\frac{f-s(f)}{1-X^{-2}}.
\]

The quotient is Laurent-polynomial on every monomial, all $1,000$ tested
normal-form triples associate, $X+X^{-1}$ is central, and
$C=T+1$ obeys $C^2=(q+1)C$.  Thus the spherical idempotent requires the
declared localization at $q+1$.  Affine reflections produce translation by
two on the alcove line.  The client is an algebra, not an affine Hecke
category or a Langlands correspondence.

These layers form a 32-field **CategoricalWallFibre**.  A nested relative
fold retains microscopic can/variation and nilpotent data, mesoscopic
Rouquier homotopy and Hecke shadow, macroscopic factorization incidence, and
boundary phase/metric data.  Poly and factorization supply the discriminant
and diagonal attachments; object-per-dimension separates chain, Ext,
boundary, and coherence degrees; ETP hosts the mixed-arity operation family;
EML remains a possible uniform refinement of analytic fibres, not a
categorical primitive; fold is the loss ledger connecting their receivers.

The common search driver now indexes fourteen axes, including scale,
receiver, stratum, level, variance, and metric.  Relaxation is legal only
through directed adapter witnesses carrying guards, costs, and residuals;
authority and quantifier are hard.  Coarse-to-fine charts, bounded four-input
joins, residual continuation, and rank-skipping horn queries run against the
immutable atlas.  Three masked-label holdouts, a four-lineage join, and a
one-missing-face horn pass.  The driver proposes and cannot promote.

The present four-face horn has sourced categorical braid, exact pair nearby,
and local metric-boundary faces.  Its affine categorical face remains open,
as do proper three-point nearby gluing, a global stratified Kähler metric, a
natural winding--Bernstein-weight map, ramified Langlands parameters, and
the classic Hodge cycle pass.

> **Freeze evidence, not ontology.**

'''


ROADMAP = r'''## Theory 154 -- modular collision divisor and the missing affine face

Theory 154 validates the vertical strategy proposed by Theory 153.  The
strongest exact discovery is the collision--Hecke extension bridge:
$T\mapsto S$ at $q=1$ over $\mathbb F_2$, with the shared square-zero
radical representing the nonsplit nearby self-extension.  Its
discriminant $(q+1)^2$ links coefficient ramification to the collision wall.
The oriented $b$-metric independently retains the phase and deck data that
the scalar Kähler moment receiver loses.  A source-pinned Rouquier complex
sits above the Hecke shadow, while a finite Bernstein algebra extends it in
the affine direction.

The next frontier should try to fill, or sharply obstruct, the remaining
categorical wall horn:

1. build a finite modular/parity or Soergel client in characteristic two and
   ask whether the nearby nonsplit extension is visible before $K_0$;
2. replace the normalized pair pullback by a proper three-point family and
   calculate nearby/vanishing base-change and factorization compatibility on
   overlapping pair diagonals;
3. add one honest affine-Hecke categorical generator, its Bernstein/center
   action, and the spherical object, then compare its boundary with the
   finite Rouquier face;
4. globalize the oriented boundary chart using logarithmic, edge, or fibred
   boundary metrics and test which distortion/monodromy residues survive
   relative fold;
5. seek a natural comparison between boundary winding and affine weight,
   retaining the failure as a residual if only the common $\mathbb Z$
   receiver exists;
6. improve the current-root proposal index: the 175k-record cold build is
   exact but expensive, so a digest-keyed disposable persistent projection
   and learned coarse charts should be benchmarked without changing JSONL
   authority;
7. feed every exact bridge, obstruction, and alternate proof route into the
   continuing classic-Hodge, categorical-Kähler, and discrete-Lie benchmark
   tracks rather than interpreting benchmark proximity as proof.

The adaptive driver should increasingly choose its own scale and receiver
charts, but every relaxed edge must stay adapter-backed and every promotion
must remain an act of rigorous external adjudication.  The open affine face
is a productive target, not an ontological commitment: a precise
non-fillability theorem would be as valuable as a filler.

> **Freeze evidence, not ontology.**

'''


def integrate(path, marker, section, old_status, new_status, before):
    text = path.read_text()
    if marker not in text:
        text = text.replace(old_status, new_status).replace(before, section + before, 1)
        path.write_text(text)


def documents():
    typed = " ".join((ROOT / "typed-complex.md").read_text().split())
    road = " ".join((ROOT / "global-relation-complex-roadmap.md").read_text().split())
    return {
        "typed": {
            "status": "through Theory 154" in typed,
            "Rouquier": all(x in typed for x in ("1,3,3,1", "Elias--Krasner", "alternating graded")),
            "modular": all(x in typed for x in ("N=S-I", "nonsplit self-extension", "(q-1,2)")),
            "metric": all(x in typed for x in ("b$-metric", "r\\lambda^{-1/2}=1", "deck half-turn")),
            "affine": all(x in typed for x in ("Bernstein normal form", "1,000", "C^2=(q+1)C")),
            "fibre": "CategoricalWallFibre" in typed and "nested relative" in typed,
            "lineages": all(x in typed for x in ("Poly and factorization", "object-per-dimension", "ETP", "EML", "fold")),
            "search": all(x in typed for x in ("fourteen axes", "bounded four-input", "cannot promote")),
            "scope": all(x in typed for x in ("modular Rouquier equivalence", "affine categorical face remains open", "classic Hodge cycle pass")),
        },
        "roadmap": {
            "status": "through Theory 154" in road,
            "modular": "modular/parity or Soergel" in road,
            "nearby": "proper three-point family" in road,
            "affine": "honest affine-Hecke categorical generator" in road,
            "metric": "fibred boundary metrics" in road,
            "winding": "boundary winding and affine weight" in road,
            "performance": "175k-record cold build" in road,
            "benchmarks": all(x in road for x in ("classic-Hodge", "categorical-Kähler", "discrete-Lie")),
            "ontology": "non-fillability theorem" in road,
        },
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if write and work == 7498:
        integrate(ROOT / "typed-complex.md", "## Theory 154 -- categorical wall", TYPED,
                  "through Theory 153", "through Theory 154", "## Theory 153")
    if write and work == 7499:
        integrate(ROOT / "global-relation-complex-roadmap.md", "## Theory 154 -- modular collision", ROADMAP,
                  "through Theory 153", "through Theory 154", "## Theory 153")
    data = {"documents": documents(), "historical_work_replays": 0}
    selected = data["documents"]["typed" if work == 7498 else "roadmap"]
    checks = {**phase_common(work, ENTRIES[work][0]), **selected,
              "all_markers": all(selected.values()), "no_replay": data["historical_work_replays"] == 0}
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7498, 7499), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
