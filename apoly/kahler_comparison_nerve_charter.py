"""Work 1553: seal the Kähler comparison-nerve campaign charter."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1553-kahler-comparison-nerve-charter/v1"
ARCHIVE_PATH="evidence/Kahler-comparison-nerve-charter-v1.json"
EXPECTED_ARCHIVE_SHA256="193d2f82d82838b4b90b3dac3aaa05c17a01865e66c964ba0a1cc852acb706b9"
EXPECTED_REPORT_DIGEST="c7e3754d1d6d59280ececc1b7eade5e38bd317beda2395651458941b23163227"
PINS=(
 ("theory-84.md","50e34391a2d580c040387a7aa791cf4d2d11a059e77ab04d7fbb1041c851d103"),
 ("work-901.md","f23bfc8d1502c3b27a06523265ebea24aab494032e0dcddd41856c2990c1d646"),
 ("evidence/kahler-conjecture-interfaces-v1.json","15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
 ("global-relation-complex-roadmap.md","bbf8d07c555a7abf3f5a2dd4c1900e85561830714040540ad3ca28a15cf6c5c3"),
)
GATES=(("charter-source-freeze",1553,1555),("presentation-nerve",1556,1559),("moment-star-admissibility",1560,1563),("seminorm-completion",1564,1567),("conjecture-5.8",1568,1571),("conjecture-7.10",1572,1575),("flow-completeness",1576,1578),("finite-slicing",1579,1581),("reflection-integration",1582,1583),("publication",1584,1584))
PLANES=("source statement","presentation algebra","star algebra","positive moment representation","universal seminorm","Cstar completion","pro-Cstar topology","harmonic path and filtration","source mass flow","non-Archimedean harmonic norm","microlocal slicing","finite evidence","heuristic search")
FORBIDDEN=("bounded theorem closes Conjecture 5.8","algebra isomorphism supplies star or moment","contractivity supplies isometry","positive pushforward reflects admissibility","graph harmonicity is a source harmonic path","phase concentration is a slicing","surrogate energy answers Question 5.18","finite compactness removes spherical completeness","painted local data supply a global family","search promotes a theorem")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-comparison-nerve-campaign.md").read_text()
 checks={"four_pins_exact":all(x["exact"] for x in pins),"thirty_two_works":sum(b-a+1 for _,a,b in GATES)==32 and GATES[0][1]==1553 and GATES[-1][2]==1584,"ten_contiguous_gates":len(GATES)==10 and all(GATES[i][2]+1==GATES[i+1][1] for i in range(9)),"thirteen_authority_planes":len(PLANES)==13,"ten_forbidden_promotions":len(FORBIDDEN)==10,"conjecture_5_8_primary":"Conjecture 5.8 is the primary theorem target" in text,"five_interfaces_named":all(x in text for x in ("Conjecture 5.8","Conjecture 7.10","Conjecture 3.4","Question 5.18","Question 6.24")),"curvature_retained":text.count("\\kappa")>=1,"completion_ladder":"positive representations" in text and "completion" in text,"search_zero_authority":"cannot establish a source theorem" in text,"no_history_replay":"No historical Work is replayed" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"works":tuple(range(1553,1585)),"gates":GATES,"authority_planes":PLANES,"forbidden_promotions":FORBIDDEN,"governing_rule":"freeze evidence, not ontology","primary_target":"Conjecture 5.8 generated-presentation completion descent","pressure_tests":("Conjecture 7.10 next-rank harmonic path","Question 5.18 source mass flow","Question 6.24 higher-rank non-spherical completeness","Conjecture 3.4 finite full-slicing laboratory"),"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;works:int;gates:int;authority_planes:int;forbidden_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["works"]),len(d["gates"]),len(d["authority_planes"]),len(d["forbidden_promotions"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"thirty-two-work-source-facing-comparison-nerve-campaign-sealed-with-Conjecture-5.8-primary-and-four-independent-pressure-tests",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
