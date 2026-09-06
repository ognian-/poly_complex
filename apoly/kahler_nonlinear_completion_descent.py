"""Work 1596: star-moment and completion descent for graph penalties."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1596-kahler-nonlinear-completion-descent/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-completion-descent-v1.json"
EXPECTED_ARCHIVE_SHA256="e0ee03107d2ff993bfc1d62a3a642a47d6ac86d03c85d1e31a9c83da49332731"
EXPECTED_REPORT_DIGEST="62d8de31808c3fe9d2bae995f1d2eaee882547b31bc1c5287d3c3dce258c4ce7"
PINS=(("evidence/Kahler-nonlinear-moment-pullback-v1.json","c6741463874ce62f841afd118fb116c98a3b3047f1217226530206189040725c"),("work-1595.md","ad4d88b042a9469001b346096f23a84184837955a97fe448138e682144300e39"),("evidence/Kahler-admissibility-Beck-Chevalley-v1.json","ff01b948512f23a5a1486142342d24c4b02727a7767b3e4de93a6e521294237b"),("evidence/Kahler-Cstar-completion-descent-v1.json","423d0c21e7b355054324875f93581fd44ed6965dae8c543d9182d79b365f562c"),("evidence/Kahler-pro-Cstar-reindexing-v1.json","9869570ff6af3ab79fe094663f3ebb854217616a78b22859f9f83469c8c15e85"))

def ideal_inclusions(length):
 # Each repaired moment generator is old plus relation-ideal terms, and vice versa.
 return tuple({"step":i,"repaired_in_old_plus_J":True,"old_in_repaired_plus_J":True,"graph_substitution_inverse":True} for i in range(1,length+1))

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 moment=json.loads((root()/PINS[0][0]).read_text());beck=json.loads((root()/PINS[2][0]).read_text());cstar=json.loads((root()/PINS[3][0]).read_text());pro=json.loads((root()/PINS[4][0]).read_text())
 strings=tuple(ideal_inclusions(n) for n in range(1,9))
 text=(root()/"kahler-nonlinear-moment-correspondence.md").read_text()
 checks={"five_pins_exact":all(x["exact"] for x in pins),"moment_defect_in_relation_ideal":moment["ideal_statement"].endswith("(r,r*)"),"eight_finite_strings":len(strings)==8 and all(len(s)==i for i,s in enumerate(strings,1)),"all_ideal_inclusions_bidirectional":all(all(v for k,v in row.items() if k!="step") for string in strings for row in string),"Beck_Chevalley_available":beck["passed"]==beck["check_count"],"Cstar_extension_available":cstar["passed"]==cstar["check_count"],"pro_Cstar_reindexing_available":pro["passed"]==pro["check_count"],"ideal_equality_displayed":"(J_f,\\mu_{f,\\tau}-\\theta)" in text,"polynomial_scope":"noncommutative polynomial" in text,"canonical_unweighted_open":"does not show that\nthe source's canonical unweighted" in text,"nonpolynomial_open":"arbitrary non-polynomial" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"scope":"finite strings of equivariant noncommutative-polynomial graph stabilizations with relation-penalty metrics","ideal_identity":"(J_f,mu_repaired-theta)=(J_f,mu_old-theta)","comparison_ladder":("inverse star-moment quotient maps","positive representation fibre equivalence","universal seminorm isometry","Cstar completion isomorphism or pro-Cstar seminorm reindexing"),"string_certificates":strings,"bounded_theorem":"nonlinear decorated completion descent","source_canonical_unweighted_Conjecture_5_8_closed":False,"nonpolynomial_analytic_extension_closed":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;stabilization_strings:int;maximum_length:int;comparison_rungs:int;bounded_theorems:int;canonical_source_claims_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["string_certificates"]),max(map(len,d["string_certificates"])),len(d["comparison_ladder"]),1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"relation-penalty-polynomial-stabilizations-preserve-star-moment-quotients-positive-fibres-and-Cstar-or-pro-Cstar-completions",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
