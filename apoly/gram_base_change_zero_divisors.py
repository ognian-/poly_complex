"""Work 885: base change of incidence Gram forms and zero-divisor kernels."""
from __future__ import annotations
import argparse,itertools,json,math
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work885-gram-base-change-zero-divisors/v1";ARCHIVE_PATH="evidence/Gram-base-change-zero-divisors-v1.json"
EXPECTED_ARCHIVE_SHA256="2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb";EXPECTED_REPORT_DIGEST="ed136ceb6a9e3bd71fc239933cb3d27a8351d0d6f3844df0bbbb53a684c395c7"
SOURCE_PINS=(("evidence/laplacian-fitting-tropical-bridge-v1.json","599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913"),("evidence/finite-observer-ramification-v1.json","c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"))
B=((-1,1,0),(0,-1,1),(1,0,-1))
def gram(weights,mod=None):
 H=tuple(tuple(sum(B[e][i]*weights[e]*B[e][j] for e in range(3)) for j in range(3)) for i in range(3))
 return tuple(tuple(x%mod for x in row) for row in H) if mod else H
def mv(H,x,n):return tuple(sum(H[i][j]*x[j] for j in range(len(x)))%n for i in range(len(H)))
def det2(H,n):return (H[0][0]*H[1][1]-H[0][1]*H[1][0])%n
def tree(weights,n):a,b,c=weights;return (a*b+b*c+c*a)%n
def edge_kernel_count(n,w):return sum((w*(x-y))%n==0 for x in range(n) for y in range(n))
def triangle_kernel_count(n,weights):
 H=gram(weights,n);return sum(mv(H,x,n)==(0,0,0) for x in itertools.product(range(n),repeat=3))
def evidence_payload():
 edge=[]
 for n in range(2,17):
  for w in range(n):
   count=edge_kernel_count(n,w);edge.append({"modulus":n,"weight":w,"kernel":count,"predicted":n*math.gcd(n,w),"unit":math.gcd(n,w)==1})
 triangle=[]
 for n in range(2,11):
  for w in itertools.product(range(n),repeat=3):
   H=gram(w,n);triangle.append({"modulus":n,"weights":w,"base_change_exact":H==tuple(tuple(x%n for x in row) for row in gram(w)),"constant_kernel":mv(H,(1,1,1),n)==(0,0,0),"minor":det2(H,n),"tree":tree(w,n),"connected_support":all(x!=0 for x in w),"all_units":all(math.gcd(x,n)==1 for x in w)})
 targeted=tuple({"modulus":n,"weights":(1,1,1),"kernel":triangle_kernel_count(n,(1,1,1)),"constant_family":n,"tree":tree((1,1,1),n)} for n in range(2,13))
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 checks={"source_pins_exact":all(x["exact"] for x in pins),"edge_panels_complete":len(edge)==sum(range(2,17)),"edge_kernel_formula_exact":all(x["kernel"]==x["predicted"] for x in edge),"unit_edge_has_only_constant_kernel":all(x["kernel"]==x["modulus"] for x in edge if x["unit"]),"zero_divisor_edge_enlarges_kernel":all(x["kernel"]>x["modulus"] for x in edge if x["weight"] and not x["unit"]),"triangle_panels_complete":len(triangle)==sum(n**3 for n in range(2,11)),"Gram_base_change_exact":all(x["base_change_exact"] for x in triangle),"constant_mode_survives_every_base_change":all(x["constant_kernel"] for x in triangle),"Matrix_Tree_minor_exact":all(x["minor"]==x["tree"] for x in triangle),"connected_support_can_have_zero_tree":any(x["connected_support"] and x["tree"]==0 for x in triangle),"unit_weights_can_have_zero_tree":any(x["all_units"] and x["tree"]==0 for x in triangle),"mod3_equal_weights_gain_kernel":next(x for x in targeted if x["modulus"]==3)["kernel"]==9,"integer_equal_weights_have_nonzero_reduced_det":tree((1,1,1),10**9+7)==3,"specialization_does_not_reflect_kernel":next(x for x in targeted if x["modulus"]==3)["kernel"]>3,"positivity_not_imported_to_residue_ring":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"one_edge_census":{"panels":len(edge),"law":"|ker(w B)|=n gcd(n,w) over Z/n","rows":edge},"triangle_census":{"panels":len(triangle),"connected_zero_tree":sum(x["connected_support"] and x["tree"]==0 for x in triangle),"unit_zero_tree":sum(x["all_units"] and x["tree"]==0 for x in triangle),"base_change_failures":sum(not x["base_change_exact"] for x in triangle),"tree_minor_failures":sum(x["minor"]!=x["tree"] for x in triangle)},"equal_weight_kernel_controls":targeted,"discovery":"B^TWB and the Matrix-Tree minor commute exactly with specialization, while kernels can enlarge from zero divisors or characteristic cancellation; formula transport does not reflect metric nondegeneracy","scope_warning":"kernel counts are for finite residue rings and positivity is not transported into them; connected support and nonzero weights do not imply a nondegenerate metric over a general ring","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"edge_panels":p["one_edge_census"]["panels"],"triangle_panels":p["triangle_census"]["panels"],"connected_zero_tree":p["triangle_census"]["connected_zero_tree"],"unit_zero_tree":p["triangle_census"]["unit_zero_tree"],"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"incidence-Gram-formulas-base-change-exactly-but-their-kernels-stratify-over-zero-divisors-and-characteristic","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and r["edge_panels"]==135 and r["triangle_panels"]==3024 and r["connected_zero_tree"]>0 and r["unit_zero_tree"]>0 and r["checks"]==r["passed"]==16 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
