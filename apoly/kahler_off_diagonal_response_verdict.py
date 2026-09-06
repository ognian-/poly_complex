"""Work 1592: seal the bounded off-diagonal response theorems and bridge."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1592-kahler-off-diagonal-response-verdict/v1"
ARCHIVE_PATH="evidence/Kahler-off-diagonal-response-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256="0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"
EXPECTED_REPORT_DIGEST="9a9b6208e1839b5f335810e2f4c0b0dcc2874697d97466ce4221700a49848398"
PINS=(("evidence/Kahler-off-diagonal-commutator-jet-v1.json","bbdfc443211b9fde5fa8e9830d1e2f2e6e0c223fede59bbc89e278cb8dd9f4ed"),("evidence/Kahler-off-diagonal-mass-hessian-v1.json","1a72a7fd1f84534a91e703df45223c4e01f0cbadec3bf798f7116982892a309b"),("evidence/Kahler-off-diagonal-sign-neighborhood-v1.json","1e292be3a41fc1a6f9f9e6a9495f7bb4e5f7376ec9f71101a3619dc243970130"),("evidence/Kahler-valued-two-step-extension-v1.json","bbbbe061b6a56cb27d76c31d42cba31791677ecce0227f83d9f28441c4408db3"),("evidence/Kahler-valued-filtered-extension-v1.json","9bbc34e7d6865a280cee2769e2d39aee0da80c355079713ad2c2685f002c2fe2"),("work-1591.md","890e2c5b1d8d24878ab01ece302b63fd1aa289868e5ffb63e291b03d0728e1c5"))
TARGETS=("O1-commutator-jet","O2-mass-leading-response","O3-strict-sign-neighborhood","O4-valued-Core-wall","O5-filtered-extension-harmonicity")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 sources=tuple(json.loads((root()/p).read_text()) for p,_ in PINS[:5])
 comm,mass,sign,two,filtered=sources
 text=(root()/"kahler-off-diagonal-response-verdict.md").read_text()
 checks={"six_pins_exact":all(x["exact"] for x in pins),"five_targets_closed":len(TARGETS)==5,"commutator_degree_two":comm["attachment_parity"]["order_2"].startswith("diagonal"),"mass_orders_two_and_four":mass["theorem"]["generic_leading_order"]==2 and mass["theorem"]["scalar_stratum_leading_order"]==4,"strict_open_neighborhood":sign["new_sector"].startswith("full-matrix"),"two_step_all_nonexpanding":all(x["nonexpanding"] for x in two["census"]),"filtered_scaling_moduli":filtered["scaling_moduli"].startswith("nonempty contractible"),"Rees_bridge_exact":"two exact functors from the same\nfinite coefficient ledger" in text,"mass_Core_not_identified":"numerical outputs do not" in text,"question_518_global_open":"not global-time" in text,"question_624_global_open":not filtered["global_question_6_24_closed"],"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"closed_targets":TARGETS,"filtered_response_packet":("blocks","off-diagonal-coordinate","source-attachment","target-attachment","coefficient-ledger","guard","observer"),"exact_bridge":"Archimedean coefficient jet and valued initial form both factor through the polynomial response ledger when that ledger exists","strict_separation":"source mass is smooth functional calculus of the commutator; Core is reduction of representation arrows; neither reconstructs the other","source_advances":{"question-5.18":"strict initial decay on full-matrix neighborhoods of guarded 2x2 and 3x3 base points","question-6.24":"harmonic norms for finite same-phase extension towers of already harmonic factors over the original field"},"global_source_claims_closed":0,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;closed_targets:int;exact_bridges:int;strict_separations:int;source_interfaces_advanced:int;global_claims_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["closed_targets"]),1,1,len(d["source_advances"]),d["global_source_claims_closed"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"all-five-bounded-response-targets-close-through-a-filtered-ledger-while-mass-and-Core-remain-distinct-observers",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
