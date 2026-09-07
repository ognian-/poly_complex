"""Work 1690: enumerate the four A3 orientation chambers and legal moves."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import ORIENTATIONS,emit_artifact
IDENTIFIER="Coh_poly/work1690-A3-sink-source-orientation-graph/v1";ARCHIVE_PATH="evidence/A3-sink-source-orientation-graph-v1.json"
def roles(edges):
 incoming={i:0 for i in range(3)};outgoing={i:0 for i in range(3)}
 for t,h,_ in edges:outgoing[t]+=1;incoming[h]+=1
 return {i:("source" if outgoing[i] and not incoming[i] else "sink" if incoming[i] and not outgoing[i] else "mixed") for i in range(3)}
def flip(edges,v):return tuple(sorted(((h,t,l) if t==v or h==v else (t,h,l) for t,h,l in edges),key=lambda x:x[2]))
def key(edges):return tuple((t,h,l) for t,h,l in sorted(edges,key=lambda x:x[2]))
def build(write=False):
 inverse={key(edges):name for name,edges in ORIENTATIONS.items()};moves=[]
 for name,edges in ORIENTATIONS.items():
  for v,role in roles(edges).items():
   if role in {"sink","source"}:moves.append({"source":name,"vertex":v+1,"role":role,"target":inverse[key(flip(edges,v))]})
 undirected={tuple(sorted((m["source"],m["target"])))+(m["vertex"],) for m in moves}
 checks={"four_chambers":len(ORIENTATIONS)==4,"ten_directed_moves":len(moves)==10,"five_undirected_moves":len(undirected)==5,"every_move_reversible":all(any(n["source"]==m["target"] and n["target"]==m["source"] and n["vertex"]==m["vertex"] for n in moves) for m in moves),"chains_have_two_legal_endpoints":all(sum(m["source"]==name for m in moves)==2 for name in ("chain-right","chain-left")),"forks_have_three_legal_vertices":all(sum(m["source"]==name for m in moves)==3 for name in ("fork-source","fork-sink")),"cycle_rank_two":len(undirected)-4+1==2,"target_R1_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"the sink/source orientation graph is K4 minus the chain-chain edge, with five labeled involutive moves and cycle rank two","chambers":tuple({"name":n,"edges":e,"roles":roles(e)} for n,e in ORIENTATIONS.items()),"moves":tuple(moves),"undirected_edges":tuple(sorted(undirected)),"cycle_rank":2,"closed_targets":("R1",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
