"""Work 1680: freeze source, matrix, BGP, and tropical conventions."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1680-reflected-matrix-tropical-source-model-contract/v1"
ARCHIVE_PATH="evidence/reflected-matrix-tropical-source-model-contract-v1.json"
PINS=(
 ("evidence/reflected-matrix-tropical-incidence-charter-v1.json","35c489e0b150fc0e4c520098ce23d74de37e9f6b64761b7c1099c662708e69a7"),
 ("work-1679.md","f1a02dca5621e8d47be6392f7e8c4190e0c5bb8ea44079dcf8770d215d4e8b5b"),
 ("evidence/Kahler-comparison-nerve-source-contract-v1.json","91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
)
ORIENTATIONS=("1->2->3","1<-2<-3","1<-2->3","1->2<-3")
SOURCE_IMPORTS=(
 ("5.2","Omega=sum_arrows[rho(a)^*,rho(a)]+sum_vertices z_i e_i"),
 ("5.15","mass=tr|Omega|; h^-1 hdot=-arg(Omega)"),
 ("5.8/5.10","sink reflection uses incoming kernel and guarded Kahler quotient"),
)
OBSERVERS=("source-idempotent-curvature","flattened-adjacency-curvature","diagonal-incidence-shadow","cross-arm-residual","spectrum","eigenprojector","valued-initial-ideal")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"reflected-matrix-tropical-source-model-contract.md").read_text()
 checks={
  "three_pins_exact":all(x["exact"] for x in pins),"four_orientations":len(ORIENTATIONS)==4,
  "three_source_imports":len(SOURCE_IMPORTS)==3,"seven_observers":len(OBSERVERS)==7,
  "source_formula_is_sum_of_commutators":"\\sum_e[R_e^*,R_e]" in text,
  "flattened_formula_has_cross_residual":"R_{\\rm cross}=\\sum_{e\\ne f}" in text,
  "middle_and_endpoint_BGP_separated":"chain endpoint produces a\nzero-dimensional endpoint" in text,
  "nontrivial_valuation":"non-Archimedean valuation" in text,
  "initial_coefficients_retained":"residue\ncoefficient" in text,
  "formal_involution_independent":"independent symbols" in text,
  "source_url_pinned":"2609.00978v1" in text,"no_history_replay":"No\nhistorical Work is replayed" in text,
 }
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
  "source":{"title":"Towards Categorical Kahler Geometry","arxiv":"2609.00978v1","imports":SOURCE_IMPORTS},
  "orientations":ORIENTATIONS,"observers":OBSERVERS,"incidence_convention":"column=head-tail",
  "source_curvature":"sum individual arrow commutators","flat_curvature":"commutator after summing arrows",
  "cross_residual":"sum over ordered unequal arrow pairs","BGP_guard":"sink/source and kernel/cokernel rank",
  "tropical_convention":"min of coefficient valuation plus exponent pairing; residue coefficients retained",
  "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;orientations:int;observers:int;source_imports:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);t=root()/ARCHIVE_PATH;c=not check_committed or(t.exists() and t.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["orientations"]),len(d["observers"]),len(d["source"]["imports"]),d["check_count"]+1,d["passed"]+int(c),d["failures"]+int(not c),0,"source-idempotent-and-flattened-matrix-observers-separated-before-probing",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
if __name__=="__main__":main()
