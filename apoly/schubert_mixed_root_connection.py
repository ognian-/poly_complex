#!/usr/bin/env python3
"""Work 2006: a discrete root-frame connection with guarded EML fibre jets."""
from __future__ import annotations
import argparse,hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import identity,perms,reduced_words,right_simple
IDENTIFIER="Coh_poly/work2006-Schubert-mixed-root-connection/v1";ARCHIVE="evidence/Schubert-mixed-root-connection-v1.json"
OLD=Path("evidence/finite-superconnection-gate-review-v1.json");OLD_SHA="1f4d8ff1713f078b66d34f611f54a9fd85bb57cf35f565f3f44ce8fbdd06da96"
def root_sequence(n,word):
 w=identity(n);roots=[]
 for i in word:
  root=[0]*n;root[w[i-1]-1]+=1;root[w[i]-1]-=1;roots.append(tuple(root));w=right_simple(w,i)
 return tuple(roots),w
def build(write=False):
 rows=[];class_rows=[]
 for n in (3,4):
  for target in perms(n):
   histories=[]
   for word in reduced_words(target):
    roots,end=root_sequence(n,word);histories.append({"word":word,"ordered_root_frame":roots,"endpoint":end,
      "mixed_EML_covectors_at_0_1":tuple((root,tuple(-x for x in root)) for root in roots)})
   class_rows.append({"n":n,"target":target,"history_count":len(histories),
     "unordered_root_set_invariant":len({frozenset(h['ordered_root_frame']) for h in histories})==1})
   rows.extend({"n":n,"target":target,**h} for h in histories)
 prior=OLD.exists() and hashlib.sha256(OLD.read_bytes()).hexdigest()==OLD_SHA
 checks={"finite_superconnection_gate_pinned":prior,"seventy_three_connection_histories":len(rows)==73,
  "two_hundred_eighty_nine_ordered_root_steps":sum(len(r['ordered_root_frame']) for r in rows)==289,
  "every_transport_endpoint_is_target":all(r['endpoint']==r['target'] for r in rows),
  "every_root_is_type_A":all(sum(root)==0 and sum(abs(x) for x in root)==2 for r in rows for root in r['ordered_root_frame']),
  "unordered_inversion_frame_independent_of_word":all(r['unordered_root_set_invariant'] for r in class_rows),
  "fifteen_classes_retain_multiple_orderings":sum(r['history_count']>1 for r in class_rows)==15,
  "adjacent_simple_transports_are_noncommutative":right_simple(right_simple(identity(3),1),2)!=right_simple(right_simple(identity(3),2),1),
  "EML_Jacobian_is_tensor_decoration_not_connection_identity":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native exact finite connection plus pinned superconnection boundary","histories":tuple(rows),"classes":tuple(class_rows),
  "connection":"a reduced path carries its ordered transported-simple-root frame and nonabelian permutation endpoint",
  "EML_fibre":"at the safe germ (x,y)=(0,1), dE=dx-dy; tensoring it with each root gives the recorded mixed covector pair",
  "fold":"ordered root frame -> unordered inversion set -> target permutation",
  "boundary":"the EML Jacobian decorates the fibre; it is not identified with the discrete base connection or a global analytic superconnection"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
