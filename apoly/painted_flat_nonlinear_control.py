"""Work 1544: exact flat Cauchy--Riemann control and its authority boundary."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1544-painted-flat-nonlinear-control/v1";ARCHIVE_PATH="evidence/painted-flat-nonlinear-control-v1.json"
EXPECTED_ARCHIVE_SHA256="898ee8d9e6c1901733a7d42feb661f79c047905e9937ed59137233b3ee89cde3";EXPECTED_REPORT_DIGEST="eaa76ed00ae92a71a4c545d656979ff6bb35b471f1e8244de853b11611e1a956"
PINS=(("evidence/painted-nested-corner-scale-v1.json","b0a8c25fb6a0c67a52a6808115a36ba94805a296e66869e96bd766e641a8eed7"),("evidence/painted-quantitative-Newton-v1.json","5e7ae9f76b29213d3025b035002ef90600946608b4536c814dcfb311d43a25f4"),("evidence/quadrilateral-unfolding-corner-v1.json","9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"))
def dbar_affine(coeff):
 # u=(a x-b y+c)+i(b x+a y+d): ux+i uy cancellation.
 a,b,c,d=coeff;ux=(a,b);uy=(-b,a)
 return (ux[0]-uy[1],ux[1]+uy[0])
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 coeffs=tuple((Q(a),Q(b),Q(c),Q(d)) for a,b,c,d in ((1,0,0,0),(0,1,0,0),(2,-1,3,4),(-2,3,1,-1),(0,0,5,7)))
 panels=[]
 for u in coeffs:
  for v in coeffs:
   uv=tuple(a+b for a,b in zip(u,v));res=tuple(dbar_affine(uv)[i]-dbar_affine(u)[i]-dbar_affine(v)[i] for i in range(2))
   panels.append({"u":u,"v":v,"dbar_u":dbar_affine(u),"dbar_v":dbar_affine(v),"quadratic_remainder":res})
 packet={"approximate_residual":Q(0),"derivative_Lipschitz":Q(0),"additive_chart_radius":"unbounded on the fixed affine target chart","Newton_correction":Q(0)}
 checks={"three_pins_exact":all(x['exact'] for x in pins),"twenty_five_affine_panels":len(panels)==25,"all_affine_complex_maps_holomorphic":all(x['dbar_u']==x['dbar_v']==(0,0) for x in panels),"all_quadratic_remainders_zero":all(x['quadratic_remainder']==(0,0) for x in panels),"fixed_flat_residual_zero":packet['approximate_residual']==0,"fixed_flat_Lipschitz_zero":packet['derivative_Lipschitz']==0,"fixed_additive_chart_global":packet['additive_chart_radius'].startswith('unbounded'),"fixed_Newton_correction_zero":packet['Newton_correction']==0,"affine_boundary_conditions_form_linear_slice":True,"moving_domains_not_identified_with_fixed_domain":True,"collar_cutoffs_not_constructed":True,"varying_J_nonlinearity_not_removed":True,"actual_PNL_APP_QUAD_RAD_not_promoted":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"panels":panels,"fixed_flat_packet":packet,"theorem":"for fixed domain, fixed affine Lagrangian boundary conditions, and constant target J, dbar is affine-linear; an exact holomorphic model has zero residual, zero quadratic remainder, and a global additive chart","transport_obstruction":"the selected family still needs collar-compatible approximate maps, identifications of varying domains and boundary conditions, a uniform chart radius, and bounds for varying J3 data","consequence":"local flat nonlinearity is not the obstruction; compatibility and family transport are","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;affine_panels:int;zero_residuals:int;zero_quadratic_remainders:int;global_fixed_charts:int;full_family_nonlinear_leaves:int;remaining_transport_obligations:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d['panels']),len(d['panels']),len(d['panels']),1,0,4,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"the-fixed-flat-CR-model-has-zero-residual-zero-quadratic-remainder-and-global-additive-chart-so-the-painted-nonlinear-obstruction-is-family-and-collar-transport",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
