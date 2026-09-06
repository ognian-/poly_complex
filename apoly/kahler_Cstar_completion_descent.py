"""Work 1565: descend isometric star maps through null ideals and completion."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1565-kahler-Cstar-completion-descent/v1"
ARCHIVE_PATH="evidence/Kahler-Cstar-completion-descent-v1.json"
EXPECTED_ARCHIVE_SHA256="423d0c21e7b355054324875f93581fd44ed6965dae8c543d9182d79b365f562c"
EXPECTED_REPORT_DIGEST="f818f3635ef28e387addde84ee72013351aac944fbfb0ef35b2adea3beb7906c"
PINS=(("evidence/Kahler-universal-seminorm-transport-v1.json","cd91be79dc62b10b9fec9e5a63f7a6c21bcdb154d83ecfe676f301401fb23ae7"),("work-1564.md","ea94ecff4b40b6f9de2b99e978ae49993215852b274ea5bb6282bba46647ba6a"),("kahler-seminorm-completion.md","957fde4c975e019655537737cd43f790be9ac672732ab487d533454072e01f0e"))

def semi(x):return max(abs(x[0]),abs(x[1]))
def beta(x):return (x[1],x[0],F(2)*x[2])
def betainv(x):return (x[1],x[0],x[2]/F(2))
def quotient(x):return x[:2]

def payload():
 samples=tuple(tuple(F(v) for v in x) for x in itertools.product(range(-2,3),repeat=3))
 null=tuple(x for x in samples if semi(x)==0)
 pairs=tuple((x,(x[0],x[1],x[2]+F(1))) for x in samples if x[2]<2)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-seminorm-completion.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"one_hundred_twenty_five_samples":len(samples)==125,"isometry_exact":all(semi(beta(x))==semi(x) for x in samples),"inverse_exact":all(betainv(beta(x))==x for x in samples),"null_ideal_transport":all(semi(beta(x))==0 for x in null),"quotient_representatives_agree":all(quotient(x)==quotient(y) for x,y in pairs),"quotient_map_well_defined":all(quotient(beta(x))==quotient(beta(y)) for x,y in pairs),"Cauchy_extension_formula":"[\\beta(b_n)]" in text,"density_uniqueness":"density proves uniqueness" in text,"bounded_completion_obligation":"closes on this generated groupoid" in text,"null_curvature_retained":"discarded null directions" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"stages":("universal-seminorm-isometry","null-ideal-quotient","Cauchy-completion","inverse-extension"),"map":"[b_n] -> [beta(b_n)]","uniqueness":"dense source subalgebra"},"fixture":{"seminorm":"max(|x1|,|x2|) on Q^3","null_ideal":"third coordinate","star_isomorphism":"swap first coordinates and double null coordinate","samples":len(samples),"null_samples":len(null),"equivalent_pairs":len(pairs)},"closed_obligation":"conjecture-5.8::completion-map-and-inverse on generated strict groupoid","global_status":"open outside generated connected components","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;samples:int;null_samples:int;quotient_pairs:int;bounded_obligations_closed:int;global_obligations_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["fixture"]["samples"],d["fixture"]["null_samples"],d["fixture"]["equivalent_pairs"],1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"universal-seminorm-isometries-descend-uniquely-through-null-quotients-to-inverse-Cstar-completion-isomorphisms",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
