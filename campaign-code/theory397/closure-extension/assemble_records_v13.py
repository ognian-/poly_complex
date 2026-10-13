"""Root-only publication after mathematical admission; never run on advisory drafts.

Input: root's exact-pinned record_assembly role (any exact root-selected positive integer version). Root supplies work groups,
mathematical family assignments and source/halo conclusions; this script only
preserves and publishes those decisions. See README.md beside this file.
"""
from pathlib import Path
from hashlib import sha256
import gzip,json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory397/'
from campaign_context_v1 import load_capture
capture=load_capture()
from publication_io_v1 import read, pin, freeze, data, compact, canon, raw_bytes, exists, require_runner, stage_ledger
require_runner()
from input_versions_v1 import input_path
from root_contract_v1 import contract_input_path
from preflight_v6 import validate as publication_preflight, check_refs
from publication_io_v1 import require
publication_preflight('assemble')
a=read(input_path('reviewed_mathematics'));assert a['root_adjudicated']
s=read(input_path('record_assembly'));assert s['root_adjudicated'] and s['automatic_promotions']==0
records=read('atlas-deltas/theory397/reviewed-records-v1.json')['records'];byid={r['id']:r for r in records}
contract=read(D+'root/publication-contract-v1.json')
assert contract['root_adjudicated'] is True and contract['automatic_promotions']==0
assert len(records)==len(byid)==contract['record_count']
assert len(s['work_groups'])==contract['work_count']
reviews=a['reviews'];families=s['families'];assert set(families)==set(byid)
assigned=[rid for g in s['work_groups'] for rid in g['record_ids']]
assert sorted(assigned)==sorted(byid),'Each record must occur in exactly one work group'
assert len({g['number'] for g in s['work_groups']})==len(s['work_groups'])
assert all(type(g['number']) is int and g['number']>=contract.get('first_work_number',capture['first_work_number']) and g['record_ids'] for g in s['work_groups'])
assert sorted(g['number'] for g in s['work_groups'])==list(range(contract.get('first_work_number',capture['first_work_number']),contract.get('first_work_number',capture['first_work_number'])+contract['work_count'])),'New work numbers must be consecutive from the root-contract first_work_number captured from the clean predecessor'
source=s['source_context'];halo=s['halo']
effort_path=source['paper_execution_effort_receipt']
effort=read(effort_path)
assert effort['status']=='PASS' and effort['automatic_promotions']==0
from fractions import Fraction
assert Fraction(effort['protected_fraction'])==Fraction(str(effort['protected_implementation_units']))/Fraction(str(effort['total_substantive_units']))>=Fraction(1,4)
source=dict(source,paper_execution_effort_evidence=pin(effort_path))
assert source['literal_source_actions']==read('theory397-baseline.json')['counts']['source_actions']
assert set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
assert halo['hard_gates']==capture['hard_gates']
assert halo['hard_gates_closed']==0,'A new standing gate needs a separate explicit admission workflow'
# Root supplied claims and exact references are required, never generated from titles.
for ref in [*reviews,*a['lane_advisories'],*source['phase_evidence'],*halo['conditioned']]:
 assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
