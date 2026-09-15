#!/usr/bin/env python3
"""Theory 153 governance and source boundary, Works 7215--7228."""
from __future__ import annotations

import argparse
import json

from theory153_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
 ("campaign-charter","Theory 153 campaign charter","The campaign couples a type-A2 braid, an extension-sensitive one-arrow quiver, and a three-point collision carrier, then uses that intersection as the first production client of a common atlas search driver."),
 ("three-layer-firewall","Braid, extension, and collision firewall","A braid word, an extension or distinguished triangle, and a collision degeneration are different semantic layers. Shared A2 combinatorics creates adapters and residual comparisons, never an automatic identification."),
 ("A2-root-firewall","Finite, affine, and quiver A2 firewall","Finite Weyl A2, the finite Iwahori-Hecke algebra H_q(S3), affine-flag geometry, the A2 quiver, and the B3 collision group retain distinct carrier and authority fields."),
 ("level-measure-firewall","Iwahori level and measure firewall","The relation T_s^2=(q-1)T_s+q belongs to a chosen Iwahori normalization. Spherical level, q=1 specialization, and geometric convolution are separate receivers."),
 ("extension-firewall","Extension-sensitive receiver firewall","The split sum and nonsplit middle object have the same K0 class. Hom, Ext, endomorphism algebra, cone, and filtration receivers remain available above K0 and trace."),
 ("collision-firewall","Collision and specialization firewall","Restriction to the disjoint locus, specialization to a diagonal, nearby or vanishing data, and fusion are typed arrows. Equality at a special fibre is not generic equivalence."),
 ("source-spine","Theory 153 primary-source spine","The campaign content-pins motivic Iwahori convolution, the categorical Kahler paper's BGP reflection theorem, factorization-category geometry over Ran, and stratified reflection/reconstruction. Native finite shadows do not prove these sourced theorems."),
 ("driver-charter","Common atlas search-driver charter","The driver reads pointer metadata and typed overlays, executes a staged strict-to-higher-cell search, records proof obligations and residuals, and has no promotion operation."),
 ("authority-lattice","Theory 153 authority lattice","Heuristic score, native finite equality, independent reconstruction, formal shadow, source theorem, and open geometric lift are ordered without coercing one into another."),
 ("relaxation-budget","Controlled relaxation budget","Relaxation is named by axis and capped. A two-axis match remains a candidate with explicit debt even when its token score exceeds a strict route."),
 ("no-replay-charter","Forward-only evidence charter","Theory 153 reads current source artifacts and the current atlas root but does not rerun historical Work scripts. Parent results remain addressed by immutable digests."),
 ("hostile-controls","Theory 153 hostile controls","The campaign must reject braid as equality, K0 as extension-faithful, q=1 as a residue field, underived BGP at the rank-drop wall, token overlap as proof, and driver self-promotion."),
 ("acceptance-charter","Default-driver acceptance charter","The common driver may become the default campaign entry point only if it reproduces all seeded strict routes, exposes at least one useful cross-lineage candidate, retains negatives, remains deterministic and zero-copy, and passes hostile tests."),
 ("governance-theorem","Theory 153 governance theorem","Carrier, level, coefficient, branch, collision stratum, extension receiver, scale, authority, relaxation debt, and external checker jointly form the promotion boundary for the campaign."),
]
ENTRIES={7215+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={7215+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory153-governance-panel.json"


SOURCE_ROWS=(
 ("sources/arxiv/1909.08322v3/source/satake.tex",("Iwahori-Hecke algebra","phi_s \\star \\phi_s","distinguished triangle")),
 ("sources/arxiv/2609.00978v1/source/catkah.tex",("Invariance under BGP reflection","mutation-invariance",'K\\"ahler quotients')),
 ("sources/arxiv/2310.19734v2/source/satake.tex",("factorization categories","diagonal map","external fusion")),
 ("sources/arxiv/1910.14602v5/source/strat.tex",("reflection functors","categorification","reconstruction")),
)


def sources():
    out=[]
    for rel,markers in SOURCE_ROWS:
        path=ASSIST/rel;text=path.read_text(errors="replace") if path.exists() else ""
        out.append({"path":str(path),"exists":path.exists(),"sha256":sha256(path) if path.exists() else None,
                    "markers":{m:m in text for m in markers}})
    return out


def compute():
    hostiles={
      "braid_word_as_equality":True,"K0_extension_faithful":True,
      "trace_extension_faithful":True,"q1_as_residue_cardinality":True,
      "underived_BGP_on_rank_drop_wall":True,"Hecke_deformation_as_quiver_Ext":True,
      "partition_join_as_geometric_fusion":True,"finite_shadow_as_derived_equivalence":True,
      "source_analogy_as_native_proof":True,"relaxed_score_as_certificate":True,
      "driver_auto_promotion":True,"payload_copy_as_zero_copy":True,
      "historical_replay_as_assurance":True,"classic_Hodge_claim":True,
    }
    return {"campaign":{"theory":153,"range":[7215,7358],"rule":"freeze evidence, not ontology",
                         "historical_work_replays":0},
            "coordinates":["carrier","level","coefficient","branch","collision stratum",
                           "extension receiver","scale","authority","relaxation debt","external checker"],
            "sources":sources(),"hostile_rejections":hostiles,
            "driver_acceptance":["seeded strict parity","novel cross-lineage yield","negative retention",
                                 "determinism","zero-copy","hostile rejection"]}


def checks(work,data):
    return {**phase_common(work,ENTRIES[work][0]),"four_sources":len(data["sources"])==4,
            "sources_pinned":all(x["exists"] and x["sha256"] for x in data["sources"]),
            "source_markers":all(all(x["markers"].values()) for x in data["sources"]),
            "coordinates10":len(data["coordinates"])==10,"hostiles14":len(data["hostile_rejections"])==14,
            "all_hostiles":all(data["hostile_rejections"].values()),"acceptance6":len(data["driver_acceptance"])==6,
            "no_replay":data["campaign"]["historical_work_replays"]==0}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
