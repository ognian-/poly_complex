"""Work 1585: seal the transverse-extension campaign charter."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1585-transverse-extension-charter/v1"
ARCHIVE_PATH="evidence/transverse-extension-charter-v1.json"
EXPECTED_ARCHIVE_SHA256="178537d1b16164754d4c535869e621445e7d38952ab6864042dbf8e3a9d96408"
EXPECTED_REPORT_DIGEST="413805925e5b07d6784bad3d2c9b994a0c853c62ae312151339b39f06eb15503"
PINS=(("theory-85.md","4b31fb4d7518371f390113d13d246cb0363df3b49b40d5707f4f133098b5c853"),("evidence/Kahler-comparison-nerve-capstone-v1.json","4faae110387c593732598dcec3bf6773599eeec863975b8b5dad94f7c963e040"),("global-relation-complex-roadmap.md","7e293de198e4fc4fec0cd39f0843e55b099323e14d7c4f2f019d823114eafc34"),("work-1584.md","86e31975d5be6c881161f87aee1f4a1ffb8c84b6705580f5a127d9d6f1e550dc"))
GATES=(("charter-freeze",1585,1586),("off-diagonal-response",1587,1592),("nonlinear-moment",1593,1598),("apartment-change",1599,1604),("narrow-extension",1605,1608),("comparison-reflection",1609,1610),("reconstruction-publication",1611,1612))
FRONTS=("off-diagonal-response-jet","nonlinear-moment-correspondence","harmonic-apartment-change","A2-narrow-extension-geometry")
FORBIDDEN=("mass-Hessian=>flow-sign","infinitesimal=>finite-coupling","complex-coefficient=valuation","semistable=polystable","state-metric=canonical-metric","graph-equality=ambient-equivalence","pairwise-apartment=branching","orbit-bijection=stacky-equivalence","formal-triangle=narrow-model","coefficient-surgery=uncoefficiented-C3.4","local-smoothing=exterior-phase-erasure","search=proof")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"transverse-extension-campaign.md").read_text()
 checks={"four_pins_exact":all(x["exact"] for x in pins),"twenty_eight_works":sum(b-a+1 for _,a,b in GATES)==28,"seven_contiguous_gates":len(GATES)==7 and all(GATES[i][2]+1==GATES[i+1][1] for i in range(6)),"four_fronts":len(FRONTS)==4,"twelve_forbidden_promotions":len(FORBIDDEN)==12,"one_transverse_step":text.count("one transverse step")>=1,"transition_jet_provisional":"earned only if exact adapters exist" in text,"actual_A2_guard":"formal Bridgeland slicing alone closes nothing" in text,"obstruction_counts":"sharp obstruction" in text,"no_history_replay":"No historical Work is replayed" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"works":tuple(range(1585,1613)),"gates":GATES,"fronts":FRONTS,"forbidden_promotions":FORBIDDEN,"governing_question":"what survives when an object leaves a split locus or a comparison leaves a linear chart","provisional_packet":("object","guarded-change","first-response","second-response","higher-coherence","relative-residual"),"search_authority":"visibility and ranking only","proof_authority":"native mathematics plus independent reconstruction","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;works:int;gates:int;fronts:int;forbidden_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["works"]),len(d["gates"]),len(d["fronts"]),len(d["forbidden_promotions"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"twenty-eight-work-campaign-sealed-to-take-one-native-transverse-step-beyond-four-Theory-85-frontiers",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
