"""Work 1554: normalize and seal the five source interfaces."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1554-kahler-comparison-nerve-source-contract/v1"
ARCHIVE_PATH="evidence/Kahler-comparison-nerve-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256="91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"
EXPECTED_REPORT_DIGEST="2fbeb76ead7732ce2071451969190de032d2e8ac5d181900029a17db77b965cf"
PINS=(("evidence/Kahler-comparison-nerve-charter-v1.json","193d2f82d82838b4b90b3dac3aaa05c17a01865e66c964ba0a1cc852acb706b9"),("work-1553.md","cb5e69ea81dd726546bf211d2cb8263ea065735cbcbb456aec4b2bce4b7a3178"),("evidence/kahler-conjecture-interfaces-v1.json","15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"))
STATEMENTS={
 "conjecture-3.4":"arbitrarily narrow constructible metrized models form a Bridgeland slicing with central charge Z_Omega",
 "conjecture-5.8":"C(Q,I,theta) depends only on (A,theta), not the quiver-with-relations presentation",
 "question-5.18":"source mass is asked to decrease along source metric flow (5.15)",
 "question-6.24":"spherical completeness is asked to be removable from Theorem 6.23",
 "conjecture-7.10":"harmonic paths correspond bijectively to ascending-phase filtration pairs with harmonic subquotient norms",
}

def payload():
 old=json.loads((root()/"evidence/kahler-conjecture-interfaces-v1.json").read_text())
 inherited={i["id"]:tuple(i["obligation_ids"]) for i in old["interfaces"]}
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-comparison-nerve-source-contract.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"version_v1_fixed":"2609.00978v1" in text,"five_interfaces":set(inherited)==set(STATEMENTS),"twenty_nine_obligations":sum(map(len,inherited.values()))==29,"obligation_ids_unique":len({x for xs in inherited.values() for x in xs})==29,"all_statuses_source_open":all(i["source_status"] in {"conjecture","open-question"} for i in old["interfaces"]),"moment_star_separated":all(x in text for x in ("moment relation","universal \\(C^*\\)-seminorm","pro-\\(C^*\\)")),"four_adapter_nonpromotions":all(x in text for x in ("graph energies","finite-dimensional compactness","phase","endpoint feasibility")),"search_witness_only":"witness authority only" in text,"no_history_replay":"historical Work is replayed" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source":{"arxiv":"2609.00978v1","submitted":"2026-09-01","title":"Towards Categorical Kähler Geometry","authors":("Fabian Haiden","Ludmil Katzarkov","Maxim Kontsevich","Pranav Pandit")},"normalized_statements":STATEMENTS,"obligation_ids":inherited,"obligation_count":29,"status":"all-five-source-interfaces-open-globally-at-campaign-entry","authority_rule":"paper-v1-controls-source-claims; finite and heuristic artifacts have witness authority only","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;interfaces:int;obligations:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["normalized_statements"]),d["obligation_count"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"five-current-source-interfaces-and-29-noninterchangeable-obligations-normalized-with-zero-finite-or-search-authority",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
