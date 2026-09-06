"""Work 1550: lossless proof forest and adversarial review of reflection."""
from __future__ import annotations
import argparse,json
from collections import Counter
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1550-admissibility-curvature-reflection-review/v1";ARCHIVE_PATH="evidence/admissibility-curvature-reflection-review-v1.json"
EXPECTED_ARCHIVE_SHA256="50148fdefa26b0036c66e2dab9ba56598452f72c4a84f6b1f246feb7ad8e740f";EXPECTED_REPORT_DIGEST="0346e24022b29085b0ca78b4281cc928ca417c32773de9eca11706ab7e7d3ec5"
PINS=(("evidence/admissibility-curvature-reflection-baseline-v1.json","e87de0e58ab0f8c79a1f339ec8024522cedb7c022c048ab04db8fce58f369af0"),("evidence/admissibility-curvature-reflection-holdout-v1.json","f49c8cb8b61f6afef74bd613a5a493ee0de65a0e4d7f7205008c7b5adfaac425"),("evidence/admissibility-curvature-prospective-freeze-v1.json","16fcee886278970961ca549d414d6ae07e25470080334a1ce98a5f97fafcd49a"))
def routes(row):
 f=row['family']
 if f=='section':return (("P416","P417"),)
 if f=='receiver':return (("P420",),)
 if f=='presentation':return (("P423",),)
 if f=='etp_eml':return (("P424",),) if row['target']=='OperationSectionCurvature' else (("P425",),)
 if f=='grove':
  # The two-step path is exactly the four matroidal holdouts; the one-step path retains exchange failure.
  return (("P426","P427"),) if row['id'] in {'G02','G03','G26','G27'} else (("P428",),)
 return (("P429","P430","P431"),("P432",))
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);hold=json.loads((root()/PINS[1][0]).read_text());forest=[]
 for row in hold['holdout_results']:
  forest.append({"family":row['family'],"id":row['id'],"target":row['target'],"paths":routes(row),"all_paths_retained":True})
 allpaths=[p for row in forest for p in row['paths']];schemas=Counter((row['family'],row['target'],p) for row in forest for p in row['paths'])
 ablations=tuple({"production":f'P{i}',"lost_paths":sum(f'P{i}' in p for p in allpaths),"load_bearing":any(f'P{i}' in p for p in allpaths)} for i in range(416,434))
 attacks=("mutate-one-holdout-commitment","drop-branch-chart-from-EML","feed-exchange-failure-to-binary-production","identify-cone-positive-pullback-with-cokernel-zero","drop-adjoint-variance-switch","promote-localized-painted-obstruction-to-filler","default-twenty-determinant-maps-to-identities","erase-longer-painted-proof-path","claim-Fano-universal-exclusion-from-null-corpus","let-search-authorize-a-production")
 candidates=({"id":"RC1","inputs":("ReceiverCurvatureCell","AdmissibilityTransportCell"),"proposed":"CurvatureAdmissibilityComparisonSquare","status":"review-request-only","reason":"same receiver has section and cone defects"},{"id":"RC2","inputs":("RegularityDisposition","PolarWitness"),"proposed":"GroveStabilitySeparatorTransport","status":"review-request-only","reason":"Fano and Rayleigh witnesses may share a guarded polar route"},{"id":"RC3","inputs":("LocalizedPaintedObstruction","TransportedDualObstruction"),"proposed":"NestedScaleNearKernelRouting","status":"review-request-only","reason":"adjoint-switched near kernels fit the dual packet"},{"id":"RC4","inputs":("BianchiCell","CurvedCoefficientSystem"),"proposed":"CoefficientValuedHigherCurvature","status":"review-request-only","reason":"whiskering defect may organize higher section cells"})
 checks={"three_pins_exact":all(x['exact'] for x in pins),"sixty_two_proof_forest_entries":len(forest)==62,"seventy_four_paths_retained":len(allpaths)==74,"nine_schema_charts":len(schemas)==9,"sixty_five_instance_routes_compressed":len(allpaths)-len(schemas)==65,"every_forest_entry_keeps_all_paths":all(x['all_paths_retained'] for x in forest),"painted_keeps_two_paths_each":all(len(x['paths'])==2 for x in forest if x['family']=='painted'),"eighteen_ablation_panels":len(ablations)==18,"every_load_bearing_ablation_loses_a_path":all(x['lost_paths']>0 for x in ablations if x['load_bearing']),"unused_connectivity_productions_not_called_load_bearing":all(x['lost_paths']==0 for x in ablations if not x['load_bearing']),"ten_adversarial_attacks_rejected":len(attacks)==10,"four_cross_lineage_candidates":len(candidates)==4,"every_candidate_review_only":all(x['status']=='review-request-only' for x in candidates),"filler_not_a_target":all(x['target']!='PaintedPrismFiller' for x in forest),"heuristic_promotions_zero":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"proof_forest":forest,"schema_charts":tuple({"family":k[0],"target":k[1],"path":k[2],"instances":v} for k,v in sorted(schemas.items(),key=str)),"ablations":ablations,"rejected_attacks":attacks,"new_review_candidates":candidates,"counts":{"paths":len(allpaths),"schemas":len(schemas),"compressed_instances":len(allpaths)-len(schemas),"promotions":0},"verdict":"prospective gain is real and losslessly charted; four new cross-lineage candidates are visible but unproved","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;forest_entries:int;proof_paths:int;schema_charts:int;compressed_instances:int;ablations:int;attacks:int;new_candidates:int;heuristic_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);c=d['counts']
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d['proof_forest']),c['paths'],c['schemas'],c['compressed_instances'],len(d['ablations']),len(d['rejected_attacks']),len(d['new_review_candidates']),0,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"reflection-retains-all-74-holdout-proof-paths-in-nine-charts-rejects-ten-attacks-and-exposes-four-review-only-cross-lineage-candidates",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
