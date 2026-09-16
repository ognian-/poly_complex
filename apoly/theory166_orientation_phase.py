#!/usr/bin/env python3
"""Semantic orientation phase, Works 9509--9528."""
from __future__ import annotations

import argparse
import json

from theory166_common import ROOT, emit, materialize, phase_common, serial
from theory166_orientation import audit


ROWS = [
    ("endpoint-cycle-census", "Endpoint-cycle semantic census", "All thirty-eight Theory 165 unit cycles are rejoined to their native higher-cell records and incident edge evidence without changing the endpoint calculation."),
    ("orientation-line-theorem", "Endpoint orientation-line theorem", "A unique primitive full-support kernel determines a rank-one orientation line, not a preferred generator."),
    ("sign-torsor", "Global sign torsor", "The primitive representatives v and minus v are identified; the stored vector is a machine representative and no semantic sign is inferred from atlas ordering."),
    ("native-provenance", "Native source provenance audit", "Every accepted line retains its original manifest source, higher-cell status, incident edge identifiers, strengths, and evidence presence."),
    ("incident-evidence", "Incident-edge evidence audit", "Every incident edge in the thirty-eight candidates carries native evidence, while evidence presence alone remains weaker than closed semantic authority."),
    ("exact-line-class", "Exact semantic orientation class", "Closed, native-exact, and exact source coherences with no guarded, frontier, or separating edge license source-scoped exact orientation lines."),
    ("guarded-line-class", "Guarded semantic orientation class", "Guarded and source-bounded coherences license orientation lines only under their original guards; the guard is part of the line's type."),
    ("frontier-withholding", "Frontier orientation withholding", "A higher cell marked frontier, or containing an open incident relation, retains its endpoint line as combinatorial evidence but receives no semantic promotion."),
    ("separator-withholding", "Separator orientation withholding", "A separator coherence records incompatibility between receivers and is not converted into a semantic relation by endpoint cancellation."),
    ("closed-square-recovery", "Closed-square orientation recovery", "The support-factorization naturality and branch-operation squares acquire exact sign-torsor lines compatible with their closed native status."),
    ("native-corollary-recovery", "Native-corollary orientation recovery", "The primitive-shift reconstruction cell acquires an exact source-scoped line while preserving its native corollary authority."),
    ("guarded-residual-recovery", "Guarded residual orientation recovery", "Rooted stability, fixed-endpoint residual, and fold-reconstruction cells acquire conditional lines without collapsing their alternatives."),
    ("exact-coherence-recovery", "Exact-coherence orientation recovery", "Root-axis, Schottky-axis, valued-cycle, mass-phase, minimizer, and exact bundle cells supply exact semantic lines in their native finite scope."),
    ("fixed-instance-recovery", "Fixed-instance orientation recovery", "Fermat and reverse-section cells retain exact orientation only for their explicitly certified instances."),
    ("relative-EML-recovery", "Relative EML orientation recovery", "Exact relative EML branch and unfolding cells acquire relative orientation lines; guarded branch-sheaf and separator cells remain distinct."),
    ("duplicate-carrier-firewall", "Repeated-name carrier firewall", "Theory 141 and Theory 142 cells with repeated names remain separately addressed records; equal labels do not identify their orientation lines."),
    ("canonical-sign-obstruction", "Canonical-sign obstruction", "Endpoint incidence is invariant under simultaneous sign reversal, so no functorial preferred generator follows without extra orientation data."),
    ("source-boundary-obstruction", "Source-boundary obstruction", "The endpoint line is a relation among incident one-cells and does not assert that the source higher cell was originally supplied with that cellular boundary."),
    ("semantic-sidecar", "Guard-preserving semantic sidecar", "A new sidecar stores exact and guarded orientation lines modulo global sign, with source status and authority attached and frontier or separator entries withheld."),
    ("semantic-orientation-synthesis", "Theory 166 semantic-orientation synthesis", "Endpoint topology and native semantics now meet through a typed orientation-line functor that preserves sign ambiguity, guards, provenance, and negative classes."),
]
ENTRIES={9509+i:(f"theory166-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9509+i:f"Theory166-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory166-semantic-orientation-panel.json"


def checks(work, panel):
    rows=panel["classification"]["rows"]
    counts=panel["classification"]["counts"]
    promoted=panel["semantic_sidecar"]["entries"]
    return {
        **phase_common(work,ENTRIES[work][0]),
        "thirty_eight_rejoined":len(rows)==38,
        "classification_total":sum(counts.values())==38,
        "all_edges_evidenced":all(row["all_edges_evidenced"] for row in rows),
        "all_lines_rank_one":all(row["line"]["dimension"]==1 for row in rows),
        "opposites_exact":all(all(row["line"]["opposite_representative"][k]==-v for k,v in row["line"]["representative"].items()) for row in rows),
        "no_canonical_generator":all(not row["line"]["canonical_generator"] for row in rows),
        "frontiers_withheld":all(not row["semantic_line_promoted"] for row in rows if row["category"]=="frontier-not-promoted"),
        "separators_withheld":all(not row["semantic_line_promoted"] for row in rows if row["category"]=="separator-not-promoted"),
        "promoted_count_exact":len(promoted)==sum(row["semantic_line_promoted"] for row in rows),
        "no_source_boundaries_claimed":all(not row["line"]["claimed_source_boundary"] for row in rows),
        "zero_payload_inference":panel["negatives"]["payloads_inferred_from_endpoints"]==0,
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }


def run(work,write=False):
    if work not in ENTRIES:raise ValueError(work)
    if write:materialize(work,ENTRIES,SLUGS)
    panel=json.loads(PANEL.read_text()) if write and PANEL.exists() else audit()
    if write and not PANEL.exists():PANEL.write_text(json.dumps(serial(panel),sort_keys=True,indent=2)+"\n")
    return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":panel,
        "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,panel),write=write)


def main():
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=sorted(ENTRIES));p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
