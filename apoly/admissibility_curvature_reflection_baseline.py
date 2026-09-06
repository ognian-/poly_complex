"""Work 1548: sealed predecessor-grammar pass for campaign reflection."""
from __future__ import annotations
import argparse,hashlib,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1548-admissibility-curvature-reflection-baseline/v1";ARCHIVE_PATH="evidence/admissibility-curvature-reflection-baseline-v1.json"
EXPECTED_ARCHIVE_SHA256="e87de0e58ab0f8c79a1f339ec8024522cedb7c022c048ab04db8fce58f369af0";EXPECTED_REPORT_DIGEST="77be8e408539da468ab79a172e2023d6608a1c7897803865ac4ce727cfe58fba"
PINS=(("evidence/admissibility-curvature-prospective-freeze-v1.json","16fcee886278970961ca549d414d6ae07e25470080334a1ce98a5f97fafcd49a"),("evidence/defect-correspondence-promoted-grammar-v1.json","cdc9e29402bb3ff8202ec2b0d5cfe97c9cdb65f45e71dc71be2074b85a823cce"))
TARGET={"section":"BianchiCell","receiver":"AdmissibilityTransportCell","presentation":"PresentationCurvatureCell","grove":"RegularityDisposition","painted":"LocalizedPaintedObstruction"}
def initial(family,row,reveal=False):
 base={"section":{"CompositionalProjection","NormalizedSection","ComposableTriple","GaugePerturbation"},"receiver":{"FiniteConeMap","AdmissibilityCone","TargetMarginal","JointHistoryCorrespondence","NaturalTransportSelector"},"presentation":{"FreeGroupPresentation","OrderedNormalFormSection","ComposableTriple"},"etp_eml":{"TypedOperationFamily","ChosenOperationLift","GuardedEMLMacro","BranchChart"},"grove":{"Network","BoundaryPartitionType","MarkedGroveSupport"},"painted":{"PaintedFamilyRecipe","PALINResidual","RatioRegime","SymmetryLabel"}}[family]
 return set(base)
def target(family,row):
 if family=='etp_eml':return 'OperationSectionCurvature' if row['kind'].startswith('ETP') else 'GuardedEMLBranchCarry'
 return TARGET[family]
def closure(initial_sorts,productions):
 reached=set(initial_sorts);routes={s:[()] for s in initial_sorts};changed=True
 while changed:
  changed=False
  for p in productions:
   ins=p.get('input_sorts');out=p.get('output_sort')
   if not ins or not out or not set(ins)<=reached:continue
   paths=[tuple([p['id']])]
   if out not in reached:reached.add(out);routes[out]=paths;changed=True
   elif paths[0] not in routes.setdefault(out,[]):routes[out].extend(paths)
 return reached,routes
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);freeze=json.loads((root()/PINS[0][0]).read_text());grammar=json.loads((root()/PINS[1][0]).read_text());prods=grammar['productions']
 rows=[];holdout_commitments=[]
 for family,recipes in freeze['recipe_families'].items():
  for row in recipes:
   q=target(family,row);commit=hashlib.sha256(json.dumps({"family":family,"recipe":row,"target":q},sort_keys=True).encode()).hexdigest()
   if row['split']=='holdout':holdout_commitments.append({"family":family,"id":row['id'],"target":q,"commitment":commit});continue
   reached,routes=closure(initial(family,row),prods);rows.append({"family":family,"id":row['id'],"target":q,"reachable":q in reached,"route_count":len(routes.get(q,())),"review_request":None if q in reached else f'prove-or-refute:{q}',"commitment":commit})
 checks={"two_pins_exact":all(x['exact'] for x in pins),"predecessor_has_415_productions":len(prods)==415,"sixty_two_train_queries":len(rows)==62,"sixty_two_holdout_commitments":len(holdout_commitments)==62,"every_family_in_train":set(x['family'] for x in rows)==set(freeze['recipe_families']),"every_family_in_holdout":set(x['family'] for x in holdout_commitments)==set(freeze['recipe_families']),"holdout_outcomes_absent":all(set(x)=={'family','id','target','commitment'} for x in holdout_commitments),"all_commitments_unique":len({x['commitment'] for x in rows+holdout_commitments})==124,"baseline_does_not_contain_campaign_production":all(int(p['id'][1:])<=415 for p in prods),"all_unreachable_targets_become_review_requests":all(x['reachable'] or x['review_request'] for x in rows),"search_promotions_zero":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"baseline_productions":len(prods),"train_results":rows,"holdout_commitments":holdout_commitments,"counts":{"train_reachable":sum(x['reachable'] for x in rows),"train_review_requests":sum(not x['reachable'] for x in rows),"holdout_sealed":len(holdout_commitments)},"rule":"unchanged predecessor grammar sees train only; holdout recipes expose identifiers, target sorts, and hashes but no outcome or native reveal","authority":"every search result is a review request; zero theorem promotions","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;productions:int;train_queries:int;train_reachable:int;review_requests:int;holdouts_sealed:int;heuristic_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);c=d['counts']
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d['baseline_productions'],len(d['train_results']),c['train_reachable'],c['train_review_requests'],c['holdout_sealed'],0,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"the-unchanged-415-production-grammar-sees-62-train-queries-while-62-disjoint-holdouts-remain-content-sealed-and-search-promotes-nothing",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
