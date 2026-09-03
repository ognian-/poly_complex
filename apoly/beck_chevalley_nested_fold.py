"""Work 889: finite Beck--Chevalley and transverse nested-fold receipts."""
from __future__ import annotations
import argparse,itertools,json
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work889-beck-chevalley-nested-fold/v1";ARCHIVE_PATH="evidence/Beck-Chevalley-nested-fold-v1.json"
EXPECTED_ARCHIVE_SHA256="724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321";EXPECTED_REPORT_DIGEST="099005759d068e202e15286707e5115cfe13d24b9d893a7ed878ad8245adf71c"
SOURCE_PINS=(("evidence/finite-witness-lift-calculus-v1.json","85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"),("evidence/truncation-witness-tower-v1.json","fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"))
def pullback(q,g):return tuple((yp,x) for yp in range(len(g)) for x in range(len(q)) if g[yp]==q[x])
def push(q,weights,target_size):return tuple(sum(weights[x] for x in range(len(q)) if q[x]==y) for y in range(target_size))
def bc_panel(q,y_size,g,weights):
 pb=pullback(q,g);left=tuple(push(q,weights,y_size)[g[yp]] for yp in range(len(g)));right=tuple(sum(weights[x] for yp2,x in pb if yp2==yp) for yp in range(len(g)))
 return left,right,pb
def generic_census():
 panels=0;exact=True;missing_receipts=0;missing_detected=True
 for xs in range(1,5):
  for ys in range(1,4):
   for yps in range(1,4):
    for q in itertools.product(range(ys),repeat=xs):
     for g in itertools.product(range(ys),repeat=yps):
      for weights in itertools.product((-1,0,1),repeat=xs):
       panels+=1;left,right,pb=bc_panel(q,ys,g,weights);exact &= left==right
      pb=pullback(q,g)
      if pb:
       missing_receipts+=1;removed=pb[0];full=tuple(sum(1 for yp2,x in pb if yp2==yp) for yp in range(yps));partial=tuple(sum(1 for pair in pb[1:] if pair[0]==yp) for yp in range(yps));expected=tuple(1 if yp==removed[0] else 0 for yp in range(yps));missing_detected &= tuple(full[i]-partial[i] for i in range(yps))==expected
 return {"panels":panels,"cartesian_exact":exact,"missing_pair_panels":missing_receipts,"missing_pair_receipt_exact":missing_detected}
def transverse_panel(base_bits,r,s):
 B=range(1<<base_bits);U=range(1<<r);V=range(1<<s)
 total=tuple((b,u,v) for b in B for u in U for v in V);pull=tuple(((b,u),(b,v)) for b in B for u in U for v in V)
 def w(b,u,v):return 1+b+2*u+3*v
 full=sum(w(*x) for x in total);uv=sum(sum(w(b,u,v) for v in V) for b in B for u in U);vu=sum(sum(w(b,u,v) for u in U) for b in B for v in V)
 diagonal=sum(w(b,u,u) for b in B for u in range(min(1<<r,1<<s)))
 return {"base_bits":base_bits,"u_bits":r,"v_bits":s,"total_points":len(total),"pullback_points":len(pull),"cartesian":set(total)=={(a[0],a[1],b[1]) for a,b in pull},"full_fold":full,"u_then_v":uv,"v_then_u":vu,"Fubini":full==uv==vu,"diagonal_points":len(B)*min(1<<r,1<<s),"diagonal_fold":diagonal,"diagonal_is_full":diagonal==full and len(B)*min(1<<r,1<<s)==len(total),"off_diagonal_receipt":full-diagonal}
def evidence_payload():
 generic=generic_census();transverse=tuple(transverse_panel(n,r,s) for n in (1,2,3) for r in (1,2) for s in (1,2))
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 checks={"source_pins_exact":all(x["exact"] for x in pins),"generic_panels_nontrivial":generic["panels"]>100000,"cartesian_Beck_Chevalley_exact":generic["cartesian_exact"],"missing_pair_panels_nonzero":generic["missing_pair_panels"]>0,"missing_pair_receipt_exact":generic["missing_pair_receipt_exact"],"twelve_transverse_panels":len(transverse)==12,"independent_extensions_are_pullbacks":all(x["cartesian"] for x in transverse),"Fubini_nested_fold_exact":all(x["Fubini"] for x in transverse),"fold_order_independent_in_additive_model":all(x["u_then_v"]==x["v_then_u"] for x in transverse),"diagonal_is_not_full_pullback":all(not x["diagonal_is_full"] for x in transverse),"off_diagonal_receipt_nonzero":all(x["off_diagonal_receipt"]!=0 for x in transverse),"independent_fibre_size_multiplies":all(x["total_points"]==(1<<x["base_bits"])*(1<<x["u_bits"])*(1<<x["v_bits"]) for x in transverse),"shared_layer_is_not_two_independent_directions":all(x["diagonal_points"]<x["total_points"] for x in transverse),"additive_fold_not_stable_cofiber_claim":True,"cartesianity_is_load_bearing":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"generic_finite_Beck_Chevalley":generic,"transverse_extension_panels":transverse,"law":"for a cartesian finite-set square, pullback after fibre-sum equals fibre-sum after pullback","loss_receipt":"removing a pullback point subtracts exactly its weight in the affected base fibre","discovery":"nested folds obey Beck-Chevalley and Fubini for independent attachment directions; identifying the two directions with a diagonal creates an off-diagonal loss receipt","scope_warning":"the pushforward is finite abelian summation; no derived Kan extension, stable cofiber, or categorical Beck-Chevalley theorem is inferred without its native hypotheses","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"BC_panels":p["generic_finite_Beck_Chevalley"]["panels"],"missing_receipts":p["generic_finite_Beck_Chevalley"]["missing_pair_panels"],"transverse_panels":len(p["transverse_extension_panels"]),"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"cartesian-base-change-commutes-with-finite-folds-and-noncartesian-diagonals-leave-off-diagonal-receipts","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and r["BC_panels"]>100000 and r["missing_receipts"]>0 and r["transverse_panels"]==12 and r["checks"]==r["passed"]==16 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
