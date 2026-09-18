#!/usr/bin/env python3
"""Fast artifact-level verifier for the expensive Theory194 Keel construction.

The Sage constructor remains the authoritative reproducible build.  This
verifier checks its immutable byte digests, complete row profiles, triangular
kernel pivots, and a deterministic exact reconstruction sample without rerunning
the two Groebner eliminations or 39,208 reductions.
"""
from __future__ import annotations
import hashlib,json
from collections import Counter
from fractions import Fraction
from theory194_common import ROOT,load,valid_digest

def sha(path):
 h=hashlib.sha256()
 with path.open("rb") as f:
  for block in iter(lambda:f.read(1<<20),b""):h.update(block)
 return h.hexdigest()
def add(target,source,scale):
 for key,value in source.items():
  value=target.get(key,Fraction())+scale*value
  if value:target[key]=value
  elif key in target:del target[key]

panel=load("theory194-keel-normal-forms-panel.json")
symmetry=load("theory194-keel-s8-transport.json")
pivots=load("theory194-mbar08-support-pivots.json")
paths={"groebner":ROOT/"theory194-mbar08-keel-groebner.jsonl","support_map":ROOT/"theory194-mbar08-support-normal-forms.jsonl","kernel":ROOT/"theory194-mbar08-support-kernel-basis.jsonl"}
profiles=Counter();grows=0
for raw in paths["groebner"].read_text().splitlines():
 row=json.loads(raw);profiles[row["degree"]]+=1;grows+=1
samples={};kernel_counts=Counter();triangular=True;krows=0
for raw in paths["kernel"].read_text().splitlines():
 row=json.loads(raw);degree=row["codimension"];kernel_counts[degree]+=1;krows+=1
 triangular &= row["terms"][-1]==[row["newest_stratum"],[1,1]]
 if degree not in samples:samples[degree]=row
samples_needed={term[0] for row in samples.values() for term in row["terms"]};supports={};support_counts=Counter();srows=0
for raw in paths["support_map"].read_text().splitlines():
 row=json.loads(raw);support_counts[row["codimension"]]+=1;srows+=1
 if row["stratum"] in samples_needed:supports[row["stratum"]]={i:Fraction(n,d) for i,(n,d) in row["normal_form"]}
sample_zero=True
for row in samples.values():
 total={}
 for support,(n,d) in row["terms"]:add(total,supports[support],Fraction(n,d))
 sample_zero &= not total
checks={"panel_digest":valid_digest(panel),"green":panel["failures"]==0,
 "symmetry_digest":valid_digest(symmetry) and symmetry["digest"]==panel["symmetry_transport"]["digest"],
 "symmetry_scope":symmetry["direct_supports"]+symmetry["transported_supports"]==39208
                  and symmetry["maximum_transport_depth"]<=2,
 "pivot_digest":valid_digest(pivots) and pivots["digest"]==panel["pivots"]["digest"],
 "pivot_profile":pivots["degree_counts"]==[1,99,715,715,99,1],
 "byte_digests":all(sha(paths[key])==panel[key]["sha256"] for key in paths),
 "Groebner":grows==5666 and dict(profiles)=={1:20,2:4235,3:1009,4:358,5:43,6:1},
 "supports":[support_counts[i] for i in range(6)]==[1,119,1918,9450,17325,10395],
 "kernels":[kernel_counts[i] for i in range(6)]==[0,20,1203,8735,17226,10394],
 "triangular":triangular,"sample_reconstruction":sample_zero}
print(json.dumps({"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"panel_digest":panel["digest"]},sort_keys=True))
raise SystemExit(any(not x for x in checks.values()))
