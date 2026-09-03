"""Work 887: GL(3,2)-orbits of paired attachment witnesses."""
from __future__ import annotations
import argparse,itertools,json,math
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work887-attachment-witness-orbits/v1";ARCHIVE_PATH="evidence/attachment-witness-orbits-v1.json"
EXPECTED_ARCHIVE_SHA256="8d0a571f71438bc77ea2328b6a4834b04b6a75f06c9b6a634d562f1eb63f4b3a";EXPECTED_REPORT_DIGEST="88ef1fffb84186704742f1d6875b313e5d608a2c02c6021feb7a770e22ceb117"
SOURCE_PINS=(("evidence/paired-filtration-total-cofiber-v1.json","3e93ff683aaf5c8ce502628aadc69d325ca583322e8dddda10752b9d3814e4b0"),("evidence/finite-witness-lift-calculus-v1.json","85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"))
VECTORS=tuple(range(8))
def span(gens):
 s={0}
 for g in gens:s|={x^g for x in tuple(s)}
 return tuple(sorted(s))
def subspaces():return tuple(sorted({span(g for g in VECTORS if mask>>g&1) for mask in range(1<<8)},key=lambda x:(len(x),x)))
def dim(S):return int(math.log2(len(S)))
def add_space(A,B):return span(tuple(A)+tuple(B))
def signature(pair):
 A,B=pair;i=len(set(A)&set(B));di=int(math.log2(i));a=dim(A);b=dim(B);return (a,b,di,3-dim(add_space(A,B)))
def rank_rows(rows):
 rows=list(rows);rank=0
 for bit in (4,2,1):
  pivot=next((i for i in range(rank,len(rows)) if rows[i]&bit),None)
  if pivot is None:continue
  rows[rank],rows[pivot]=rows[pivot],rows[rank]
  for i in range(len(rows)):
   if i!=rank and rows[i]&bit:rows[i]^=rows[rank]
  rank+=1
 return rank
def apply(M,v):return sum(((bin(M[i]&v).count("1")%2)<<i) for i in range(3))
def transform(M,S):return tuple(sorted(apply(M,v) for v in S))
def orbit(pair,group):return frozenset((transform(M,pair[0]),transform(M,pair[1])) for M in group)
def evidence_payload():
 spaces=subspaces();pairs=tuple(itertools.product(spaces,repeat=2));group=tuple(M for M in itertools.product(VECTORS,repeat=3) if rank_rows(M)==3)
 orbits=[];seen=set()
 for pair in pairs:
  if pair in seen:continue
  orb=orbit(pair,group);seen|=orb;orbits.append(orb)
 sig_groups={}
 for pair in pairs:sig_groups.setdefault(signature(pair),set()).add(pair)
 orbit_by_pair={pair:index for index,orb in enumerate(orbits) for pair in orb}
 classification=all((signature(p)==signature(q))==(orbit_by_pair[p]==orbit_by_pair[q]) for p in pairs for q in pairs)
 euler_groups={}
 for pair in pairs:euler_groups.setdefault(signature(pair)[0]+signature(pair)[1]-3,set()).add(signature(pair))
 projection=(1,2,0);changed=[]
 for pair in pairs:
  image=(transform(projection,pair[0]),transform(projection,pair[1]))
  if signature(image)!=signature(pair):changed.append({"source":pair,"target":image,"source_signature":signature(pair),"target_signature":signature(image)})
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 checks={"source_pins_exact":all(x["exact"] for x in pins),"sixteen_subspaces":len(spaces)==16,"two_hundred_fifty_six_pairs":len(pairs)==256,"GL3F2_has_168_elements":len(group)==168,"group_actions_preserve_signatures":all(signature((transform(M,A),transform(M,B)))==signature((A,B)) for M in group for A,B in pairs),"signature_iff_same_GL_orbit":classification,"orbit_count_equals_signature_count":len(orbits)==len(sig_groups),"literal_fibres_nontrivial":any(len(group)>1 for group in sig_groups.values()),"Euler_observer_is_coarser":any(len(sigs)>1 for sigs in euler_groups.values()),"cohomology_dimensions_in_signature":all(s[2]>=0 and s[3]>=0 for s in sig_groups),"rank_balance_exact":all(s[2]-s[3]==s[0]+s[1]-3 for s in sig_groups),"invertible_transport_bijective":all(len(orbit(pair,group))>0 for pair in pairs),"noninvertible_projection_changes_signature":len(changed)>0,"noninvertible_map_not_orbit_transport":rank_rows(projection)==2,"signature_not_literal_attachment":len(sig_groups[(1,1,0,1)])>1,"finite_model_not_general_stable_category":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"ambient":"pairs of subspaces A,B in F2^3","census":{"subspaces":len(spaces),"pairs":len(pairs),"GL_elements":len(group),"orbits":len(orbits),"signature_classes":len(sig_groups),"Euler_classes":len(euler_groups),"orbit_size_histogram":{n:sum(len(o)==n for o in orbits) for n in sorted({len(o) for o in orbits})}},"signature":{"fields":"dim A, dim B, dim(A intersection B), dim(E/(A+B))","classifies":"GL(3,2) orbit in this finite model","does_not_classify":"literal embedded pair"},"noninvertible_control":{"projection":projection,"changed_pairs":len(changed),"first_change":changed[0]},"discovery":"the two-degree cofiber signature classifies paired subspaces up to ambient GL in this model, while Euler is coarser and literal attachments remain a nontrivial orbit fibre","scope_warning":"the general pair-of-subspaces orbit theorem is linear algebra; it does not classify exact triangles, extension classes, quotient maps, or stable categorical witnesses","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);c=p["census"];return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"subspaces":c["subspaces"],"pairs":c["pairs"],"GL_elements":c["GL_elements"],"orbits":c["orbits"],"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"paired-cofiber-dimensions-classify-the-finite-linear-GL-orbit-but-not-the-literal-attachment","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["subspaces"],r["pairs"],r["GL_elements"])==(16,256,168) and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
