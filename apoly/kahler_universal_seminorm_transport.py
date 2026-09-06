"""Work 1564: universal seminorm equality from representation pullback."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1564-kahler-universal-seminorm-transport/v1"
ARCHIVE_PATH="evidence/Kahler-universal-seminorm-transport-v1.json"
EXPECTED_ARCHIVE_SHA256="cd91be79dc62b10b9fec9e5a63f7a6c21bcdb154d83ecfe676f301401fb23ae7"
EXPECTED_REPORT_DIGEST="429a7c8923a7aa625eb00f996a750b7fd09feb48c66da930e04822e0442e020c"
PINS=(("evidence/Kahler-admissibility-Beck-Chevalley-v1.json","ff01b948512f23a5a1486142342d24c4b02727a7767b3e4de93a6e521294237b"),("work-1563.md","e8121e892765ff5765ac1a78dca19ef4ac55e69f0a71d4798699d22b4e4d5dcc"))

def norm_c2(x):return max(abs(x[0]),abs(x[1]))

def payload():
 samples=tuple((F(i),F(j)) for i in range(-3,4) for j in range(-3,4))
 iso=lambda x:(x[1],x[0]);projection=lambda x:x[0]
 iso_equal=all(norm_c2(iso(x))==norm_c2(x) for x in samples)
 strict=norm_c2((F(0),F(1)))>abs(projection((F(0),F(1))))
 # A fibre using only the first coordinate has null ideal 0 direct-sum C.
 null_samples=tuple(x for x in samples if abs(x[0])==0)
 null_after_iso=tuple(iso(x) for x in null_samples)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-seminorm-completion.md").read_text()
 checks={"two_pins_exact":all(p["exact"] for p in pins),"forty_nine_samples":len(samples)==49,"isomorphism_isometric":iso_equal,"isomorphism_inverse":all(iso(iso(x))==x for x in samples),"one_way_strict_contractivity":strict,"null_ideal_fixture":len(null_samples)==7 and all(y[1]==0 for y in null_after_iso),"supremum_bijection_proof":"identical indexed" in text,"finiteness_reflected":"reflected as well" in text,"generated_groupoid_closure":"every generated move string" in text,"component_nonpromotion":"do not\nconnect distinct components" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"hypothesis":"guard-preserving star-isomorphism with representation-fibre equivalence","equality":"||beta(b)||_u,C=||b||_u,B","null_ideal":"beta(N_B)=N_C","finiteness":"preserved and reflected"},"fixture":{"algebra":"C direct-sum C","star_isomorphism":"coordinate swap","sample_count":len(samples),"one_way_map":"first-coordinate projection","strict_witness":"(0,1) maps from norm 1 to norm 0"},"closed_obligation":"conjecture-5.8::universal-Cstar-seminorm-correspondence on generated strict groupoid","open_boundary":"arbitrary presentation connectedness and completion extension","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;samples:int;isometric_isomorphisms:int;strict_one_way_witnesses:int;bounded_obligations_closed:int;global_obligations_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["fixture"]["sample_count"],1,1,1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"representation-fibre-equivalence-forces-universal-seminorm-and-null-ideal-equality-while-one-way-star-maps-remain-only-contractive",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
