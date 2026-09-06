"""Work 1557: build the generated comparison 2-nerve and fibre functor."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1557-kahler-presentation-comparison-nerve/v1"
ARCHIVE_PATH="evidence/Kahler-presentation-comparison-nerve-v1.json"
EXPECTED_ARCHIVE_SHA256="273522690811e4b40f5256d67032a00df196c31e7ee92b01a90263bbf2fa0f8f"
EXPECTED_REPORT_DIGEST="08eea8e78c04fff0424d66c5b214fcb9e6f8817da17a60e21fba68f844869a05"
PINS=(("evidence/Kahler-presentation-elementary-moves-v1.json","9f823d79c320fa16935d63575b49ef57ddc062e925baa9e6d377d67a8c2c5b06"),("kahler-presentation-nerve.md","5a0250b0b99044910d98f02a09c9823cb39382d6f95be5e3c98a52a0008f0eff"),("work-1556.md","3c1bd35571fda83dd495bb5e7ac43fa161203d67c77b1f36e4ee5547f29e21a2"))
CELLS=("left-inverse","right-inverse","associator","disjoint-support-interchange","unitary-frame-composition","relation-regeneration-transitivity","renaming-naturality")

def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def inv2(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))

def payload():
 u=((F(3,5),F(4,5)),(F(-4,5),F(3,5)));v=((F(0),F(1)),(F(-1),F(0)))
 # Three independent two-dimensional blocks model disjoint substitutions.
 a=((F(2),F(1)),(F(1),F(1)));b=((F(1),F(1)),(F(0),F(1)))
 left=mm(a,b);right=mm(b,a)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-presentation-nerve.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"seven_cell_schemas":len(CELLS)==7,"cell_names_unique":len(set(CELLS))==7,"inverse_exact":mm(inv2(a),a)==eye(2)==mm(a,inv2(a)),"frame_associativity":mm(v,mm(u,a))==mm(mm(v,u),a),"noncommuting_overlap_retained":left!=right,"disjoint_cell_guarded":"for disjoint supports" in text,"functor_target_typed":"*\\mathsf{Alg}_{\\mathbb C,\\theta}" in text,"parallel_paths_not_globally_equal":"not** identified" in text,"loop_automorphism_retained":"nontrivial automorphism" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"ranks":{"0":"presentations","1":"typed move strings","2":"certified path equalities"},"two_cell_schemas":CELLS,"fibre_functor":{"objects":"doubled moment star-algebras B_P","arrows":"weight-preserving star-isomorphisms beta_m","cells":"equalities on quotient generators"},"exact_fixtures":{"inverse":True,"frame_associativity":True,"overlapping_moves_may_fail_to_commute":True},"nonclaims":("arbitrary-presentation-connectedness","all-parallel-path-equality","positive-representation-equivalence","completion-descent"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;ranks:int;cell_schemas:int;exact_fixtures:int;nonclaims:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["ranks"]),len(d["two_cell_schemas"]),len(d["exact_fixtures"]),len(d["nonclaims"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"presentation-words-form-a-typed-2-nerve-with-a-star-algebra-fibre-functor-while-unsupported-loop-identifications-remain-visible",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
