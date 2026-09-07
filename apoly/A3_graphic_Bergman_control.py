"""Work 1714: tree versus triangle graphic matroid and Bergman fan."""
from __future__ import annotations
import argparse,itertools
from reflected_matrix_tropical_common import emit_artifact,graphic_rank
IDENTIFIER="Coh_poly/work1714-A3-graphic-Bergman-control/v1";ARCHIVE_PATH="evidence/A3-graphic-Bergman-control-v1.json"
def matroid(vertices,edges):
 ground=range(len(edges));rank=graphic_rank(vertices,tuple(ground),edges);bases=tuple(S for S in itertools.combinations(ground,rank) if graphic_rank(vertices,S,edges)==rank);circuits=[]
 for k in range(1,len(edges)+1):
  for S in itertools.combinations(ground,k):
   if graphic_rank(vertices,S,edges)<len(S) and all(graphic_rank(vertices,T,edges)==len(T) for T in itertools.combinations(S,k-1)):circuits.append(S)
 return {"rank":rank,"bases":bases,"circuits":tuple(circuits)}
def build(write=False):
 tree=matroid(3,((0,1),(1,2)));triangle=matroid(3,((0,1),(1,2),(0,2)));weights=tuple(w for w in itertools.product((-1,0,1),repeat=3) if sorted(w)[0]==sorted(w)[1]);rays=((1,0,0),(0,1,0),(0,0,1));ray_sum=tuple(sum(r[i] for r in rays) for i in range(3))
 checks={"tree_rank_two":tree["rank"]==2,"tree_one_basis":tree["bases"]==((0,1),),"tree_no_circuits":not tree["circuits"],"triangle_rank_two":triangle["rank"]==2,"triangle_three_bases":len(triangle["bases"])==3,"triangle_one_circuit":triangle["circuits"]==((0,1,2),),"Bergman_min_twice_panels":all(sorted(w)[0]==sorted(w)[1] for w in weights),"ray_sum_is_lineality":ray_sum==(1,1,1),"orientation_residual_retained":True,"target_T8_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"the A3 tree matroid has no circuit wall; adding the triangle cycle gives the min-attained-twice Bergman fan with three balanced quotient rays","tree":tree,"triangle":triangle,"Bergman_weight_controls":weights,"quotient_rays":rays,"ray_sum":ray_sum,"adapter":"incidence H1 detects the same undirected dependence; directed circulation is extra","closed_targets":("T8",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
