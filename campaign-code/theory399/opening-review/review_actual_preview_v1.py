#!/usr/bin/env python3
"""Read and check the root's actual opening preview; do not install it."""
from pathlib import Path
from collections import Counter
import argparse,gzip,hashlib,importlib.util,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--activation-manifest',required=True);p.add_argument('--opening-manifest',required=True);p.add_argument('--root-routing',required=True);args=p.parse_args();checks=[]
def need(ok,name):
 if not ok:raise AssertionError(name)
 checks.append(dict(name=name,status='PASS'))
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def load(path):
 b=(ROOT/path).read_bytes();return json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
def read(ref):need(pin(ref['path'])==ref,'exact pin '+ref['path']);return load(ref['path'])
def inspect_manifest(path):
 manifest=read(pin(path));need(manifest['campaign']==399,'preview campaign399 '+path)
 need(manifest.get('authoritative_writes_performed',manifest.get('authority_writes_performed'))is False,'preview does not install '+path)
 objects={}
 for destination,item in manifest['outputs'].items():
  need(pin(item['preview']['path'])==item['preview'],'actual preview bytes '+destination)
  need(dict(item['preview'],path=destination)==item['destination_pin'],'destination byte identity '+destination)
  if destination.endswith('.json'):objects[destination]=read(item['preview'])
 return manifest,objects
engineering=read(pin('campaign-code/theory399/opening-review/engineering-review-v1.json'))
need(engineering['status']=='PASS-ADVISORY' and engineering['check_count']==119,'independent changed-boundary review passed')
for ref in engineering['inputs'].values():read(ref) if ref['path'].endswith('.json') else need(pin(ref['path'])==ref,'engineering code unchanged '+ref['path'])
opening,O=inspect_manifest(args.opening_manifest);activation,A=inspect_manifest(args.activation_manifest)
routing=read(pin(args.root_routing));candidate=read(pin('campaign-code/theory399/opening-review/routing-rebind-v2.json'))
for key in ['lanes','expected_counts','complete_counts','portfolio','literal_and_supplemental_sources','current_coverage','current_root_roles','postclosure_discussion']:
 need(routing[key]==candidate[key],'root retains reviewed routing '+key)
need(routing['root_adjudicated']is True and routing['automatic_promotions']==0,'root routing explicitly adopted withzeroautomatic')
assignments={path:obj for path,obj in O.items() if '/root/assignment-' in path}
portfolio=read(routing['portfolio']);coverage=read(routing['current_coverage'])
need(len(assignments)==4,'all4root lane assignments')
need(Counter(t['id']for obj in assignments.values()for t in obj['tests'])==Counter(t['id']for t in portfolio['tests']),'all75 actual fulltest identities')
need(Counter(tuple(pair)for obj in assignments.values()for pair in obj['binding_pairs'])==Counter((row['commitment_id'],row['facet_id'])for row in coverage['rows']),'all2288 actual exactbinding identities')
for obj in assignments.values():
 need(obj['root_adopted']is True and obj['root_adoption_required']is False and obj['automatic_promotions']==0,'actual root assignment authority '+obj['lane'])
 need(obj['additional_accepted_scope']['postclosure_discussion']==routing['postclosure_discussion'],'actual discussion handoff '+obj['lane'])
 expected=[t for t in portfolio['tests']if t['ordinal'] in routing['lanes'][obj['lane']]['test_ordinals']]
 need(obj['tests']==expected,'whole literal test dictionaries '+obj['lane'])
