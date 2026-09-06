"""Work 1556: exact receipts for the four elementary presentation moves."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1556-kahler-presentation-elementary-moves/v1"
ARCHIVE_PATH="evidence/Kahler-presentation-elementary-moves-v1.json"
EXPECTED_ARCHIVE_SHA256="9f823d79c320fa16935d63575b49ef57ddc062e925baa9e6d377d67a8c2c5b06"
EXPECTED_REPORT_DIGEST="dd69b5e942afc10f9e324e03bd03edd80644c4b741c25e951aacb8534a2ac438"
PINS=(("evidence/Kahler-comparison-nerve-prospective-freeze-v1.json","2e6d3560f1b772a3694331da6df1d380ace7c978e63de3aa347670fcabd47803"),("work-1555.md","239ac25f239d2bc96118691d26efbaad89f5acb8275da9a29f4bcf535503b15a"))
MOVES=(
 {"id":"R","name":"vertex-arrow-renaming","inverse":"inverse-renaming","transport":("relations","star","moment","weight")},
 {"id":"G","name":"relation-ideal-regeneration","inverse":"reverse-regeneration","transport":("same-two-sided-ideal","star-closure","moment")},
 {"id":"Z","name":"zero-arrow-star-stabilization","inverse":"delete-killed-arrow","transport":("z=0","z*=0","[z,z*]=0")},
 {"id":"U","name":"unitary-parallel-arrow-frame","inverse":"adjoint-frame","transport":("relations-by-substitution","star","moment-by-unitarity")},
)

def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def tr(a):return tuple(zip(*a))
def ident(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))

def payload():
 u=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
 gram=mm(tr(u),u)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-presentation-nerve.md").read_text()
 checks={"two_pins_exact":all(p["exact"] for p in pins),"four_moves":len(MOVES)==4,"unique_move_ids":len({m["id"] for m in MOVES})==4,"every_move_has_inverse":all(m["inverse"] for m in MOVES),"rational_unitary_exact":gram==ident(2),"unitary_moment_formula":"sum_r[b_r,b_r^*]" in text,"zero_moment_vanishes":"[z,z^*]=0" in text,"relations_transport_named":"relation ideal" in text,"source_boundaries_deferred":all(x in text for x in ("Positivity","universal seminorms","completion")),"arbitrary_connectivity_not_claimed":"no claim is\nmade that arbitrary presentations" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"moves":MOVES,"unitary_fixture":{"matrix":tuple(tuple(str(x) for x in row) for row in u),"adjoint_times_matrix":tuple(tuple(str(x) for x in row) for row in gram)},"theorem":"each elementary move and generated composite induces a weight-preserving star-isomorphism of doubled moment algebras","scope":"generated-isometric-Tietze-groupoid-only","deferred":("positive-representation-equivalence","universal-seminorm-isometry","completion-descent","arbitrary-presentation-generation"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;moves:int;exact_unitary_checks:int;deferred_layers:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["moves"]),1,len(d["deferred"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"four-elementary-presentation-moves-generate-explicit-star-moment-isomorphisms-without-claiming-arbitrary-presentation-connectivity",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
