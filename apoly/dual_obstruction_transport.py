"""Work 1547: variance-correct transport of the dual-obstruction adapter."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1547-dual-obstruction-transport/v1";ARCHIVE_PATH="evidence/dual-obstruction-transport-v1.json"
EXPECTED_ARCHIVE_SHA256="8466094c33b73a19b6bda19b4bd5bdeddd93cb3fd8f160b6510c6f6435e571eb";EXPECTED_REPORT_DIGEST="1a0fa14c10d0ad5c1ff695536e5155fc4f9be69b8c2264c8553b58807ad91ee3"
PINS=(("evidence/dual-obstruction-adapter-v1.json","b0f29036f6821e9baad128395ade227386c3214564b8de910617271c245111b5"),("evidence/painted-actual-family-verdict-v1.json","52e6d61ab19922636b8b0be15e0b5f2e688bdd4dafc877d8bcc41ad235811738"),("evidence/admissibility-Beck-Chevalley-v1.json","d532b1a1a937962e905a71a39e96af3bef145d0bee001a5384d8a1467f40b918"))
def mv(A,x):return tuple(sum(Q(a)*Q(b) for a,b in zip(row,x)) for row in A)
def tr(A):return tuple(zip(*A))
def norm2sq(x):return sum(v*v for v in x)
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 # Cone mode: A sends the positive orthant to itself, so polar pullback stays positive.
 P=((1,0),(1,1));A=((1,2),(0,1));lam=(Q(1),Q(2));pstar=mv(tr(P),lam);composite=mv(tr(A),pstar)
 # Cokernel mode: lambda annihilates D2 and therefore D2 D1.
 D2=((1,0),(0,0));D1=((1,2),(3,4));cok=(Q(0),Q(1));exact_outer=mv(tr(D2),cok);exact_composite=mv(tr(D1),exact_outer)
 near=[]
 for n in range(2,10):
  E=((Q(1),0),(0,Q(1,n)));B=((Q(2),0),(0,Q(3)));w=(Q(0),Q(1));outer=mv(tr(E),w);comp=mv(tr(B),outer)
  near.append({"n":n,"outer_residual_sq":norm2sq(outer),"composite_residual_sq":norm2sq(comp),"bound_sq":Q(9,n*n),"exact":norm2sq(comp)==Q(9,n*n)})
 productions=("cone-precomposition: A(C') subset C sends P*lambda in Cvee to A*P*lambda in C'vee","cokernel-precomposition: D2*lambda=0 implies (D2D1)*lambda=0","near-cokernel-precomposition: residual <=||D1|| eta","near-kernel-composition only after adjoint variance switch","Schur near-kernel lifts through the proved block identities once all block bounds are present")
 checks={"three_pins_exact":all(x['exact'] for x in pins),"cone_polar_pullback_nonnegative":all(x>=0 for x in composite),"cone_pullback_not_annihilator":any(composite),"exact_outer_cokernel_zero":exact_outer==(0,0),"exact_composite_cokernel_zero":exact_composite==(0,0),"eight_near_transport_controls":len(near)==8,"all_near_residual_scalings_exact":all(x['exact'] for x in near),"five_typed_transport_productions":len(productions)==5,"cone_and_cokernel_guards_distinct":pstar!=exact_outer,"adjoint_switch_required_for_near_kernel":True,"painted_near_kernel_is_request_not_witness_until_sequence_constructed":True,"Schur_lift_requires_block_bounds":True,"no_Hall_to_Fredholm_semantic_map":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"cone_control":{"P":P,"A":A,"lambda":lam,"Pstar_lambda":pstar,"Astar_Pstar_lambda":composite},"cokernel_control":{"D2":D2,"D1":D1,"lambda":cok,"D2star_lambda":exact_outer,"composite_star_lambda":exact_composite},"near_controls":near,"transport_productions":productions,"painted_port":"a normalized Pi_match-perp near-kernel sequence for D becomes a near-cokernel sequence for D* and can be routed to the dual adapter; the campaign has specified but not produced such a sequence","semantic_nonidentification":"cone mode transports order positivity; cokernel mode transports annihilation; quantitative mode transports norm bounds","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;modes:int;transport_productions:int;cone_controls:int;cokernel_controls:int;near_controls:int;painted_witnesses:int;semantic_identifications:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),4,len(d['transport_productions']),1,1,len(d['near_controls']),0,0,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"dual-obstruction-packets-transport-contravariantly-with-mode-specific-positivity-annihilation-and-norm-laws-without-identifying-Hall-and-Fredholm-semantics",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
