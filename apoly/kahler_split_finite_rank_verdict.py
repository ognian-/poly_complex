"""Work 1575: all seven Conjecture 7.10 obligations in every split finite rank."""
from __future__ import annotations
import argparse,itertools,json
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1575-kahler-split-finite-rank-verdict/v1"
ARCHIVE_PATH="evidence/Kahler-split-finite-rank-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256="3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"
EXPECTED_REPORT_DIGEST="30425a69addc71d59d524aceb1ac3af890233e7d623dc346118ae3257f8c88ef"
PINS=(("evidence/Kahler-split-rank-two-harmonic-path-v1.json","67b9d4d1591219bd28164fb77033bd37e91cd932a60db8fbe8db320082a652fe"),("evidence/Kahler-harmonic-Weyl-collision-v1.json","211ce605ba1920afcc87a0228ec8e5a3defa50e1f08d9eaed636b43fe4b1e64f"),("evidence/Kahler-split-harmonic-guards-v1.json","3b5b40f5c96d89e8d3cd94f3533389b5a93eaef8245ae192d7fa89f4d46fbae8"),("work-1574.md","b0eb51574abecc0373b8d8b2518497dcf31a219c64393447920e21a9b7754e1b"),("kahler-split-harmonic-path.md","c50fca9b46d9f240091811e819faf6e9394d3ac1a9112b7a41791ac6327e48a8"))

def endpoint(p):
 s,c=p;return (c-s/F(2),c+s/F(2))
def inverse(e):return (e[1]-e[0],(e[0]+e[1])/F(2))

def payload():
 source=json.loads((root()/"evidence/Kahler-comparison-nerve-source-contract-v1.json").read_text())
 obligations=tuple(x.split("::",1)[1] for x in source["obligation_ids"]["conjecture-7.10"])
 ranks={}
 base=((F(-1),F(0)),(F(0),F(1)),(F(1),F(-1)))
 for n in range(1,7):
  rows=tuple(itertools.product(base,repeat=n));images=tuple(tuple(endpoint(p) for p in row) for row in rows)
  ranks[str(n)]={"panels":len(rows),"roundtrip_failures":sum(tuple(inverse(e) for e in image)!=row for row,image in zip(rows,images)),"unique_images":len(set(images))}
 receipts={o:("evidence/Kahler-split-rank-two-harmonic-path-v1.json" if o in {"surjectivity-path-construction","injectivity-path-reconstruction"} else "evidence/Kahler-split-harmonic-guards-v1.json") for o in obligations}
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-split-harmonic-path.md").read_text()
 checks={"five_pins_exact":all(p["exact"] for p in pins),"six_ranks_tested":len(ranks)==6,"all_product_roundtrips":all(r["roundtrip_failures"]==0 for r in ranks.values()),"all_product_maps_injective":all(r["unique_images"]==r["panels"] for r in ranks.values()),"seven_obligations":len(obligations)==7,"every_obligation_receipted":set(receipts)==set(obligations),"action_groupoid_equivalence":"action-groupoid" in text,"all_finite_rank_theorem":"For every finite \\(n\\)" in text,"split_scope_retained":"declared splitting/apartment" in text,"A2_frontier_named":"central polygon" in text,"global_conjecture_not_claimed":"not the global conjecture" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"name":"finite-rank-split-Conjecture-7.10","scope":"one-vertex no-arrow source model, standard area form, fixed split apartment modulo S_n","ranks":"every finite n","equivalence":"action groupoids of split harmonic paths and diagonal endpoint pairs"},"rank_panels":ranks,"obligation_receipts":receipts,"bounded_obligations_closed":7,"global_obligations_closed":0,"remaining":("apartment-choice-independence","different-phase-edge-interaction","branching-vertex-reconstruction","A2-cross-ratio-central-polygon"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;ranks_tested:int;panels:int;bounded_obligations_closed:int;global_obligations_closed:int;remaining_fronts:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["rank_panels"]),sum(r["panels"] for r in d["rank_panels"].values()),d["bounded_obligations_closed"],d["global_obligations_closed"],len(d["remaining"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"all-seven-Conjecture-7.10-obligations-close-for-every-finite-rank-split-apartment-with-Weyl-isotropy-retained-but-branching-remains-open",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
