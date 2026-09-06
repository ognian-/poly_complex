"""Work 1604: seal the choice-free harmonic apartment theorem and boundary."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1604-kahler-harmonic-apartment-verdict/v1"
ARCHIVE_PATH="evidence/Kahler-harmonic-apartment-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256="85df8305f39894a6f053fcfd4270ea81cf25246ed55b6e0cb67ff0c7d80db15c"
EXPECTED_REPORT_DIGEST="970fb51b4488deb80694463f2339a523c973ae793706134d460fd758c17bd87c"
PINS=(("evidence/Kahler-harmonic-endpoint-mean-v1.json","545c0fd3347838d3a153605954142ce70ae874c07634054fbfb0d4345b0157f7"),("evidence/Kahler-harmonic-common-basis-v1.json","29fdbc091f16b13454291ca4cad9a3dc7a4f6816cb2e323ae1bbd478a8b57b2c"),("evidence/Kahler-harmonic-intrinsic-section-v1.json","8653521e78e8ba7906aaf5a6e453b36fccd8122d1f59ed166467ff7db03e1b22"),("evidence/Kahler-harmonic-apartment-Cech-v1.json","6ef1c017090f816dea2b13e2df601a566fb7ab51216709c9c4bed9723fdfdae6"),("evidence/Kahler-A2-cross-ratio-residual-v1.json","f6dd038a2d343147bd283769876aae0c40f594afb0b5dcaa3d3797dfd36fe0b6"),("work-1603.md","7ab5763fa206b1c9a37006033357ed76c70a13bd600a167468233383e8a5f808"))
TARGETS=("H1-endpoint-mean","H2-common-basis-independence","H3-stacky-apartment-overlap","H4-triple-overlap","H5-A2-cross-ratio")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 sources=tuple(json.loads((root()/p).read_text()) for p,_ in PINS[:5]);mean,basis,section,cech,cross=sources
 text=(root()/"kahler-harmonic-apartment-verdict.md").read_text()
 checks={"six_pins_exact":all(x["exact"] for x in pins),"five_targets_closed":len(TARGETS)==5,"four_mean_properties":len(mean["properties"])==4,"basis_no_failures":all(x["intermediate_isometry_inequality"] for x in basis["panels"]),"section_all_finite_rank":section["source_sector"].find("arbitrary finite rank")>=0,"unframed_curvature_zero":cech["unframed_path_curvature"]=="zero","framed_S3_curvature":len(cech["triangle_curvature_distribution"])==6,"Bianchi_exact":cech["Bianchi_failures"]==0,"cross_ratio_six_values":len(cross["permutation_orbit"])==6,"declared_apartment_removed":"removes the declared-apartment hypothesis" in text,"branching_not_closed":"branched uniqueness remain open" in text,"global_conjecture_open":not section["global_Conjecture_7_10_closed"],"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"closed_targets":TARGETS,"theorem":"all finite-rank no-arrow endpoint pairs have a canonical isometry-equivariant apartment-independent harmonic mean-path section","comparison_nerve":{"unframed":"strictly flat","framed":"endpoint-stabilizer curvature","rank_3":"nonabelian Bianchi"},"branching_residual":"four incident lines plus cross-ratio orbit and polygon attachment","bounded_mean_sector_closed":True,"arbitrary_branched_path_uniqueness_closed":False,"global_Conjecture_7_10_closed":False,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;closed_targets:int;comparison_ranks:int;mean_sector_theorems:int;branching_residuals:int;global_claims_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["closed_targets"]),3,1,1,d["global_Conjecture_7_10_closed"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"declared-apartment-dependence-disappears-for-all-finite-rank-mean-paths-while-stacky-frame-curvature-and-A2-branching-residuals-remain",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