trajectory=read(D+'review-runtime/trajectory/evaluation-v1.json')
assert trajectory['status']=='PASS' and trajectory['automatic_promotions']==0
assert not trajectory['training_performed'] and not trajectory['learned_model_used']
# V5: distinguish the supporting Euler engine from the current dispatcher.
# Preserve raw arithmetic/traces and derive display counts from terminal classes.
def qualify_trajectory_display_legacy(trajectory, raw_ref, qualification, qualification_ref):
 require(type(qualification)is dict and qualification.get('status')=='PASS','Trajectory publication qualification required')
 require(pin(qualification_ref['path'])==qualification_ref,'Trajectory qualification pin changed')
 require(qualification['raw_evaluation']==raw_ref and pin(raw_ref['path'])==raw_ref,'Trajectory qualification names stale raw evidence')
 check_refs(qualification)
 require(qualification['automatic_promotions']==0 and qualification['evaluation_and_traces_unchanged']is True,'Trajectory qualification changes authority/arithmetic')
 require(qualification['training_effective_sample_size']==trajectory['training_effective_sample_size']==0,'Trajectory qualification is evaluation-only')
 counts={name:row['terminal_classes']['useful-partial'] for name,row in trajectory['policy_results'].items()}
 require(counts and all(type(n)is int and n>=0 for n in counts.values()),'Invalid terminal partial counts')
 require(qualification['useful_partials_by_policy']==counts,'Qualified partial counts differ from frozen terminal classes')
 # The scope receipt is the authoritative pinned route in both schemas.
 # Older packets repeat router/original-value aliases; validate them if present.
 scope_ref=qualification['scope_qualification']
 require(pin(scope_ref['path'])==scope_ref,'Trajectory scope qualification pin changed')
 scope=read(scope_ref['path']);check_refs(scope)
 router_ref=scope['native_api_review']
 require(pin(router_ref['path'])==router_ref,'Trajectory native review pin changed')
 if 'current_router_review' in qualification:
  require(qualification['current_router_review']==router_ref,'Legacy current router alias disagrees with pinned scope')
 router=read(router_ref['path']);check_refs(router)
 require(router['status']==scope['status']=='PASS' and router['automatic_promotions']==scope['automatic_promotions']==0,'Qualified runtime evidence did not pass')
 require(scope['affected_field']=='native_runtime_union' and scope['evaluation']==raw_ref and scope['frozen_arithmetic_or_traces_changed']is False,'Supporting-engine scope does not qualify the actual raw field')
 keys=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
 require(all(type(packet[k])is int and packet[k]>=0 for packet in (qualification,router,scope) for k in keys),'Invalid qualified runtime counts')
 require(all(qualification[k]==router[k]==scope[k] for k in keys),'Qualified runtime count disagreement')
 supporting_value=dict(rules=scope['local_supporting_engine_rules'],interfaces=scope['local_supporting_engine_interfaces'])
 require(all(type(trajectory['native_runtime_union'][k])is int for k in ('rules','interfaces')) and supporting_value==trajectory['native_runtime_union'],'Local support was relabeled as dispatcher')
 if 'original_value' in scope:
  require(scope['original_value']==supporting_value,'Legacy original-value alias disagrees with raw supporting engine')
 else:
  # New packets explicitly pin identical execution and separate display views.
  require(scope['execution']==qualification['original_execution_snapshot'] and scope['display']==qualification['display'],'Current trajectory execution/display links disagree')
  require(raw_bytes(scope['execution']['path'])==raw_bytes(raw_ref['path']),'Current raw evaluation differs from pinned execution snapshot')
 require(all(type(trajectory[k])is int and qualification[k]==trajectory[k] for k in ('inherited_Source_rules','inherited_Source_interfaces')),'Inherited Source count disagreement')
 for key in ('current_entrypoint_rule_union','current_entrypoint_interface_union'):
  if key in trajectory:
   require(type(trajectory[key])is int and trajectory[key]==qualification[key],'Raw current entrypoint count disagreement')
 require(all(type(packet[k])is int and packet[k]==0 for packet in (router,trajectory) for k in ('new_native_rules','new_native_interfaces')),'Unexpected native promotion')
 scope_text=scope['current_receiver_scope']
 require(type(scope_text)is str and bool(scope_text.strip()),'Pinned runtime scope explanation missing')
 raw_field_qualification=qualification.get('raw_field_qualification',scope_text)
 require(type(raw_field_qualification)is str and bool(raw_field_qualification.strip()),'Raw-field qualification explanation missing')
 if 'useful_partial_constructions' in trajectory:
  require(trajectory['useful_partial_constructions']['counts_by_policy']==counts and trajectory['useful_partial_constructions']['source']==raw_ref,'Existing partial display disagrees with frozen counts')
 else:
  trajectory=dict(trajectory,useful_partial_constructions=dict(source=raw_ref,
   counts_by_policy=counts,companion_policies_are_not_independent_constructions=True,
   authority='Display adapter from actual frozen terminal counts; no new execution or mathematical admission.'))
 runtime=dict((k,qualification[k])for k in keys)
 runtime.update(raw_field_qualification=raw_field_qualification,source=qualification_ref,automatic_promotions=0)
 return trajectory,runtime
