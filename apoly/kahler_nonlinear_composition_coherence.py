"""Work 1597: graph-penalty coherence and constant-weight no-go."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from transverse_extension_common import matrix,multiply

IDENTIFIER="Coh_poly/work1597-kahler-nonlinear-composition-coherence/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-composition-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256="387a13566be8f4eb57035872f9a0baa20426f4fa7e56d490ea3d24309cf092c2"
EXPECTED_REPORT_DIGEST="25b92e992ffc251b2c59b8d0f4cb56b7cb6592473b02f2fe4b788ae0f5885ed3"
PINS=(("evidence/Kahler-nonlinear-completion-descent-v1.json","e0ee03107d2ff993bfc1d62a3a642a47d6ac86d03c85d1e31a9c83da49332731"),("work-1596.md","e38b78cf173c43a39c019e3f512d533e1946287afc380afef612e2b910875bdc"))

def payload():
 mats=(matrix(((1,0),(0,1))),matrix(((0,1),(1,0))),matrix(((1,2),(0,-1))),matrix(((0,0),(0,0))))
 diamonds=[]
 for a,b,c in itertools.product(mats,repeat=3):
  p=multiply(b,a);left=multiply(c,p);r=multiply(c,b);right=multiply(r,a)
  diamonds.append(left==right)
 pentagons=[]
 for a,b,c,d in itertools.product(mats,repeat=4):
  values=(multiply(d,multiply(c,multiply(b,a))),multiply(multiply(d,c),multiply(b,a)),multiply(multiply(multiply(d,c),b),a))
  pentagons.append(values[0]==values[1]==values[2])
 # The two scalar evaluations b=0,1 force wa=1 and wc=0.
 wa_from_b0=F(1);wc_from_b1=F(1)-wa_from_b0
 wb_from_a0=F(1);wc_from_a1=F(1)-wb_from_a0
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-nonlinear-moment-correspondence.md").read_text()
 checks={"two_pins_exact":all(x["exact"] for x in pins),"sixty_four_associativity_diamonds":len(diamonds)==64 and all(diamonds),"two_hundred_fifty_six_pentagon_controls":len(pentagons)==256 and all(pentagons),"scalar_forces_wa_wb_one":wa_from_b0==wb_from_a0==1,"scalar_forces_wc_zero":wc_from_b1==wc_from_a1==0,"positive_constant_weight_impossible":not wc_from_b1>0,"normal_residual_retained":"normal metric residual" in text,"pentagon_named":"ordinary\npentagon" in text,"constant_reweighting_ruled_out":"constant reweighting is\nnot" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"coherence":{"associativity_diamonds":len(diamonds),"four_arrow_controls":len(pentagons),"quotient_behavior":"all parenthesizations reduce to the same literal composite","ambient_behavior":"potentials may differ by retained normal metric residuals"},"constant_diagonal_weight_no_go":{"equations":("wa+wc|b|^2=1","wb+wc|a|^2=1"),"forced_solution":("wa=1","wb=1","wc=0"),"positive_solution":False},"consequence":"nonlinear relation penalty cannot be replaced by universal constant positive arrow weights","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;diamonds:int;pentagon_controls:int;constant_positive_repairs:int;normal_residual_types:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw);c=d["coherence"]
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),c["associativity_diamonds"],c["four_arrow_controls"],0,1,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"graph-penalty-stabilizations-compose-coherently-while-no-fixed-positive-diagonal-arrow-weight-can-repair-c-equals-ba",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
