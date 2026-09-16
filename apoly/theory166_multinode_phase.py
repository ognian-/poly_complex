#!/usr/bin/env python3
"""Two-node nearby and Čech phase, Works 9553--9576."""
from __future__ import annotations
import argparse,json
from theory166_common import ROOT,emit,materialize,phase_common,serial
from theory166_multinode import full_panel


ROWS=[
 ("barbell-generic-fibre","Two-node generic barbell fibre","A seven-vertex eight-edge barbell graph carries two independent cycle classes joined by a contractible bridge."),
 ("path-special-fibre","Two-node special path fibre","Collapsing both triangle cycles gives a three-vertex path with trivial first homology and connected zeroth homology."),
 ("three-member-cover","Three-member semistable cover","Left-cycle, bridge, and right-cycle subgraphs cover the generic fibre with all cells and addresses explicit."),
 ("pair-overlap-left","Left pair-overlap edge","The left and middle charts meet in the full left bridge edge, not merely in an endpoint."),
 ("pair-overlap-right","Right pair-overlap edge","The middle and right charts meet in the full right bridge edge."),
 ("nonadjacent-overlap","Nonadjacent pair-overlap vertex","The left and right charts meet at the central vertex, forcing a nonempty nonadjacent overlap."),
 ("triple-overlap","Triple-overlap vertex","All three charts meet at the same central vertex, so a genuine triple Čech term is present."),
 ("Cech-horizontal-boundary","Čech horizontal boundary","Alternating omission of cover indices defines the horizontal differential on every intersection cell."),
 ("Cech-cellular-boundary","Čech cellular boundary","The globally oriented graph boundary restricts to every cover intersection and is multiplied by the totalization sign."),
 ("Cech-total-sign","Čech totalization sign","The differential d_Cech plus minus-one-to-p d_cell anticommutes and squares to zero."),
 ("Cech-global-homology","Čech recovery of global homology","The finite total complex has Betti vector one, two, zero and therefore recovers the barbell graph homology."),
 ("cellwise-cover-resolution","Cellwise cover resolution","For each vertex or edge, the cover members containing it form a simplex, making the augmented Čech resolution exact cell by cell."),
 ("specialization-chain-map","Two-node specialization chain map","The collapse maps on vertices and edges commute exactly with cellular boundaries."),
 ("specialization-kernel","Two-node specialization kernel","The specialization kills exactly the two triangle homology classes while preserving the connected component."),
 ("mapping-cone","Two-node specialization cone","The mapping cone has one rank-two class in degree two and no lower homology, the shifted pair of vanishing cycles."),
 ("left-variation-line","Left variation line","The left vanishing loop maps to the signed difference of its two normalization branches."),
 ("right-variation-line","Right variation line","The right vanishing loop maps independently to the signed difference at the second node."),
 ("variation-packet","Rank-two variation packet","Together the two local variation maps form the identity matrix between vanishing-cycle and branch-difference bases."),
 ("local-monodromy","Two-node local monodromy","Each graph-annulus generator acts trivially on the two local vanishing lines; no global surface monodromy is inferred."),
 ("branch-swap-equivariance","Independent branch-swap equivariance","Swapping branches at either node negates exactly its local variation coordinate."),
 ("node-exchange-equivariance","Node-exchange equivariance","Exchanging the two nodes permutes both vanishing and residue coordinates and commutes with variation."),
 ("Gersten-two-residue","Two-node Gersten comparison","The two branch differences give independent degree-zero residue symbols and the finite comparison is the identity."),
 ("metric-two-collapse","Independent metric collapse","Two local square-root length scales can collapse independently while remaining auxiliary to the topological proof."),
 ("multinode-nearby-synthesis","Theory 166 multi-node nearby synthesis","A signed three-chart Čech totalization glues two local variation lines into a rank-two specialization packet with explicit overlaps, symmetry, cone, and scope."),
]
ENTRIES={9553+i:(f"theory166-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9553+i:f"Theory166-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory166-multinode-nearby-panel.json"


def keyed(mapping,key):return mapping[key] if key in mapping else mapping[str(key)]
def checks(work,p):
 return {**phase_common(work,ENTRIES[work][0]),
  "generic_betti":p["generic_graph"]["betti"]=={"H0":1,"H1":2},
  "special_betti":p["special_graph"]["betti"]=={"H0":1,"H1":0},
  "pair_overlap_types":p["cover"]["pair_types"]=={"01":"edge","12":"edge","02":"vertex"},
  "triple_vertex":p["cover"]["triple_type"]=="vertex",
  "Cech_square_zero":p["Cech_total"]["square_zero"],
  "Cech_betti":all(keyed(p["Cech_total"]["betti"],d)==v for d,v in {0:1,1:2,2:0}.items()),
  "specialization_chain_map":p["specialization"]["chain_map"],
  "kernel_rank_two":p["specialization"]["H1_kernel_rank"]==2,
  "cone_betti":all(keyed(p["mapping_cone"]["betti"],d)==v for d,v in {0:0,1:0,2:2}.items()),
  "variation_isomorphism":p["variation"]["isomorphism"],
  "variation_equivariant":p["symmetry"]["variation_equivariant"],
  "Gersten_rank_two":p["Gersten"]["comparison_matrix"]==[[1,0],[0,1]],
  "derived_scope_guard":not p["scope"]["derived_nearby_functor"],
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else full_panel()
 if write and not PANEL.exists():PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":p,
  "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 a=argparse.ArgumentParser();a.add_argument("work",type=int,choices=sorted(ENTRIES));a.add_argument("--write",action="store_true");x=a.parse_args();print(json.dumps(serial(run(x.work,x.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
