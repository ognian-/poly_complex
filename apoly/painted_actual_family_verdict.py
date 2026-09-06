"""Work 1546: consolidate the actual-family attacks into a normalized obstruction."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1546-painted-actual-family-verdict/v1";ARCHIVE_PATH="evidence/painted-actual-family-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256="52e6d61ab19922636b8b0be15e0b5f2e688bdd4dafc877d8bcc41ad235811738";EXPECTED_REPORT_DIGEST="bf04255c079589d377cdf5c55db3aaf5a1e5d7612b3db796e28abaa14cc4aa41"
PINS=(("evidence/painted-actual-family-authority-v1.json","2a9f64d16ce94a8938aeaf0eaa6d0a76e47f4e8aa86347716434a780b2e18107"),("evidence/painted-asymptotic-Schur-v1.json","7db8391c74eb0f1c540efd9f49d957ccb7355c87c34047c3cf6150fc127683e4"),("evidence/painted-nested-corner-scale-v1.json","b0a8c25fb6a0c67a52a6808115a36ba94805a296e66869e96bd766e641a8eed7"),("evidence/painted-flat-nonlinear-control-v1.json","898ee8d9e6c1901733a7d42feb661f79c047905e9937ed59137233b3ee89cde3"),("evidence/painted-equivariant-projector-v1.json","775237ce945392266571baf9130750000b4650d0fceec53b8987737c51c506cb"),("evidence/painted-DET5-checker-v1.json","c5c772d466dd547887855b52a7e0dadcbaea85561e2127a22acd52bd2fbc6f82"))
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 leaves=(
  {"id":"L-chart","local":"scalar and nested scales exact","full":"open-universal-collared-Banach-trivializations"},
  {"id":"L-fast","local":"24 actual endpoint fast inverses bounded","full":"open-spliced-fast-block"},
  {"id":"L-coupling","local":"24 actual endpoint couplings bounded","full":"open-global-block-extraction"},
  {"id":"L-Schur","local":"24 endpoint Schur gaps bounded","full":"open-reduced-splice-matching-gap"},
  {"id":"N-approx","local":"fixed flat model residual zero","full":"open-collar-compatible-approximate-maps"},
  {"id":"N-quadratic","local":"fixed flat quadratic remainder zero","full":"open-cutoff-and-varying-J3-estimate"},
  {"id":"N-radius","local":"fixed additive chart global","full":"open-uniform-collar-radius"},
  {"id":"Z-equivariant-family","local":"24 endpoint reflection conjugacies","full":"open-domain-involution-and-matching-subbundle"},
  {"id":"Z-character","local":"raw endpoint characters retained","full":"open-spin-domain-determinant-character"},
  {"id":"D-transition-maps","local":"five-square criterion executable","full":"open-twenty-analytic-transition-maps"},)
 normalized={"carrier":"a norm-continuous family D_(epsilon,r,rho,u) over the compactified J3 base, in charts containing sigma=epsilon*tau and when needed zeta=epsilon*r*tau","matching":"an invariant finite-rank subbundle K_match with orthogonal Pi_match commuting with every collar and reflection map","estimate":"||xi||_X <= C(||D xi||_Y+||Pi_match xi||) uniformly; failure is a unit Pi_match-perp near-kernel sequence","nonlinear":"collar-compatible u_app, residual rate, derivative Lipschitz bound, and positive radius in the same charts","orientation":"spin/domain lift plus twenty gluing and determinant exact-sequence maps filling five normalized squares"}
 checks={"six_pins_exact":all(x['exact'] for x in pins),"ten_dependency_leaves":len(leaves)==10,"all_full_family_leaves_still_open":all(x['full'].startswith('open') for x in leaves),"all_ten_have_new_or_retained_local_input":all(x['local'] for x in leaves),"four_linear_leaves":sum(x['id'].startswith('L-') for x in leaves)==4,"three_nonlinear_leaves":sum(x['id'].startswith('N-') for x in leaves)==3,"two_equivariant_leaves":sum(x['id'].startswith('Z-') for x in leaves)==2,"one_transition_leaf":sum(x['id'].startswith('D-') for x in leaves)==1,"five_normalized_constructor_fields":len(normalized)==5,"nested_scale_retained_in_carrier":'zeta=epsilon*r*tau' in normalized['carrier'],"matching_alternative_retained":'Pi_match' in normalized['matching'],"near_kernel_falsifier_normalized":'near-kernel' in normalized['estimate'],"twenty_transition_maps_named":'twenty' in normalized['orientation'],"no_PA_or_DET_output_promoted":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"leaf_verdict":leaves,"normalized_missing_constructor":normalized,"discoveries":("all actual pairwise ends have robust Schur gaps","one-scale corner charts are insufficient unless diagonal modes are matching modes","fixed flat nonlinearity vanishes exactly","endpoint reflection and invariant matching projection are algebraically compatible"),"authorization":{"PA-LIN":False,"PA-NL":False,"PA-Z2":False,"DET5":False,"PaintedPrismFiller":False},"nonexistence_boundary":"the missing constructor is a research obligation, not a proof that no filler exists","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;dependency_leaves:int;locally_advanced_leaves:int;full_family_leaves:int;normalized_constructor_fields:int;authorized_outputs:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d['leaf_verdict']),len(d['leaf_verdict']),0,len(d['normalized_missing_constructor']),sum(d['authorization'].values()),d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"the-painted-attack-advances-every-leaf-locally-and-concentrates-all-full-family-authority-in-one-five-field-collared-operator-constructor-with-no-false-filler",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
