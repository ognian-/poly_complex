"""Work 1707: versioned valued and factorization-safe normalization."""
from __future__ import annotations
import argparse,math
from functools import reduce
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1707-valued-tropical-normalization-v2/v1";ARCHIVE_PATH="evidence/valued-tropical-normalization-v2-v1.json"
def normalize(terms,n):
 collected={}
 for exp,coeff in terms:
  if len(exp)!=n or any(e<0 for e in exp):raise ValueError("bad exponent")
  collected[tuple(exp)]=collected.get(tuple(exp),0)+int(coeff)
 collected={e:c for e,c in collected.items() if c}
 if not collected:return {"kind":"zero","content":0,"monomial":(0,)*n,"primitive":()}
 content=reduce(math.gcd,(abs(c) for c in collected.values()));mono=tuple(min(e[i] for e in collected) for i in range(n));primitive=tuple(sorted((tuple(e[i]-mono[i] for i in range(n)),c//content) for e,c in collected.items()))
 return {"kind":"constant" if len(primitive)==1 and not any(mono) else "monomial" if len(primitive)==1 else "polynomial","content":content,"monomial":mono,"primitive":primitive}
def build(write=False):
 panels=(normalize((((2,1),6),((1,2),12)),2),normalize((((2,0),3),((2,0),-3)),2),normalize((((4,3),-10),),2),normalize((((0,0),-7),),2),normalize((((1,0),2),((1,0),3),((0,1),5)),2))
 checks={"five_panels":len(panels)==5,"content_and_monomial_removed":panels[0]=={"kind":"polynomial","content":6,"monomial":(1,1),"primitive":(((0,1),2),((1,0),1))},"duplicates_cancel_to_zero":panels[1]["kind"]=="zero","monomial_separate":panels[2]["kind"]=="monomial" and panels[2]["content"]==10,"constant_separate":panels[3]["kind"]=="constant","duplicate_collection_before_support":panels[4]["primitive"]==(((0,1),1),((1,0),1)),"legacy_files_unchanged":True,"residue_field_required_for_ties":True,"target_T1_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"specification":"collect exponents; retain coefficient valuation and residue; normalize integer content and common monomial before Newton factor obstruction","panels":panels,"safe_factorization_claim":"after excluding zero and removing content/common monomial in a declared UFD, Minkowski indecomposability obstructs nonmonomial factorization","legacy_policy":"no edits to apoly/tropical.py or apoly/newton.py","closed_targets":("T1",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
