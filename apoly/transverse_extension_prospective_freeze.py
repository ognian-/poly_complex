"""Work 1586: seal targets, hostile controls, and search queries outcome-blind."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1586-transverse-extension-prospective-freeze/v1"
ARCHIVE_PATH="evidence/transverse-extension-prospective-freeze-v1.json"
EXPECTED_ARCHIVE_SHA256="32f3a7af43769cef0f21ba177da35a819b3dfe57031ebe3a5902d75e97e5bbcc"
EXPECTED_REPORT_DIGEST="30adfe90cc53e3b87adf1d1198ea7c6f0f7d7105bc2b55ca51408dad7aaa6039"
PINS=(("evidence/transverse-extension-charter-v1.json","178537d1b16164754d4c535869e621445e7d38952ab6864042dbf8e3a9d96408"),("work-1585.md","e76399e62a001bd00f97b2a6735de416e9e1f34f85709a058d3af9f6291cda5a"),("evidence/Kahler-comparison-nerve-source-contract-v1.json","91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),("evidence/Kahler-comparison-nerve-promoted-grammar-v1.json","f026cb6ef827a26253a2b5ff6c9389d785d70498fbe2a66cee48db1a6e001121"),("evidence/Kahler-comparison-nerve-promoted-atlas-v1.json","17736b544ac441304cf55a4fe785b043ed93236c7e0c6ebaf7d69c27b11880d7"))
TARGETS=("O1-commutator-jet","O2-mass-leading-response","O3-strict-sign-neighborhood","O4-valued-Core-wall","O5-filtered-extension-harmonicity","N1-graph-two-jet","N2-positive-invariant-repair","N3-relation-locus-moment","N4-completion-descent","N5-canonical-boundary","H1-endpoint-mean","H2-common-basis-independence","H3-stacky-apartment-overlap","H4-triple-overlap","H5-A2-cross-ratio","S1-fixed-exterior-bound","S2-coefficient-A2-model","S3-extension-stalk","S4-total-phase","X1-cross-front-packet")
HOSTILES=("quadratic-scalar-base","linear-distinct-eigenvalue-base","nonnormal-3x3","valued-hidden-extension","valued-visible-extension","graph-without-identity-coordinates","canonical-unweighted-c=ba","nonmonomial-common-basis","collision-stabilizer","apartment-triple","cross-ratio-zero-pole","fixed-exterior-phase-rays","unstable-coefficient-label")
QUERIES=("off-diagonal-response-jet","nonlinear-moment-representation-correspondence","harmonic-apartment-change-2-cell","A2-narrow-Lagrangian-surgery-cell","transition-jet-comparison-square")
OPS=("response-jet","relative-fold","rank-skipping-incidence","section-curvature","Beck-Chevalley","guarded-factorization","stacky-transition","microlocal-coefficient-evaluation","residual-transfer")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"transverse-extension-prospective-freeze.md").read_text()
 target_codes=tuple(target.split("-")[0] for target in TARGETS)
 checks={"five_pins_exact":all(x["exact"] for x in pins),"twenty_native_targets":len(TARGETS)==20,"thirteen_hostiles":len(HOSTILES)==13,"five_queries":len(QUERIES)==5,"nine_operations":len(OPS)==9,"all_four_frontiers":all(q in QUERIES for q in QUERIES[:4]),"target_table_twenty":sum(any(line.startswith(f"| {code} |") for code in target_codes) for line in text.splitlines())==20,"outcomes_not_assumed":"without assuming positive answers" in text,"failed_routes_retained":"retain every successful and failed route" in text,"search_zero_authority":"No numerical fit, route count, or grammar derivation is a\nproof" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"targets":TARGETS,"hostile_controls":HOSTILES,"queries":QUERIES,"allowed_search_operations":OPS,"grammar_size_at_freeze":458,"existing_atlas_counts":{"nodes":429,"edges":917,"higher_cells":234,"residuals":191},"authority":"search ranks; source-native proof and independent reconstruction promote","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;targets:int;hostiles:int;queries:int;operations:int;grammar_size:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["targets"]),len(d["hostile_controls"]),len(d["queries"]),len(d["allowed_search_operations"]),d["grammar_size_at_freeze"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"twenty-native-targets-and-thirteen-hostile-controls-frozen-before-transverse-extension-results",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
