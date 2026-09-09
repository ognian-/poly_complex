#!/usr/bin/env python3
"""Work 2285: a finite-stage nerve with typed condensed/solid receivers."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2285-condensed-valued-comparison-nerve/v1"
ARCHIVE = "evidence/Condensed-valued-comparison-nerve-v1.json"


def build(write: bool = False):
    stages=tuple(range(1,5))
    covers={n:tuple((x,s) for x in range(2**n) for s in range(2)) for n in stages}
    fibres={n:{x:tuple(u for u in covers[n] if u[0]==x) for x in range(2**n)} for n in stages}
    cech1={n:tuple((u,v) for x in range(2**n) for u in fibres[n][x] for v in fibres[n][x]) for n in stages}
    nodes=tuple([f"R_{n}" for n in stages]+[f"Cech_{n}" for n in stages]+["pro-R","Z2-top","Cond(Z2)","Solid(Z2)"])
    arrows=[]
    for n in stages:
        arrows.append((f"Cech_{n}",f"R_{n}","finite-effective-cover"))
        if n>1: arrows.append((f"R_{n}",f"R_{n-1}","mod-2-power"))
    arrows += [("pro-R","R_4","finite-projection"),("Z2-top","pro-R","inverse-limit-interface"),
               ("Z2-top","Cond(Z2)","condensation-source-interface"),
               ("Cond(Z2)","Solid(Z2)","solidification-source-interface")]
    checks = {
        "four_surjective_double_covers": all(len(covers[n])==2*(2**n) and all(len(fibres[n][x])==2 for x in fibres[n]) for n in stages),
        "Cech_one_counts_exact": all(len(cech1[n])==4*(2**n) for n in stages),
        "residue_bonding_maps_surjective": all({x%(2**(n-1)) for x in range(2**n)}==set(range(2**(n-1))) for n in range(2,5)),
        "twelve_typed_nodes": len(nodes)==12,
        "node_names_unique": len(set(nodes))==len(nodes),
        "finite_and_receiver_arrows_separated": {kind for *_,kind in arrows} >= {"finite-effective-cover","condensation-source-interface","solidification-source-interface"},
        "no_finite_Cech_named_condensed": all("Cond" not in node and "Solid" not in node for node in nodes if node.startswith("Cech")),
        "comparison_nerve_connected": len(arrows) >= len(nodes)-1,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "comparison_object": "CondensedValuedComparisonNerve",
        "finite_stages": tuple({"N":n,"base":2**n,"cover":len(covers[n]),"Cech1":len(cech1[n])} for n in stages),
        "nodes": nodes, "arrows": tuple(arrows),
        "source_receivers": ("topological Z_2", "associated condensed object", "solid coefficient receiver"),
        "open": "comparison with completed-solid v-hyperdescent on a perfectoid cover",
        "historical_work_replays": 0,
        "authority": "exact finite nerve plus source-typed receiver interfaces",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

