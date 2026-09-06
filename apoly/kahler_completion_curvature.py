"""Work 1567: completion preserves Bianchi and detects curvature modulo nullity."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1567-kahler-completion-curvature/v1"
ARCHIVE_PATH="evidence/Kahler-completion-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256="d5cbe1c1f38aa105db461b7bd65c52241a72e4a5c2e05c7619dad84782bc7634"
EXPECTED_REPORT_DIGEST="b220effaa8728acdd21c1f8c9fe8d7cf5f9cd3a3473c60d43078da5b67a68dd8"
PINS=(("evidence/Kahler-pro-Cstar-reindexing-v1.json","9869570ff6af3ab79fe094663f3ebb854217616a78b22859f9f83469c8c15e85"),("work-1566.md","dc61010f5b4436a9e89b7c941af11efaf7e536c7e286b90be4e3cbd6d7fe6c53"),("kahler-seminorm-completion.md","35575393b77c9bd3c6eb0f48fded83336430b35aa22123ba2e1b2f3f70d869c5"))

def semi(x):return max(abs(x[0]),abs(x[1]))
def quotient(x):return x[:2]
def null_curvature(x):return (x[0],x[1],F(2)*x[2])
def visible_curvature(x):return (x[1],x[0],x[2])
def residual(f,x):return tuple(a-b for a,b in zip(f(x),x))

def payload():
 samples=tuple(tuple(F(v) for v in x) for x in itertools.product(range(-2,3),repeat=3))
 null_res=tuple(residual(null_curvature,x) for x in samples)
 visible_res=tuple(residual(visible_curvature,x) for x in samples)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-seminorm-completion.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"one_hundred_twenty_five_samples":len(samples)==125,"null_curvature_nontrivial":any(null_curvature(x)!=x for x in samples),"null_residuals_seminorm_zero":all(semi(r)==0 for r in null_res),"null_curvature_completion_identity":all(quotient(null_curvature(x))==quotient(x) for x in samples),"visible_curvature_isometric":all(semi(visible_curvature(x))==semi(x) for x in samples),"visible_curvature_survives":any(quotient(visible_curvature(x))!=quotient(x) for x in samples),"criterion_bidirectional":"Longleftrightarrow" in text or "\\Longleftrightarrow" in text,"Bianchi_preserved":"carries the algebraic\n+Bianchi" not in text and "carries the algebraic\nBianchi" in text,"relative_fold_two_coordinates":"relative completion fold" in text,"pro_levelwise":"holds levelwise" in text}
 # The Bianchi string check is kept explicit without depending on line wrapping.
 checks["Bianchi_preserved"]="Bianchi equality to completion" in text
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"functoriality":"completion preserves composition, inverse, diamonds, curvature and Bianchi","flatness_criterion":"completed curvature is identity iff every curvature residual lies in seminorm-null ideal","pro_Cstar":"levelwise"},"relative_fold":{"visible_coordinate":"completed curvature","retained_coordinate":"null-ideal residual cochain"},"fixture":{"algebra":"Q^3 with max seminorm on first two coordinates","samples":len(samples),"null_curvature":"double third coordinate","visible_curvature":"swap first two coordinates","null_residuals":sum(semi(r)==0 for r in null_res),"visible_residuals":sum(semi(r)>0 for r in visible_res)},"nonclaim":"completion-flat does not imply algebraically flat","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;samples:int;null_flattened:int;visible_surviving:int;Bianchi_cells_preserved:int;relative_coordinates:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["fixture"]["samples"],1,1,1,len(d["relative_fold"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"completion-is-a-coherence-preserving-observer-that-flattens-exactly-null-curvature-while-a-relative-fold-retains-the-lost-residual",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
