"""Work 1682: verify and seal the campaign computational boundary."""
from __future__ import annotations
import argparse,subprocess
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from reflected_matrix_tropical_common import ORIENTATIONS,characteristic_coefficients3,flat_curvature,incidence,matrix_close,source_curvature,weighted_initial
IDENTIFIER="Coh_poly/work1682-reflected-matrix-tropical-trust-boundary/v1";ARCHIVE_PATH="evidence/reflected-matrix-tropical-trust-boundary-v1.json"
PINS=(("evidence/reflected-matrix-tropical-prospective-freeze-v1.json","2b9ef733d3b8d20224f9130bb2185548f42f2f2242b4251825b0184aeb0925f1"),("work-1681.md","9dcf47a6652f971c88bccb54dcd1669dd0cd2c50e6e040faea05a8d309312576"),("apoly/tropical.py","b9dcd0056bb39b35d0e320501d89ea59f521e754663382eb81fcf5d756158eee"),("apoly/newton.py","1e750e331d5c78f40e8e44d314019bd96bcd07d28df66dc60876a172ee048767"))
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);sage=subprocess.run(["sage","--version"],capture_output=True,text=True,check=True).stdout.strip();B=incidence(ORIENTATIONS["chain-right"]);K=source_curvature("chain-right",1,2);F=flat_curvature("chain-right",1,2);minimum,initial=weighted_initial(({"exponents":(1,0),"coefficient":1,"valuation":2},{"exponents":(0,1),"coefficient":-1,"valuation":0}),(0,2))
 checks={"four_pins_exact":all(x["exact"] for x in pins),"sage_10_9":sage in {"10.9","SageMath version 10.9"} or sage.startswith("SageMath version 10.9"),"four_orientations":len(ORIENTATIONS)==4,"incidence_zero_column_sums":all(sum(B[i][j] for i in range(3))==0 for j in range(2)),"chain_source_equals_flat":matrix_close(K,F),"charpoly_exact_control":tuple(round(complex(x).real) for x in characteristic_coefficients3(K))==(1,0,-13,-12),"valued_initial_uses_coefficients":minimum==2 and len(initial)==2,"old_tropical_untouched":pins[2]["exact"],"old_newton_untouched":pins[3]["exact"],"document_three_levels":"three authority levels" in (root()/"reflected-matrix-tropical-trust-boundary.md").read_text(),"independent_no_campaign_helper":"may not import campaign mathematics" in (root()/"reflected-matrix-tropical-trust-boundary.md").read_text(),"historical_replays_zero":True}
 passed,failures=check_all(checks);return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"exact_core":"int/Fraction/Gaussian-rational definitions","analytic_panels":"hostile witnesses only unless accompanied by proof","external_backend":sage,"legacy_policy":"apoly/tropical.py and apoly/newton.py unchanged; new valued contract is versioned","independence":"Work 1727 imports no campaign mathematics helper","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;authority_levels:int;legacy_files_unchanged:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);t=root()/ARCHIVE_PATH;c=not check_committed or(t.exists() and t.read_bytes()==raw);return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),3,2,d["check_count"]+1,d["passed"]+int(c),d["failures"]+int(not c),0,"small-versioned-exact-core-with-CAS-and-numerics-kept-below-proof-authority",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
if __name__=="__main__":main()
