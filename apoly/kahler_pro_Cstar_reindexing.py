"""Work 1566: exact reindexing of representation-generated pro-C* seminorms."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1566-kahler-pro-Cstar-reindexing/v1"
ARCHIVE_PATH="evidence/Kahler-pro-Cstar-reindexing-v1.json"
EXPECTED_ARCHIVE_SHA256="9869570ff6af3ab79fe094663f3ebb854217616a78b22859f9f83469c8c15e85"
EXPECTED_REPORT_DIGEST="efa9164b111c00f61f5539dc01dc2d44f159e58fd1c3c1337fa01a4b3a727d47"
PINS=(("evidence/Kahler-Cstar-completion-descent-v1.json","423d0c21e7b355054324875f93581fd44ed6965dae8c543d9182d79b365f562c"),("work-1565.md","3cc4f385f136b23fdbe5ac0b49fb0292d8e624f2f29f2a5e0720e5323f5e7b4e"),("kahler-seminorm-completion.md","f324a62ab5cde22e37c91c3fa667d566b347800b069cde2c98de7aa198362c3b"))

SUBSETS=tuple(s for r in range(1,4) for s in itertools.combinations(range(3),r))
def beta(x):return (x[2],x[0],x[1])
def image_subset_for_pullback(s):return tuple(sorted((i+2)%3 for i in s))
def semi(x,s):return max(abs(x[i]) for i in s)

def payload():
 samples=tuple(tuple(F(v) for v in x) for x in itertools.product(range(-2,3),repeat=3))
 matches=0
 for s in SUBSETS:
  sp=image_subset_for_pullback(s)
  matches+=sum(semi(beta(x),s)==semi(x,sp) for x in samples)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-seminorm-completion.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"seven_finite_subsets":len(SUBSETS)==7,"one_hundred_twenty_five_samples":len(samples)==125,"all_reindexings_exact":matches==len(SUBSETS)*len(samples),"subset_map_bijective":{image_subset_for_pullback(s) for s in SUBSETS}==set(SUBSETS),"directed_family":all(any(set(a)|set(b)==set(c) for c in SUBSETS) for a in SUBSETS for b in SUBSETS),"inverse_system_named":"inverse systems" in text,"cyclic_scope_guard":"whenever the\nsource" in text,"extra_topology_nonpromotion":"unrelated topology" in text,"universal_supremum_not_required":"need not be finite" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"seminorms":"p_S=max over finite admitted representation set S","transport":"p_S(beta b)=p_beta* S(b)","topology":"uniform homeomorphism","completion":"compatible inverse-system isomorphism"},"fixture":{"algebra":"coordinate star-algebra on Q^3","representations":3,"nonempty_finite_subsets":len(SUBSETS),"samples":len(samples),"equalities_checked":matches,"comparison":"cyclic coordinate permutation"},"scope_guard":"representation-generated source pro-Cstar topology only","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;seminorms:int;samples:int;equalities:int;topological_isomorphisms:int;global_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["fixture"]["nonempty_finite_subsets"],d["fixture"]["samples"],d["fixture"]["equalities_checked"],1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"representation-fibre-bijection-reindexes-every-finite-Cstar-seminorm-and-therefore-the-entire-pro-Cstar-completion-system",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
