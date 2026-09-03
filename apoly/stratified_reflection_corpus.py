"""Work 893: blinded stratified-transport corpus and withheld attack deck."""
from __future__ import annotations
import argparse,json,math
from stratified_witness_common import digest,internal_digest_exact,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work893-stratified-reflection-corpus/v1";CORPUS_PATH="evidence/stratified-reflection-corpus-v1.json";ATTACK_PATH="evidence/stratified-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256="328a6b51db1a847b712ab9e4b110cdeee5dc0b44d547505f8bccb38927694646";EXPECTED_ATTACK_SHA256="3dd0cc3756775fd5275b634e13a9ab1a4d765e9257a50c619a53ada9a19fc1aa";EXPECTED_REPORT_DIGEST="4d1c715f4ed43ebf77515bd8adcd6d4e9bd754562ecd3b9ef0d11644bdead74a"
SOURCE_PINS=(
("evidence/stratified-witness-descent-charter-v1.json","49a92689ab95daeeb87164638a139becbcb9577b05db08ce55a076f9f4813fa0"),("evidence/finite-witness-lift-calculus-v1.json","85e02afefb2dc7516d3bf2397df3e1c2a0d7859d9dd2fd125f2b82d32dda7356"),("evidence/witness-composition-obstruction-v1.json","82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"),("evidence/finite-observer-ramification-v1.json","c9ec3f20a97cd72e7a95b3a16d966dd456edd91897d5103d0df2326862194b49"),("evidence/lozenge-curvature-lift-torsor-v1.json","4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"),("evidence/corner-hodge-transport-receipt-v1.json","ea77b4d8bba22074abd2f2440fc702c6795b8ed68041d6ecc4896ad4602d4156"),("evidence/EML-higher-jet-transport-v1.json","b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"),("evidence/EML-branch-sheaf-descent-v1.json","55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),("evidence/Gram-base-change-zero-divisors-v1.json","2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),("evidence/tree-Fitting-ramification-v1.json","68e62d5ed8fde8afb0612fa35aee4f90a26601250ab1647f4c4986d1b7991e0d"),("evidence/attachment-witness-orbits-v1.json","8d0a571f71438bc77ea2328b6a4834b04b6a75f06c9b6a634d562f1eb63f4b3a"),("evidence/truncation-witness-tower-v1.json","fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"),("evidence/Beck-Chevalley-nested-fold-v1.json","724c02605a56400872f897587b4765490e6111034e0c8eedc5943631a3570321"),("evidence/Work2-truncation-coherence-cells-v1.json","101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d"),("evidence/stratified-transport-prototype-v1.json","4a1078a719e123bb8a047f77f20a02df5a48bf9dec8ab632f9b6e981fd67e20e"),("evidence/stratified-obstruction-sieve-v1.json","a066d74ea30f504a5b1b4730b0040beadf25071805cc4d9489be4069d4fdfced"))
GRAMMAR=("affine-integer-relation","kernel-cokernel-index","pullback-cardinality","free-transitive-action","gauge-coboundary","cycle-holonomy","graded-weight-action","direct-versus-pasted-receipt","base-change-naturality","critical-locus-jump","observer-refinement","orbit-signature","tower-fibre-recurrence","homological-degree-shift","coefficient-sensitive-obstruction")
def source_rows():
 rows=[]
 for p,h in SOURCE_PINS:
  data=json.loads((root()/p).read_text());rows.append({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"hash_exact":sha256_path(p)==h,"digest_exact":internal_digest_exact(data),"checks":data["check_count"],"passed":data["passed"]})
 return tuple(rows)
def discovery_rows():
 rows=[]
 def add(family,sort,guard,values):rows.append({"id":f"S{len(rows)+1:03d}","family":family,"sort":sort,"guard":guard,"values":values})
 profiles=((1,),(2,),(0,1),(3,0),(2,1),(0,2,1),(4,0,0),(1,1,1),(2,2),(0,0,3),(3,1,0),(1,0,1,2))
 for counts in profiles:
  A=sum(max(c-1,0) for c in counts);V=sum(c==0 for c in counts);add("A","finite-fibre-profile","basis-valued map",{"domain":sum(counts),"target":len(counts),"left":A,"right":V,"signed":A-V,"profile":counts,"image_rank":sum(c>0 for c in counts)})
 for d in range(1,5):
  for e in range(1,5):
   r=min(d,e,(d+2*e)% (min(d,e)+1));add("B","two-degree-rank-packet","linear map over a field",{"domain":d,"target":e,"left":d-r,"right":e-r,"signed":d-e,"rank":r})
 for g in (2,3,5):
  for base in (1,2,4):
   pulled=base+1;add("C","uniform-action-fibre","free and transitive fibre action",{"group":g,"base":base,"total":g*base,"new_base":pulled,"new_total":g*pulled,"old_fibre":g,"new_fibre":g})
 for n,edges in ((3,(1,1,0)),(5,(1,2,4)),(7,(2,3,1)),(4,(1,1,1)),(6,(2,5,0)),(8,(3,1,7))):add("D","oriented-triangle","cyclic coefficient group",{"modulus":n,"edges":edges,"curvature":(edges[0]+edges[1]-edges[2])%n,"wrong_sign":sum(edges)%n})
 for order in (1,2,3,4):
  for scale in (2,3):add("E","graded-coordinate-action","invertible scalar",{"order":order,"scale":scale,"incoming_weight":scale,"outgoing_denominator":scale**order,"degree":order})
 for n,w in ((4,2),(6,2),(6,3),(8,4),(9,3),(10,5),(12,4),(15,5)):add("F","arithmetic-kernel","cyclic residue ring",{"modulus":n,"weight":w,"gcd":math.gcd(n,w),"kernel":n*math.gcd(n,w),"constant":n})
 for a,b,i,h in ((1,1,0,1),(1,2,1,1),(2,2,1,0),(2,3,2,0),(0,2,0,1),(3,1,1,0),(1,3,1,0),(2,1,0,0)):add("G","attachment-signature","paired subobjects",{"a":a,"b":b,"low":i,"high":h,"index":i-h,"rank_balance":a+b-3})
 for M,N in ((2,1),(3,1),(3,2),(4,1),(4,2),(4,3),(6,2),(6,5)):add("H","truncation-fibre","binary coefficient tower",{"upper":M,"lower":N,"source":2**M,"target":2**N,"fibre":2**(M-N),"relative_rank":M-N})
 for degree,before,after in ((1,1,0),(2,1,0),(2,1,1),(1,2,1),(0,6,0),(1,1,1)):add("I","homological-filler","declared boundary rank",{"degree":degree,"before":before,"after":after,"drop":before-after,"semantic_witness":degree in (0,1) and after==0})
 return tuple(rows)
