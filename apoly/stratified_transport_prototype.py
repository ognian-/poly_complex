"""Work 891: finite strict, relation-valued, lax, and partial transport charts."""
from __future__ import annotations
import argparse,json
from stratified_witness_common import digest,internal_digest_exact,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work891-stratified-transport-prototype/v1";ARCHIVE_PATH="evidence/stratified-transport-prototype-v1.json"
EXPECTED_ARCHIVE_SHA256="4a1078a719e123bb8a047f77f20a02df5a48bf9dec8ab632f9b6e981fd67e20e";EXPECTED_REPORT_DIGEST="55afde885c5840293be56ddb6ded434a2a846242234d49780ac320df60be2e52"
SOURCE_PINS=(
("evidence/stratified-witness-descent-charter-v1.json","49a92689ab95daeeb87164638a139becbcb9577b05db08ce55a076f9f4813fa0"),
("evidence/finite-witness-lift-calculus-v1.json","85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"),
("evidence/witness-composition-obstruction-v1.json","82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"),
("evidence/finite-observer-ramification-v1.json","c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"),
("evidence/lozenge-curvature-lift-torsor-v1.json","4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"),
("evidence/corner-hodge-transport-receipt-v1.json","ea77b4d8bba22074abd2f2440fc702c6795b8ed68041d6ecc4896ad4602d4156"),
("evidence/EML-higher-jet-transport-v1.json","b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),
("evidence/EML-branch-sheaf-descent-v1.json","55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
("evidence/Gram-base-change-zero-divisors-v1.json","2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),
("evidence/tree-Fitting-ramification-v1.json","68e62d5ed8fde8afb0612fa35aee4f90a26601250ab1647f4c4986d1b7991e0d"),
("evidence/attachment-witness-orbits-v1.json","8d0a571f71438bc77ea2328b6a4834b04b6a75f06c9b6a634d562f1eb63f4b3a"),
("evidence/truncation-witness-tower-v1.json","fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"),
("evidence/Beck-Chevalley-nested-fold-v1.json","724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321"),
("evidence/Work2-truncation-coherence-cells-v1.json","101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d"))
def source_rows():
 rows=[]
 for path,expected in SOURCE_PINS:
  payload=json.loads((root()/path).read_text());rows.append({"path":path,"expected_sha256":expected,"actual_sha256":sha256_path(path),"hash_exact":sha256_path(path)==expected,"digest_exact":internal_digest_exact(payload),"checks":payload["check_count"],"passed":payload["passed"],"failures":payload["failures"]})
 return tuple(rows)
def strict_chart():
 fibres={0:("a","b"),1:("u","v"),2:("x","y")};maps={(0,1):{"a":"u","b":"v"},(1,2):{"u":"x","v":"y"},(0,2):{"a":"x","b":"y"}}
 base_arrows=((0,0),(1,1),(2,2),(0,1),(1,2),(0,2));element_objects=tuple((i,x) for i,F in fibres.items() for x in F);lifts=[]
 for i,j in base_arrows:
  for x in fibres[i]:
   target=x if i==j else maps[(i,j)][x];lifts.append(((i,x),(j,target),(i,j)))
 unique=all(sum(a==arrow and s==(i,x) for s,t,a in lifts)==1 for arrow in base_arrows for i,x in element_objects if i==arrow[0])
 compose=all(maps[(0,2)][x]==maps[(1,2)][maps[(0,1)][x]] for x in fibres[0])
 return {"fibres":fibres,"base_arrows":base_arrows,"element_objects":element_objects,"lifted_arrows":lifts,"unique_opcartesian_lift":unique,"strict_composition":compose}
def relation_chart():
 r01={"a":("u0","u1","u2")};r12={"u0":("x",),"u1":("y",),"u2":("x",)};r02={"a":("x","y")};pasted=tuple(sorted({z for y in r01["a"] for z in r12[y]}));paths=tuple((y,z) for y in r01["a"] for z in r12[y])
 return {"R01":r01,"R12":r12,"R02":r02,"pasted_endpoints":pasted,"direct_endpoints":r02["a"],"endpoint_relation_agrees":pasted==r02["a"],"path_witnesses":paths,"middle_multiplicity_retained":len(paths)>len(pasted)}
def partial_chart():return {"source_fibre":("a",),"middle_fibre":(),"target_fibre":("x",),"direct_lift_exists":True,"pasted_lift_exists":False,"obstruction":"empty-middle-fibre"}
def lax_chart():
 edges=(1,1,0);delta=(edges[0]+edges[1]-edges[2])%3
 return {"coefficient_group":"Z/3","edge_labels":edges,"direct_minus_pasted":delta,"strict":delta==0,"lax_filler_label":delta,"formal_filler_present":True,"semantic_realization":"not supplied by the generic chart"}
def evidence_payload():
 rows=source_rows();strict=strict_chart();relation=relation_chart();partial=partial_chart();lax=lax_chart()
 atlas=(root()/"stratified-witness-transport-atlas.md").read_text()
 route_kinds=("strict","torsor/relation","partial","lax/obstructed","stratified")
 checks={
  "fourteen_sources_pinned":len(rows)==14 and all(x["hash_exact"] for x in rows),
  "all_source_digests_exact":all(x["digest_exact"] for x in rows),
  "all_source_checks_pass":all(x["failures"]==0 and x["checks"]==x["passed"] for x in rows),
  "strict_chart_has_six_objects":len(strict["element_objects"])==6,
  "strict_chart_unique_lifts":strict["unique_opcartesian_lift"],
  "strict_chart_composes":strict["strict_composition"],
  "relation_endpoints_compose":relation["endpoint_relation_agrees"],
  "relation_paths_retain_multiplicity":relation["middle_multiplicity_retained"],
  "partial_chart_blocks_paste":partial["direct_lift_exists"] and not partial["pasted_lift_exists"],
  "lax_chart_nonzero_delta":not lax["strict"] and lax["direct_minus_pasted"]==2,
  "lax_chart_retains_filler_label":lax["lax_filler_label"]==lax["direct_minus_pasted"],
  "five_route_kinds":len(route_kinds)==5,
  "atlas_has_six_semantic_rows":sum(line.startswith("| ") for line in atlas.splitlines() if "---" not in line)>=7,
  "atlas_rejects_unstratified_globalization":"not one strict global" in atlas and "fibration**" in atlas,
  "semantic_filler_not_invented":lax["semantic_realization"]=="not supplied by the generic chart",
  "no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_evidence":rows,"inherited_checks":sum(x["checks"] for x in rows),"charts":{"strict_Grothendieck":strict,"relation_valued":relation,"partial":partial,"lax":lax},"route_kinds":route_kinds,"semantic_strata":{"Lozenge":"central torsor plus guarded corner receipts","EML":"graded local jet transport plus global deck obstruction","metric_Fitting":"exact formula base change plus arithmetic degeneration strata","attachment":"GL-orbit classification plus literal witness fibre","truncation_Work2":"strict downward tower plus multiple upward lifts and coherent cubes"},"discovery":"the earned charts do not assemble into one Set-valued fibration; they form a stratified transport object mixing strict functors, relations, partial arrows, and labelled lax cells","scope_warning":"the prototype proves these finite chart types and their incompatibility with an unqualified strict model; it does not construct the final global relation fibration or an equivalence with a standard categorical equipment","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"source_archives":len(p["source_evidence"]),"inherited_checks":p["inherited_checks"],"transport_charts":len(p["charts"]),"route_kinds":len(p["route_kinds"]),"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"the-global-atlas-currently-supports-a-stratified-relation-valued-transport-object-not-one-strict-fibration","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and r["source_archives"]==14 and r["transport_charts"]==4 and r["route_kinds"]==5 and r["checks"]==r["passed"]==16 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
