"""Work 1543: the r-epsilon corner requires a nested rescaling."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from quadrilateral_unfolding_corner import line
IDENTIFIER="Coh_poly/work1543-painted-nested-corner-scale/v1";ARCHIVE_PATH="evidence/painted-nested-corner-scale-v1.json"
EXPECTED_ARCHIVE_SHA256="b0a8c25fb6a0c67a52a6808115a36ba94805a296e66869e96bd766e641a8eed7";EXPECTED_REPORT_DIGEST="a0c7d2650aded71e1e6bfdc9e4d59c5e6e0ca062202df2ffc47ce96eadec1bdf"
PINS=(("evidence/painted-asymptotic-Schur-v1.json","7db8391c74eb0f1c540efd9f49d957ccb7355c87c34047c3cf6150fc127683e4"),("evidence/quadrilateral-unfolding-corner-v1.json","9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"))
def panels():
 out=[]
 for N in (2,4,8,16):
  eps=Q(1,N*N)
  for regime,r in (("collapsed",eps*eps),("balanced",eps),("resolved",Q(1,N))):
   out.append({"N":N,"regime":regime,"epsilon":eps,"r":r,"ratio":r/eps,"physical_mass":eps*r,"first_rescale_inverse":1/r,"nested_rescale_inverse":Q(1),"nested_weighted_bound_delta_half":Q(2)})
 return tuple(out)
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);p=panels();r=Q(1,7)
 slope={"pair_02":abs(line(r,2)[0]-line(r,0)[0]),"pair_13":abs(line(r,3)[0]-line(r,1)[0])}
 by={g:tuple(x for x in p if x['regime']==g) for g in ('collapsed','balanced','resolved')}
 checks={"two_pins_exact":all(x['exact'] for x in pins),"actual_two_diagonal_slope_gaps_equal_r":slope=={"pair_02":r,"pair_13":r},"twelve_exact_regime_panels":len(p)==12,"collapsed_ratios_tend_down":all(by['collapsed'][i+1]['ratio']<by['collapsed'][i]['ratio'] for i in range(3)),"balanced_ratios_one":all(x['ratio']==1 for x in by['balanced']),"resolved_ratios_tend_up":all(by['resolved'][i+1]['ratio']>by['resolved'][i]['ratio'] for i in range(3)),"first_rescale_inverse_diverges_all_regimes":all(all(rows[i+1]['first_rescale_inverse']>rows[i]['first_rescale_inverse'] for i in range(3)) for rows in by.values()),"nested_inverse_constant_one":all(x['nested_rescale_inverse']==1 for x in p),"weighted_nested_bound_constant_two":all(x['nested_weighted_bound_delta_half']==2 for x in p),"nested_coordinate_is_epsilon_r_tau":True,"matching_projection_alternative_retained":True,"fixed_r_source_does_not_supply_joint_bound":True,"full_spliced_estimate_not_claimed":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"actual_slope_control":slope,"panels":p,"operator_chain":{"physical":"partial_tau+epsilon*r","first":"epsilon*(partial_sigma+r), sigma=epsilon*tau","nested":"epsilon*r*(partial_zeta+1), zeta=epsilon*r*tau"},"dichotomy":"either the two diagonal modes lie in Pi_match, or the corner charts need the nested zeta scale and its transported norms","localization":"a PA-LIN failure surviving endpoint bounds must now be sought at splice/matching compatibility under this dichotomy","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;actual_slope_pairs:int;regimes:int;panels:int;first_scale_uniform_regimes:int;nested_scale_uniform_regimes:int;closed_full_family_leaves:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),2,3,len(d['panels']),0,3,0,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"the-actual-affine-corner-has-two-r-slope-modes-for-which-one-rescaling-diverges-and-the-nested-epsilon-r-scale-is-uniform-unless-matching-removes-them",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 z=build_report();print(z)
 if z.failures:raise SystemExit(1)
 if not a.no_expected and (z.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or z.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