def qualify_trajectory_display(trajectory, raw_ref, qualification, qualification_ref):
 # Current raw receipts name the supporting engine explicitly and preserve each
 # outcome. Accept that schema without inventing deprecated raw alias fields.
 scope_ref=qualification['scope_qualification']
 require(pin(scope_ref['path'])==scope_ref,'Current scope qualification pin changed')
 scope=read(scope_ref['path'])
 if scope.get('affected_field')!='explicit_runtime_counts_and_terminal_display':
  return qualify_trajectory_display_legacy(trajectory,raw_ref,qualification,qualification_ref)
 require(qualification.get('schema')=='Theory397TrajectoryPublicationQualification-v1','Unknown direct trajectory publication schema')
 require(qualification.get('status')=='PASS'and scope.get('status')=='PASS','Current trajectory qualification did not pass')
 require(pin(qualification_ref['path'])==qualification_ref,'Current qualification pin changed')
 require(qualification['raw_evaluation']==raw_ref and pin(raw_ref['path'])==raw_ref,'Current qualification names stale execution')
 check_refs(qualification);check_refs(scope)
 require(qualification['evaluation_and_traces_unchanged']is True and scope['frozen_arithmetic_or_traces_changed']is False,'Raw current trajectory changed')
 require(scope['evaluation']==raw_ref,'Scope does not qualify the exact current execution')
 router_ref=scope['native_api_review'];require(pin(router_ref['path'])==router_ref,'Current native API review pin changed')
 router=read(router_ref['path']);check_refs(router)
 require(router['status']=='PASS','Current native API review did not pass')
 for packet in (qualification,scope,router,trajectory):
  require(type(packet['automatic_promotions'])is int and packet['automatic_promotions']==0,'Current trajectory promotion boundary')
 require(qualification['training_effective_sample_size']==trajectory['training_effective_sample_size']==0,'Current display is evaluation-only')
 require(trajectory['training_performed']is False and trajectory['learned_model_used']is False,'Current display cannot hide training')
 keys=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
 for key in keys:
  require(all(type(packet[key])is int and packet[key]>=0 for packet in (qualification,scope,router)),'Invalid current runtime count')
  require(qualification[key]==scope[key]==router[key],'Current runtime counts disagree')
  rawkey={'local_supporting_engine_rules':'local_Euler_supporting_engine_rules','local_supporting_engine_interfaces':'local_Euler_supporting_engine_interfaces'}.get(key,key)
  require(type(trajectory[rawkey])is int and trajectory[rawkey]==qualification[key],'Explicit raw runtime count disagrees')
 require('native_runtime_union' not in trajectory,'Direct explicit schema must not silently retain ambiguous legacy union')
 require(all(type(packet[key])is int and packet[key]==0 for packet in (router,trajectory) for key in ('new_native_rules','new_native_interfaces')),'Unreviewed native promotion')
 counts={}
 for name,row in trajectory['policy_results'].items():
  outcomes=row['outcomes'];require(type(outcomes)is list and outcomes,'Missing actual terminal outcomes')
  require(all(o['terminal_class']in ('validated','useful-partial','invalid','bounded-no-path')for o in outcomes),'Unknown terminal class')
  counts[name]=sum(o['terminal_class']=='useful-partial'for o in outcomes)
  if 'terminal_classes'in row:
   require(row['terminal_classes']['useful-partial']==counts[name],'Optional aggregate differs from actual outcomes')
 require(qualification['useful_partials_by_policy']==counts,'Current displayed partial counts differ')
 require(type(scope['current_receiver_scope'])is str and scope['current_receiver_scope'].strip(),'Current scope explanation missing')
 derived=dict(source=raw_ref,counts_by_policy=counts,companion_policies_are_not_independent_constructions=True,authority='Display derived from actual frozen outcome classes; no new execution or mathematical admission.')
 if 'useful_partial_constructions'in trajectory:
  require(trajectory['useful_partial_constructions']['source']==raw_ref and trajectory['useful_partial_constructions']['counts_by_policy']==counts,'Existing partial display disagrees')
 else:trajectory=dict(trajectory,useful_partial_constructions=derived)
 runtime={key:qualification[key]for key in keys}
 runtime.update(raw_field_qualification=scope['current_receiver_scope'],source=qualification_ref,automatic_promotions=0)
 return trajectory,runtime

qualification_ref=pin(D+'review-runtime/trajectory/publication-qualification-v1.json')
trajectory,qualified_runtime=qualify_trajectory_display(trajectory,pin(D+'review-runtime/trajectory/evaluation-v1.json'),read(qualification_ref['path']),qualification_ref)
required_trajectory_keys={'training_effective_sample_size','canonical_mathematical_families','temporal_holdout','whole_lineage_holdout','policy_results','leakage_audit','useful_partial_constructions','bounded_no_path','comparison_limit'}
assert required_trajectory_keys<=trajectory.keys(),('Missing trajectory inputs',required_trajectory_keys-trajectory.keys())
assert trajectory['training_effective_sample_size']==0,'This assembly is evaluation-only'
assert isinstance(a['lane_advisories'],list) and all(isinstance(g['title'],str) and g['title'] for g in s['work_groups'])
freeze('theory397-source-context-manifest-v1.json',dict(schema='Theory397SourceContext-v1',**source,
 phase_separated_lane_advisories=a['lane_advisories'],fresh_reviews=reviews,
 mathematical_adjudication=contract['mathematical_adjudication'],mirrors_read_only=True,
 authority='Source evidence, scoped proofs, checked instances and native composition remain distinct.',automatic_promotions=0))
