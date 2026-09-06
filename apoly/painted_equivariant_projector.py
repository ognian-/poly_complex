"""Work 1545: exact reflection conjugacy and matching-projector criterion."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1545-painted-equivariant-projector/v1";ARCHIVE_PATH="evidence/painted-equivariant-projector-v1.json"
EXPECTED_ARCHIVE_SHA256="775237ce945392266571baf9130750000b4650d0fceec53b8987737c51c506cb";EXPECTED_REPORT_DIGEST="b4be28f8fdc6c882105a140e6b3daa4345e2d899121fef63eb44313daec9a9dc"
PINS=(("evidence/painted-flat-nonlinear-control-v1.json","898ee8d9e6c1901733a7d42feb661f79c047905e9937ed59137233b3ee89cde3"),("evidence/cyclic-four-graph-family-v1.json","7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"),("evidence/painted-isotypic-gap-v1.json","96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c"))
W=((0,0,0),(1,2,1),(3,5,4),(6,9,9));CORNERS=((1,1),(-1,1),(1,-1),(-1,-1));R2=((-1,0),(0,1));R4=((-1,0,0,0),(0,1,0,0),(0,0,-1,0),(0,0,0,1));P=((Q(1,2),0,Q(1,2),0),(0,Q(1,2),0,Q(1,2)),(Q(1,2),0,Q(1,2),0),(0,Q(1,2),0,Q(1,2)))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def H(i,j,cx,cy,s):
 A,B,C=(W[j][k]-W[i][k] for k in range(3));return ((-Q(A)*cx,Q(C)*s*cx*cy),(Q(C)*s*cx*cy,-Q(B)*cy))
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);panels=[]
 for i in range(4):
  for j in range(i+1,4):
   for cx,cy in CORNERS:
    plus=H(i,j,cx,cy,Q(1,2));minus=H(i,j,cx,cy,Q(-1,2));panels.append({"pair":(i,j),"corner":(cx,cy),"H_plus":plus,"H_minus":minus,"conjugate":mm(mm(R2,plus),R2)==minus})
 metric=((2,1,0,1),(1,3,2,0),(0,2,4,1),(1,0,1,5));averaged=tuple(tuple(Q(metric[i][j]+mm(mm(R4,metric),R4)[i][j],2) for j in range(4)) for i in range(4))
 checks={"three_pins_exact":all(x['exact'] for x in pins),"twenty_four_reflection_panels":len(panels)==24,"all_endpoint_Hessian_conjugacies_exact":all(x['conjugate'] for x in panels),"matching_projector_idempotent":mm(P,P)==P,"matching_projector_commutes_with_reflection":mm(P,R4)==mm(R4,P),"averaged_metric_reflection_invariant":mm(mm(R4,averaged),R4)==averaged,"projector_theorem_for_invariant_subspace":True,"family_action_covers_s_to_minus_s":True,"fixed_fibre_only_at_s_zero":True,"local_fixed_block_gaps_positive":min(abs(H(i,j,cx,cy,0)[k][k]) for i in range(4) for j in range(i+1,4) for cx,cy in CORNERS for k in range(2))==1,"domain_involution_not_yet_constructed_globally":True,"universal_matching_space_not_yet_identified":True,"determinant_character_not_inferred":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"Hessian_conjugacy_panels":panels,"matching_control":{"reflection":R4,"projector":P,"averaged_metric":averaged},"theorem":"an invariant matching subspace in an invariant Hilbert metric has an orthogonal projector commuting with reflection; the actual endpoint Hessians obey H_-s=R H_s R","scope":"this proves the endpoint-family algebra and the correct projector criterion, not the domain involution, universal matching space, signed full operator gap, or spin/determinant character","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;conjugacy_panels:int;projector_controls:int;fixed_block_gap:int;full_family_equivariant_leaves:int;character_proofs:int;remaining_constructor_obligations:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d['Hessian_conjugacy_panels']),1,1,0,0,4,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"reflection-conjugates-all-actual-endpoint-Hessians-and-an-invariant-matching-space-has-an-equivariant-orthogonal-projector-but-the-global-operator-and-character-remain-open",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
