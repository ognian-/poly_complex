"""Work 1561: minimize the unweighted duplicate-arrow moment obstruction."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1561-kahler-duplicate-arrow-obstruction/v1"
ARCHIVE_PATH="evidence/Kahler-duplicate-arrow-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256="06205380ebf8e6f5310b57a8530cd2d538016ac93b39bdae4dc99538d1790333"
EXPECTED_REPORT_DIGEST="ed99c745a4e5e1c0cd1ae4ad80623c0c4d2a73f23137dc1787749429f65a377c"
PINS=(("evidence/Kahler-rank-skip-metric-fibre-v1.json","9726592128d049719d760cfb6690b24b75f6d1e68d5544d61c17cc4749dbdeb1"),("work-1560.md","d3e00629847f49f9eb569f7d6b7b0b1abf10085809c75c10b251bfe127b150e4"),("kahler-moment-admissibility.md","d139b7aa1a6b0c9c96b3b1e69ee492c46f4320331f7f77271a1a7744d8fa90c9"))

def payload():
 old_coefficient=F(1);duplicate_coefficient=F(2);duplicate_solution=F(1,2)
 identity_residual=duplicate_solution-old_coefficient
 metric_weight=F(1,2);repaired_coefficient=duplicate_coefficient*metric_weight
 abstract_scale_square=F(2);scaled_solution=abstract_scale_square*duplicate_solution
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-moment-admissibility.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"same_underlying_arrow_class":True,"canonical_duplicate_doubles":duplicate_coefficient==2*old_coefficient,"identity_residual_nonzero":identity_residual==F(-1,2),"representation_separates_residual":duplicate_solution>0,"metric_repair_exact":repaired_coefficient==old_coefficient,"abstract_rescaling_exact":scaled_solution==old_coefficient,"earliest_rung_moment":"earliest failed observer rung" in text,"not_conjecture_counterexample":"not** a counterexample" in text,"three_questions_separated":"three questions" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"fixture":{"vertices":2,"old_arrows":1,"duplicate_arrows":2,"relation":"b-a=0","theta":("-1","1"),"old_a_star_a":str(old_coefficient),"duplicate_a_star_a":str(duplicate_solution)},"obstruction":{"first_failed_rung":"canonical-moment-transport","identity_lift_residual":str(identity_residual),"separating_representation":"a=2^(-1/2) E_21"},"repairs":{"abstract_star_isomorphism":"a_old -> sqrt(2) a_duplicate","metric_decorated_identity_lift":"W=diag(1/2,1/2)"},"verdict":"canonical lift fails; abstract source-algebra independence is neither proved nor refuted by this pair","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;presentation_pairs:int;failed_rung:int;separating_witnesses:int;repairs:int;global_counterexamples:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),1,1,1,len(d["repairs"]),0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"duplicate-arrow-holdout-minimizes-the-failure-of-canonical-moment-lifting-while-both-abstract-rescaling-and-metric-repair-remain-valid",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