freeze('halo-deltas/theory397/manifest.json',dict(schema='Theory397RootBenchmarkHalo-v1',**halo,
 adjudicated_by='root',blind=read(D+'root/blind-adjudication-v1.json')['advisory'],blind_adjudication=pin(D+'root/blind-adjudication-v1.json'),reviews=reviews,automatic_promotions=0))
works=[]
for g in s['work_groups']:
 n=g['number'];title=g['title'];rs=[byid[i] for i in g['record_ids']]
 ep=freeze(f'evidence/Theory397-work-{n}-v1.json',dict(schema='Theory397WorkEvidence-v1',work=n,title=title,
  records=[r['id'] for r in rs],statements=[r['statement'] for r in rs],remaining_operands=[r['remaining_operand'] for r in rs],
  admission=pin(contract_input_path('scoped_math_admission')),reviews=reviews,evidence=[p for r in rs for p in r['evidence']],
  all_broad_original_parents_pending=True,automatic_promotions=0))
 text=f'# Work {n}: {title}\n\nTheory397 root-adjudicated mathematical phase.\n\n'
 text+='\n\n'.join(r['statement'] for r in rs if r['record_kind']=='scoped-result')
 text+=f'\n\nThe [evidence record]({ep["path"]}) preserves full proofs, checks, qualifications, source imports and remaining operands. These local results leave broader original questions pending.\n'
 works.append(freeze(f'work-{n}.md',text.encode(),raw=True))
freeze('theory397-work-evidence-manifest-v1.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin('theory396-work-evidence-manifest-v1.json'),works=works,publication=pin('theory397-scoped-math-publication-v1.json'),automatic_promotions=0))
rows=[dict(record_id=r['id'],mathematical_family=families[r['id']],authority=r['authority_class'],
 input=pin('atlas-deltas/theory397/reviewed-records-v1.json'),evidence=r['evidence'],evaluation_only=True,
 independent_training_episode=False,native_transition_inferred=False) for r in records]
payload=dict(schema='CanonicalTrajectoryReferences-v1',parent=pin('campaign-code/theory396/trajectory/manifest-v1.json'),rows=rows,automatic_promotions=0)
ref=freeze(D+'trajectory/canonical-references-v1.json.gz',gzip.compress(json.dumps(payload,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode(),mtime=0),raw=True)
model=freeze(D+'trajectory/model-card-v1.json',dict(schema='AtlasTrajectorySynthesisEvaluation-v1',
 current_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime,reference_only_rows=len(rows),
 reference_mathematical_families=len(set(families.values())),admissible_training_ESS=trajectory['training_effective_sample_size'],
 evaluated_mathematical_families=trajectory['canonical_mathematical_families'],readiness_gate=False,training=False,learned_inference=False,RL=False,return_conditioning=False,
 temporal_holdouts=trajectory['temporal_holdout'],whole_lineage_holdouts=trajectory['whole_lineage_holdout'],
 equal_checker_budget=trajectory['policy_results'],leakage_audit=trajectory['leakage_audit'],
 useful_partials=trajectory['useful_partial_constructions'],bounded_no_path=trajectory['bounded_no_path'],
 comparison_limit=trajectory['comparison_limit'],ranking_gain_claimed=False,automatic_promotions=0))
freeze(D+'trajectory/manifest-v1.json',dict(schema='Theory397TrajectoryEvaluationManifest-v1',parent=pin('campaign-code/theory396/trajectory/manifest-v1.json'),
 dataset=ref,model_card=model,actual_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime,
 ESS=trajectory['training_effective_sample_size'],readiness_gate=False,automatic_promotions=0,status='REFERENCE-AND-ACTUAL-TYPED-ENVIRONMENT-EVALUATION; NO-TRAINING'))
print(json.dumps(dict(status='ASSEMBLED',works=len(works),references=len(rows),families=len(set(families.values())),training_ESS=0)))