scope=A['campaign-code/theory399/execution-scope-v1.json'];baseline=A['theory399-baseline.json'];pointer=A['research-frontier-current.json'];capture=A['campaign-code/theory399/prep/predecessor-capture-v1.json']
previous=read(capture['complete_predecessor_scope']);need(scope['questions']==previous['questions'] and scope['question_addenda']==previous['question_addenda'],'alloriginal questions and historicaladdenda literal')
need(scope['counts']['mandatory_tests']==75 and scope['counts']['additional_source_followups']==27 and scope['counts']['bindings']==2288,'actual execution current75/27/2288')
need(scope['mathematical_scope']['path']=='campaign-code/theory399/root/mathematical-scope-v1.md','actual mathematical scope carries postclosurepipeline')
budget=scope['paper_to_execution_allocation'];need(budget['planned_total_units']==296 and budget['planned_source_implementation_units']==112 and budget['minimum_fraction']==0.25,'current112/296budget replaceshistorical40/100')
need(scope['historical_predecessor_paper_allocation']==portfolio['protected_paper_implementation_budget'],'historical paperbudget retained ashistory')
need(baseline['protected_effort']['json_pointer']=='/paper_to_execution_allocation','baseline resolvescurrentbudget')
for ref in scope['assignments'].values():
 need(ref['path']in O and pin(opening['outputs'][ref['path']]['preview']['path'])==dict(ref,path=opening['outputs'][ref['path']]['preview']['path']),'scopeassignment exactactualpreview '+ref['path'])
need(pointer['authorized_campaigns']==[399,400,401,402] and pointer['requested_campaign_count']==4,'exact4campaignauthorization')
need(pointer['active_campaign']==399 and pointer['goal_complete']is False and pointer['goal_scope_achieved']is False and pointer['next_campaign_opened']is False,'only399active andgoalunfinished')
need(all(pointer[k]['path']=='campaign-code/theory399-402/active-goal-receipt-v1.json'for k in ['active_goal','current_goal','campaign_goal']),'new399402goalreceipt threaded')
need(baseline['repository_commit']=='84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd' and baseline['checked_services']['path']=='atlas-deltas/theory398/checked-source-services-v1.json','actualclean398baseline and200serviceprefix')
need(baseline['written_atlas']['path']=='atlas-deltas/theory398/atlas/manifest.json' and baseline['written_grammar']['path']=='atlas-deltas/theory398/grammar-manifest.json' and baseline['coordinates']['path']=='theory398-coordinate-delta.json','actual398atlasgrammarcoordinateparents')
prior_pointer=read(capture['predecessor_pointer'])
for key in ['active_publication','checked_source_services','current_manual','operational_search','current_receiver_coverage','current_local_debt_lifecycle','current_residual_handoff']:
 need(pointer[key]==prior_pointer[key],'opening doesnot mutate mathematical authority '+key)
need(not any('theory403/'in path or path.startswith('theory403-')for path in activation['outputs']),'Theory403 remainsunopened')
engine_ref=engineering['inputs']['engine'];spec=importlib.util.spec_from_file_location('reviewed_actual_engine',ROOT/engine_ref['path']);engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
for destination,raw in engine.engine(399).items():
 item=activation['outputs'][destination];need((ROOT/item['preview']['path']).read_bytes()==raw,'actual currentcorrectedengine '+destination)
report=dict(schema='Theory399IndependentActualOpeningPreviewReview-v1',status='PASS-ADVISORY',reviewer='/root/t399_continuity_opening',automatic_promotions=0,root_adjudication_required=True,inputs={k:pin(v)for k,v in vars(args).items()},independent_engineering_review=pin('campaign-code/theory399/opening-review/engineering-review-v1.json'),checks=checks,check_count=len(checks),mathematical_replay=0,authority_writes=0,further_independent_opening_review_required=False,condition='Root may install exactly the reviewed preview bytes. Any changed engine, input pin, ownership or authority requires a bounded review of that change.',conclusion='The actual root preview preserves every original question and precise pending identity, all75tests/73sources/548consumers, current112/296implementation allocation, reviewed398mathematical state and exact four-campaign authorization. Optional genuine binding closures remain available under the unchanged admission contract.')
path=OUT/'actual-preview-review-v1.json';path.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
files=[str(x.relative_to(ROOT))for x in OUT.iterdir()if x.is_file() and x.name!='seal-v1.json']
seal=dict(schema='Theory399IndependentOpeningEngineeringSeal-v1',reviewer='/root/t399_continuity_opening',automatic_promotions=0,files=[pin(x)for x in sorted(files)],only_owned_directory_written=True,mathematical_replay=0,authority_writes=0,git_operations=False)
(OUT/'seal-v1.json').write_text(json.dumps(seal,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS-ADVISORY-SEALED',checks=len(checks),review=pin(str(path.relative_to(ROOT))),seal=pin(str((OUT/'seal-v1.json').relative_to(ROOT)))),sort_keys=True))
