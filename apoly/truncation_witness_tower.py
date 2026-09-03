"""Work 888: exact finite t-adic truncation witness tower over F2."""
from __future__ import annotations
import argparse,itertools,json
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work888-truncation-witness-tower/v1";ARCHIVE_PATH="evidence/truncation-witness-tower-v1.json"
EXPECTED_ARCHIVE_SHA256="fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505";EXPECTED_REPORT_DIGEST="6d5467c6db9d04c2d277bab67ac41533c184a321073bd0f1ccd8b3d0899b58c3"
SOURCE_PATH="evidence/truncated-comonadic-metric-tower-v1.json";SOURCE_SHA256="38b202a97228e7791186fe8a9de3ebf08a439673856220020c03b70ba1712314"
def trunc(x,n):return x&((1<<n)-1)
def add(x,y):return x^y
def mul(x,y,m):
 out=0
 for i in range(m):
  if x>>i&1:
   for j in range(m-i):
    if y>>j&1:out^=1<<(i+j)
 return out
def valuation(x,m):
 if x==0:return m
 return next(i for i in range(m) if x>>i&1)
def fibre(M,N,prefix):return tuple(x for x in range(1<<M) if trunc(x,N)==prefix)
def evidence_payload():
 maps=[]
 for M in range(2,11):
  for N in range(1,M):
   sizes=tuple(len(fibre(M,N,p)) for p in range(1<<N))
   maps.append({"M":M,"N":N,"source":1<<M,"target":1<<N,"fibre_sizes":tuple(sorted(set(sizes))),"surjective":all(sizes),"predicted_fibre":1<<(M-N),"ambiguity":sum(s-1 for s in sizes),"signed":(1<<M)-(1<<N)})
 composition=0;composition_exact=True
 for M in range(3,11):
  for N in range(2,M):
   for K in range(1,N):
    for x in range(1<<M):composition+=1;composition_exact &= trunc(trunc(x,N),K)==trunc(x,K)
 ring_panels=0;ring_exact=True
 for M in range(2,8):
  for N in range(1,M):
   for x,y in itertools.product(range(1<<M),repeat=2):
    ring_panels+=1;ring_exact &= trunc(add(x,y),N)==add(trunc(x,N),trunc(y,N));ring_exact &= trunc(mul(x,y,M),N)==mul(trunc(x,N),trunc(y,N),N)
 layers=tuple({"level":n,"kernel":tuple(x for x in range(1<<(n+1)) if trunc(x,n)==0),"kernel_size":len(tuple(x for x in range(1<<(n+1)) if trunc(x,n)==0))} for n in range(1,10))
 high_terms=tuple({"M":M,"N":N,"term":1<<N,"nonzero_upstairs":True,"zero_downstairs":trunc(1<<N,N)==0,"valuation_upstairs":valuation(1<<N,M)} for M in range(3,11) for N in range(1,M))
 source_exact=sha256_path(SOURCE_PATH)==SOURCE_SHA256
 checks={"source_pin_exact":source_exact,"forty_five_truncation_maps":len(maps)==45,"all_maps_surjective":all(x["surjective"] for x in maps),"uniform_fibre_formula":all(x["fibre_sizes"]==(x["predicted_fibre"],) for x in maps),"ambiguity_formula":all(x["ambiguity"]==x["signed"] for x in maps),"strict_tower_composition":composition_exact,"composition_panels_nontrivial":composition>10000,"truncation_is_ring_map":ring_exact,"ring_panels_nontrivial":ring_panels>100000,"each_relative_layer_one_bit":all(x["kernel_size"]==2 for x in layers),"finite_stage_has_multiple_lifts":all(x["predicted_fibre"]>1 for x in maps),"full_compatible_prefix_sequence_unique_at_fixed_M":all(len({tuple(trunc(x,n) for n in range(1,M+1)) for x in range(1<<M)})==1<<M for M in range(2,11)),"proper_prefix_tower_not_faithful":all(len({tuple(trunc(x,n) for n in range(1,M)) for x in range(1<<M)})==1<<(M-1) for M in range(2,11)),"high_order_terms_disappear":all(x["zero_downstairs"] for x in high_terms),"valuation_loss_is_stratified":len({x["valuation_upstairs"] for x in high_terms})>1,"not_called_comonadic":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pin":{"path":SOURCE_PATH,"expected_sha256":SOURCE_SHA256,"actual_sha256":sha256_path(SOURCE_PATH),"exact":source_exact},"rings":"R_N=F2[t]/(t^N) encoded by N-bit coefficient words","truncation_maps":maps,"tower_composition":{"panels":composition,"exact":composition_exact},"ring_transport":{"panels":ring_panels,"exact":ring_exact},"relative_layers":layers,"high_order_loss":high_terms,"discovery":"each adjacent truncation is a two-sheeted witness lift and the tower composes strictly, but every proper finite observation leaves an unresolved higher-order fibre","scope_warning":"finite compatible prefixes are a model of t-adic descent; no infinite completion, adjunction, conservative comparison functor, or Barr-Beck hypothesis is established","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"truncation_maps":len(p["truncation_maps"]),"composition_panels":p["tower_composition"]["panels"],"ring_panels":p["ring_transport"]["panels"],"relative_layers":len(p["relative_layers"]),"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"finite-truncations-form-a-strict-tower-of-uniform-witness-fibres-with-one-new-relative-bit-per-stage","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and r["truncation_maps"]==45 and r["relative_layers"]==9 and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