ATTACKS=("weighted-basis-map-with-zero-column","map-over-semiring-without-kernel-dimension","Euler-equality-without-linearization","nonfree-group-action","free-but-nontransitive-action","variable-fibre-called-torsor","pullback-without-equivariance","global-deck-torsor-despite-holonomy","central-coset-without-square-root-source","nonorthogonal-corner","uniform-jet-weight-at-order-three","finite-jet-called-germ","connected-support-called-nondegenerate","specialization-called-rank-reflecting","determinant-called-Fitting-profile","Fitting-profile-called-module","signature-called-literal-attachment","noninvertible-map-called-orbit-equivalence","finite-prefix-called-completion","diagonal-square-called-cartesian","pairwise-faces-called-cube-coherence","rational-acyclicity-called-integral","formal-filler-called-semantic","blind-search-promotes-itself","shared-numeric-index-identifies-lineages","source-conjecture-imported-as-training-label")
def corpus_payload():
 sources=source_rows();rows=discovery_rows();counts={f:sum(r["family"]==f for r in rows) for f in "ABCDEFGHI"};p={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-corpus/v1"),"source_pins":sources,"inherited_checks":sum(x["checks"] for x in sources),"blinding":{"removed":("work numbers","lineage names","theorem names","intended cross-lineage matches"),"retained":("sorts","guards","coefficient types","maps","witness fields","proof status")},"grammar":GRAMMAR,"rows":rows,"family_counts":counts,"promotion_policy":"review requests only; search output has no theorem status","historical_work_replays":0};p["corpus_digest"]=digest({**p,"corpus_digest":""});return p
def attack_payload():
 p={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-attacks/v1"),"rows":tuple({"id":f"Z{i:03d}","failure_class":x,"withheld":True} for i,x in enumerate(ATTACKS,1)),"visible_to_Work894":False,"release_stage":"Work 895 clean-room reconstruction","historical_work_replays":0};p["attack_digest"]=digest({**p,"attack_digest":""});return p
def corpus_bytes():return payload_bytes(corpus_payload())
def attack_bytes():return payload_bytes(attack_payload())
def build_report(check_committed=False):
 c=corpus_payload();a=attack_payload();cr=corpus_bytes();ar=attack_bytes();ok=not check_committed or ((root()/CORPUS_PATH).exists() and (root()/CORPUS_PATH).read_bytes()==cr and (root()/ATTACK_PATH).exists() and (root()/ATTACK_PATH).read_bytes()==ar);checks={"sixteen_sources":len(c["source_pins"])==16,"source_hashes":all(x["hash_exact"] for x in c["source_pins"]),"source_digests":all(x["digest_exact"] for x in c["source_pins"]),"inherited_checks":c["inherited_checks"]==263,"nine_families":len(c["family_counts"])==9,"rows_complete":len(c["rows"])==81,"row_ids_unique":len({x["id"] for x in c["rows"]})==81,"fifteen_grammar_rules":len(c["grammar"])==15,"twenty_six_attacks":len(a["rows"])==26,"attacks_withheld":all(x["withheld"] for x in a["rows"]) and not a["visible_to_Work894"],"search_nonpromoting":"no theorem status" in c["promotion_policy"],"no_replay":c["historical_work_replays"]==a["historical_work_replays"]==0};passed=sum(checks.values())-int(not ok);failed=sum(not x for x in checks.values())+int(not ok)
 return seal_report({"identifier":IDENTIFIER,"corpus_path":CORPUS_PATH,"corpus_sha256":sha256_bytes(cr),"attack_path":ATTACK_PATH,"attack_sha256":sha256_bytes(ar),"source_archives":len(c["source_pins"]),"inherited_checks":c["inherited_checks"],"rows":len(c["rows"]),"families":len(c["family_counts"]),"grammar":len(c["grammar"]),"attacks":len(a["rows"]),"checks":len(checks),"passed":passed,"failures":failed,"historical_work_replays":0,"conclusion":"blinded-typed-records-may-propose-lift-relations-but-withheld-attacks-and-clean-room-proof-control-admission","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["source_archives"],r["inherited_checks"],r["rows"],r["families"],r["grammar"],r["attacks"])==(16,263,81,9,15,26) and r["checks"]==r["passed"]==12 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["corpus_sha256"]==EXPECTED_CORPUS_SHA256 and r["attack_sha256"]==EXPECTED_ATTACK_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-corpus",action="store_true");p.add_argument("--emit-attacks",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_corpus:print(corpus_bytes().decode(),end="");return
 if a.emit_attacks:print(attack_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
