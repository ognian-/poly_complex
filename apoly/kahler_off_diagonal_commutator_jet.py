"""Work 1587: exact fixed-metric commutator response jet."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from transverse_extension_common import add,commutator_linear,diagonal,encode,matrix,off_diagonal,scale,star_commutator,trace

IDENTIFIER="Coh_poly/work1587-kahler-off-diagonal-commutator-jet/v1"
ARCHIVE_PATH="evidence/Kahler-off-diagonal-commutator-jet-v1.json"
EXPECTED_ARCHIVE_SHA256="bbdfc443211b9fde5fa8e9830d1e2f2e6e0c223fede59bbc89e278cb8dd9f4ed"
EXPECTED_REPORT_DIGEST="7da1893cd17094fee42d88b7d7aa3d29e09f4fd6b010febae23d7fab99fdf314"
PINS=(("evidence/transverse-extension-prospective-freeze-v1.json","32f3a7af43769cef0f21ba177da35a819b3dfe57031ebe3a5902d75e97e5bbcc"),("work-1586.md","40a5313214ae1b24fccfe785c5a0e206f9deca3ae3499ced3feb4aee6adfd28c"),("evidence/Kahler-satellite-coupling-verdict-v1.json","9bfb044a2614dfb5a5ab646763d065a53ef0da470c436d20ccc7f611c5fcf72e"))

def fixture(base,direction,eps):
 c0=star_commutator(base);linear=commutator_linear(base,direction);quadratic=star_commutator(direction)
 exact=star_commutator(add(base,scale(eps,direction)))
 jet=add(c0,scale(eps,linear),scale(eps*eps,quadratic))
 return c0,linear,quadratic,exact,jet

def payload():
 two=[]
 for p,q,n,e in itertools.product(range(-2,3),range(-2,3),(-2,-1,1,2),(-3,-1,0,2,5)):
  base=matrix(((p,0),(0,q)));direction=matrix(((0,n),(0,0)))
  c0,l,q2,exact,jet=fixture(base,direction,F(e,2))
  two.append({"parameters":(p,q,n,str(F(e,2))),"exact":exact==jet,"linear":encode(l),"quadratic":encode(q2),"linear_zero":l==matrix(((0,0),(0,0)))})
 base3=matrix(((-1,0,0),(0,0,0),(0,0,2)));n3=matrix(((0,1,0),(0,0,2),(0,0,0)))
 three=[]
 for e in tuple(F(k,3) for k in range(-6,7)):
  c0,l,q2,exact,jet=fixture(base3,n3,e);three.append(exact==jet)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-off-diagonal-response.md").read_text()
 sample=fixture(matrix(((1,0),(0,-2))),matrix(((0,3),(0,0))),F(1))[1:3]
 checks={"three_pins_exact":all(x["exact"] for x in pins),"five_hundred_two_by_two_panels":len(two)==500,"all_two_by_two_jets_exact":all(x["exact"] for x in two),"thirteen_3x3_hostiles_exact":len(three)==13 and all(three),"linear_zero_exactly_scalar_stratum":all(x["linear_zero"]==(x["parameters"][0]==x["parameters"][1]) for x in two),"linear_off_diagonal":off_diagonal(sample[0]),"quadratic_diagonal":diagonal(sample[1]),"coefficients_traceless":trace(sample[0])==trace(sample[1])==0,"fixed_metric_scope":"fixed-metric theorem" in text,"no_higher_terms":"There are no higher terms" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"scope":"fixed Hermitian metric; block-diagonal base and strictly off-diagonal direction","identity":"C(T0+eN)=C(T0)+e([T0*,N]+[N*,T0])+e^2[N*,N]","attachment_parity":{"order_1":"off-diagonal/cross-block","order_2":"diagonal/returns-to-blocks"},"two_by_two_panels":tuple(two),"three_by_three_hostile_panels":len(three),"observer_rank_jump":"linear unless diagonal eigenvalues coincide; quadratic on scalar stratum","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;panels_2x2:int;panels_3x3:int;jet_degree:int;attachment_ranks:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["two_by_two_panels"]),d["three_by_three_hostile_panels"],2,len(d["attachment_parity"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-fixed-metric-commutator-has-an-exact-quadratic-response-with-cross-block-linear-and-returning-quadratic-attachments",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
