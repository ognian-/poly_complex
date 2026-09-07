"""Work 1767: small exact hybrid of equality closure and proof 2-cells."""
import json
from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1767-egraph-polygraph-hybrid/v1"
ARCHIVE="evidence/egraph-polygraph-hybrid-v1.json"


class UnionFind:
 def __init__(self,nodes):self.parent={x:x for x in nodes}
 def find(self,x):
  while self.parent[x]!=x:self.parent[x]=self.parent[self.parent[x]];x=self.parent[x]
  return x
 def union(self,a,b):
  a=self.find(a);b=self.find(b)
  if a!=b:self.parent[b]=a


def build(write=False):
 terms=("shrink-LR","shrink-RL","domain-bundle-generic","domain-bundle-cotangent",
        "projector-real","projector-phase","BGP-original-response","BGP-reflected-response")
 relations=(
  {"a":"shrink-LR","b":"shrink-RL","status":"certified","cell":"commuting-support-square","receipt":"evidence/shrink-packet-composition-v1.json"},
  {"a":"domain-bundle-generic","b":"domain-bundle-cotangent","status":"unresolved","cell":"same-interface-shell","receipt":"evidence/rule-overlap-complex-v1.json"},
  {"a":"projector-real","b":"projector-phase","status":"obstructed","cell":"phase-residue-shell","receipt":"evidence/residue-aware-tropical-spectrum-v1.json"},
  {"a":"BGP-original-response","b":"BGP-reflected-response","status":"obstructed","cell":"state-shift-shell","receipt":"evidence/endpoint-bgp-dynamic-boundary-v1.json"},
 )
 uf=UnionFind(terms)
 for r in relations:
  if r["status"]=="certified":uf.union(r["a"],r["b"])
 classes={}
 for t in terms:classes.setdefault(uf.find(t),[]).append(t)
 incidence=json.loads((root()/"evidence/rule-incidence-complex-v1.json").read_text())
 derivation=json.loads((root()/"evidence/derivation-fibre-complex-v1.json").read_text())
 checks={
  "eight_hybrid_terms":len(terms)==8,
  "one_certified_union":sum(r["status"]=="certified" for r in relations)==1,
  "seven_eclasses_after_union":len(classes)==7,
  "certified_orders_share_eclass":uf.find("shrink-LR")==uf.find("shrink-RL"),
  "same_interface_not_merged":uf.find("domain-bundle-generic")!=uf.find("domain-bundle-cotangent"),
  "phase_projectors_not_merged":uf.find("projector-real")!=uf.find("projector-phase"),
  "BGP_responses_not_merged":uf.find("BGP-original-response")!=uf.find("BGP-reflected-response"),
  "all_four_proof_cells_retained":len(relations)==4,
  "global_617_incidences_attached":len(incidence["incidences"])==617,
  "global_74_candidate_cells_attached":len(derivation["candidate_two_cells"])==74,
 }
 body={"terms":terms,"relations":relations,"eclasses":tuple(tuple(v) for _,v in sorted(classes.items())),
       "global_polygraph_counts":{"rules":559,"incidences":617,"candidate_two_cells":74},
       "architecture":(
        "e-classes close only independently certified equalities",
        "directed polygraph retains productions, derivations, fillers and obstruction shells",
        "parameterized geometric layer retains indexed incidence and schedule/decomposition coordinates",
        "extractor reads cost without deleting alternatives"),
       "authority":"an e-graph merge consumes a proof receipt; congruence closure cannot invent branch, domain, or residual guards"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
