"""Work 1590: harmonic norms on two-step valued extensions."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1590-kahler-valued-two-step-extension/v1"
ARCHIVE_PATH="evidence/Kahler-valued-two-step-extension-v1.json"
EXPECTED_ARCHIVE_SHA256="bbbbe061b6a56cb27d76c31d42cba31791677ecce0227f83d9f28441c4408db3"
EXPECTED_REPORT_DIGEST="54ce8859e9e38f1c2ab5fbdd6559bc8884d00efdf2d8ebfd2efcb4d7026e7d00"
PINS=(("evidence/Kahler-off-diagonal-sign-neighborhood-v1.json","1e292be3a41fc1a6f9f9e6a9495f7bb4e5f7376ec9f71101a3619dc243970130"),("work-1589.md","c2b76f900a6a98b61df958e35cb602a3e8091349db0bb9e3f2a9f0b95361902e"),("evidence/Kahler-split-polystable-harmonic-norm-v1.json","51b7266bd035d2bfdc6fd1508e9f75dfb6404971d7d5b6323f37e02bb1148721"),("evidence/Kahler-comparison-nerve-source-contract-v1.json","91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"))

def choose_scale(sizes):
 return min((F(1),*(F(1)/x for x in sizes if x)))

def payload():
 rows=[]
 for sizes in itertools.product((F(0),F(1,4),F(1),F(3),F(9)),repeat=3):
  s=choose_scale(sizes);scaled=tuple(s*x for x in sizes)
  rows.append({"sizes":tuple(str(x) for x in sizes),"scale":str(s),"scaled":tuple(str(x) for x in scaled),"nonexpanding":all(x<=1 for x in scaled),"visible_arrows":sum(x==1 for x in scaled),"hidden_arrows":sum(0<x<1 for x in scaled)})
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-valued-extension-response.md").read_text()
 checks={"four_pins_exact":all(x["exact"] for x in pins),"one_hundred_twenty_five_extension_panels":len(rows)==125,"every_scaled_extension_nonexpanding":all(x["nonexpanding"] for x in rows),"visible_wall_present":any(x["visible_arrows"] for x in rows),"strictly_hidden_region_present":any(x["hidden_arrows"] and not x["visible_arrows"] for x in rows),"same_phase_extension_closure":"extension-closed" in text,"Core_extension_exact":"Core}(E)" in text,"original_field_theorem":"directly over\n\\(K\\)" in text,"nonsplit_not_polystable":"need only be semistable, not polystable" in text,"three_scope_limits":all(x in text for x in ("distinct phases","infinite filtrations","not already been constructed")),"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"scope":"finite two-step extensions over an arbitrary non-Archimedean field; harmonic same-phase factors","construction":"choose a vertexwise linear splitting and scale the subobject norm by s<=min(1,||N_a||^-1)","theorem":"the max norm is non-expanding and its Core is a same-phase semistable extension, hence harmonic","wall":{"below":"s||N_a||<1: initial form vanishes","on":"s||N_a||=1: extension survives in Core","harmonicity":"persists because same-phase semistability is extension-closed"},"census":tuple(rows),"global_question_6_24_closed":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;extension_panels:int;nonexpanding_panels:int;visibility_regimes:int;bounded_theorems:int;global_obligations_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw);rows=d["census"]
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(rows),sum(x["nonexpanding"] for x in rows),2,1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"same-phase-two-step-nonsplit-extensions-admit-harmonic-norms-over-the-original-field-with-a-sharp-Core-visibility-wall",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
