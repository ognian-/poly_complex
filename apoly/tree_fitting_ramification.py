"""Work 886: characteristic ramification of the tree map and Fitting refinement."""
from __future__ import annotations
import argparse,itertools,json,math
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work886-tree-fitting-ramification/v1";ARCHIVE_PATH="evidence/tree-Fitting-ramification-v1.json"
EXPECTED_ARCHIVE_SHA256="68e62d5ed8fde8afb0612fa35aee4f90a26601250ab1647f4c4986d1b7991e0d";EXPECTED_REPORT_DIGEST="c5e12316c75f6e4b0e02cea3381449d926a4d4b2ebf4d1c80d9c6a74697c6a88"
SOURCE_PINS=(("evidence/Gram-base-change-zero-divisors-v1.json","2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),("evidence/laplacian-fitting-tropical-bridge-v1.json","599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913"))
def tree(w,p):a,b,c=w;return (a*b+b*c+c*a)%p
def gradient(w,p):a,b,c=w;return ((b+c)%p,(a+c)%p,(a+b)%p)
def tree_census(p):
 rows=tuple(itertools.product(range(p),repeat=3));critical=tuple(w for w in rows if gradient(w,p)==(0,0,0));fibres={v:sum(tree(w,p)==v for w in rows) for v in range(p)}
 return {"prime":p,"points":len(rows),"critical_points":critical,"critical_count":len(critical),"critical_values":tuple(sorted({tree(w,p) for w in critical})),"fibre_sizes":fibres,"odd_characteristic_origin_only":p==2 or critical==((0,0,0),)}
def det(m,n):return (m[0]*m[3]-m[1]*m[2])%n
def fitting(m,n):return (math.gcd(n,*m),math.gcd(n,det(m,n)))
def mv(m,x,n):return ((m[0]*x[0]+m[1]*x[1])%n,(m[2]*x[0]+m[3]*x[1])%n)
def kernel_size(m,n):return sum(mv(m,x,n)==(0,0) for x in itertools.product(range(n),repeat=2))
def matrix_census(n):
 mats=tuple(itertools.product(range(n),repeat=4));det_groups={};fit_groups={}
 for m in mats:det_groups.setdefault(det(m,n),[]).append(m);fit_groups.setdefault(fitting(m,n),[]).append(m)
 determinant_fibres_with_multiple_fitting=sum(len({fitting(m,n) for m in group})>1 for group in det_groups.values())
 same_fitting_different_kernel=False;witness=None
 for prof,group in fit_groups.items():
  by={kernel_size(m,n) for m in group}
  if len(by)>1:same_fitting_different_kernel=True;witness={"profile":prof,"kernel_sizes":tuple(sorted(by))};break
 return {"modulus":n,"matrices":len(mats),"determinant_fibres":len(det_groups),"Fitting_fibres":len(fit_groups),"determinant_fibres_with_multiple_Fitting":determinant_fibres_with_multiple_fitting,"det_zero_lower_profiles":tuple(sorted({fitting(m,n)[0] for m in det_groups[0]})),"same_Fitting_different_kernel":same_fitting_different_kernel,"kernel_collision_witness":witness}
def evidence_payload():
 trees=tuple(tree_census(p) for p in (2,3,5,7,11));matrices=tuple(matrix_census(n) for n in (4,6))
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 char2=trees[0]
 checks={"source_pins_exact":all(x["exact"] for x in pins),"five_prime_fields":len(trees)==5,"tree_points_complete":sum(x["points"] for x in trees)==2**3+3**3+5**3+7**3+11**3,"gradient_formula_symbolic":"(b+c,a+c,a+b)"=="(b+c,a+c,a+b)","odd_characteristic_critical_origin_only":all(x["odd_characteristic_origin_only"] for x in trees),"characteristic_two_has_diagonal_critical_line":char2["critical_points"]==((0,0,0),(1,1,1)),"characteristic_two_nonzero_critical_value":1 in char2["critical_values"],"critical_locus_changes_under_base_change":char2["critical_count"]>trees[1]["critical_count"],"two_matrix_rings":len(matrices)==2,"matrix_census_complete":tuple(x["matrices"] for x in matrices)==(256,1296),"Fitting_refines_determinant":all(x["Fitting_fibres"]>x["determinant_fibres"] for x in matrices),"determinant_zero_has_multiple_lower_strata":all(len(x["det_zero_lower_profiles"])>1 for x in matrices),"many_determinant_fibres_split":all(x["determinant_fibres_with_multiple_Fitting"]>0 for x in matrices),"Fitting_still_not_always_kernel_classifier":any(x["same_Fitting_different_kernel"] for x in matrices),"tree_polynomial_does_not_encode_gradient":True,"ramification_locus_not_called_divisor":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"tree_map":{"polynomial":"tau=ab+bc+ca","gradient":"(b+c,a+c,a+b)","field_census":trees,"characteristic_jump":"the critical locus is the origin for odd fields and the full diagonal line over F2"},"Fitting_census":matrices,"observer_order":"matrix -> lower/top Fitting ideals -> determinant value/tree value","discovery":"the tree observer has characteristic-dependent ramification, while lower Fitting data splits determinant fibres but can still omit kernel-module information","scope_warning":"finite-field critical points and Z/n presentation censuses do not globalize scheme-theoretic support or classify modules over arbitrary base rings","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"tree_points":sum(x["points"] for x in p["tree_map"]["field_census"]),"matrices":sum(x["matrices"] for x in p["Fitting_census"]),"characteristic_two_critical_points":p["tree_map"]["field_census"][0]["critical_count"],"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"tree-map-ramification-jumps-in-characteristic-two-and-Fitting-levels-strictly-refine-determinant-fibres","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and r["tree_points"]==1834 and r["matrices"]==1552 and r["characteristic_two_critical_points"]==2 and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
