from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
source=ROOT/'campaign-code/theory391/publication-prep/assemble_records_v4.py'
s=source.read_text()
s=s.replace('from preflight_v1 import validate as publication_preflight','from preflight_v1 import validate as publication_preflight, check_refs\nfrom publication_io_v1 import require')
start=s.index('# V2: preserve the frozen evaluation.')
end=s.index('required_trajectory_keys=',start)
block='''# V5: distinguish the supporting Euler engine from the current dispatcher.
# Preserve raw arithmetic/traces and derive display counts from terminal classes.
def qualify_trajectory_display(trajectory, raw_ref, qualification, qualification_ref):
 require(type(qualification)is dict and qualification.get('status')=='PASS','Trajectory publication qualification required')
 require(pin(qualification_ref['path'])==qualification_ref,'Trajectory qualification pin changed')
 require(qualification['raw_evaluation']==raw_ref and pin(raw_ref['path'])==raw_ref,'Trajectory qualification names stale raw evidence')
 check_refs(qualification)
 require(qualification['automatic_promotions']==0 and qualification['evaluation_and_traces_unchanged']is True,'Trajectory qualification changes authority/arithmetic')
 require(qualification['training_effective_sample_size']==trajectory['training_effective_sample_size']==0,'Trajectory qualification is evaluation-only')
 counts={name:row['terminal_classes']['useful-partial'] for name,row in trajectory['policy_results'].items()}
 require(counts and all(type(n)is int and n>=0 for n in counts.values()),'Invalid terminal partial counts')
 require(qualification['useful_partials_by_policy']==counts,'Qualified partial counts differ from frozen terminal classes')
 router=read(qualification['current_router_review']['path']);scope=read(qualification['scope_qualification']['path'])
 check_refs(router);check_refs(scope)
 require(router['status']==scope['status']=='PASS' and router['automatic_promotions']==scope['automatic_promotions']==0,'Qualified runtime evidence did not pass')
 require(scope['evaluation']==raw_ref and scope['frozen_arithmetic_or_traces_changed']is False and scope['original_value']==trajectory['native_runtime_union'],'Supporting-engine scope does not qualify the actual raw field')
 keys=('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')
 require(all(type(qualification[k])is int and qualification[k]>=0 and qualification[k]==router[k]==scope[k] for k in keys),'Qualified runtime count disagreement')
 require(qualification['local_supporting_engine_rules']==trajectory['native_runtime_union']['rules'] and qualification['local_supporting_engine_interfaces']==trajectory['native_runtime_union']['interfaces'],'Local support was relabeled as dispatcher')
 require(all(qualification[k]==trajectory[k] for k in ('inherited_Source_rules','inherited_Source_interfaces')),'Inherited Source count disagreement')
 require(router['new_native_rules']==router['new_native_interfaces']==trajectory['new_native_rules']==trajectory['new_native_interfaces']==0,'Unexpected native promotion')
 if 'useful_partial_constructions' in trajectory:
  require(trajectory['useful_partial_constructions']['counts_by_policy']==counts and trajectory['useful_partial_constructions']['source']==raw_ref,'Existing partial display disagrees with frozen counts')
 else:
  trajectory=dict(trajectory,useful_partial_constructions=dict(source=raw_ref,
   counts_by_policy=counts,companion_policies_are_not_independent_constructions=True,
   authority='Display adapter from actual frozen terminal counts; no new execution or mathematical admission.'))
 runtime=dict((k,qualification[k])for k in keys)
 runtime.update(raw_field_qualification=qualification['raw_field_qualification'],source=qualification_ref,automatic_promotions=0)
 return trajectory,runtime
qualification_ref=pin(D+'review-runtime/trajectory/publication-qualification-v1.json')
trajectory,qualified_runtime=qualify_trajectory_display(trajectory,pin(D+'review-runtime/trajectory/evaluation-v1.json'),read(qualification_ref['path']),qualification_ref)
'''
s=s[:start]+block+s[end:]
s=s.replace("f'evidence/Theory390-work-{n}-v1.json'","f'evidence/Theory391-work-{n}-v1.json'")
s=s.replace('Theory390 root-adjudicated mathematical phase.','Theory391 root-adjudicated mathematical phase.')
s=s.replace(" current_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),reference_only_rows=len(rows),"," current_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime,reference_only_rows=len(rows),")
s=s.replace(" dataset=ref,model_card=model,actual_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),"," dataset=ref,model_card=model,actual_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime,")
r=(ROOT/'campaign-code/theory391/publication-prep/run_publication_v4.py').read_text().replace("'assemble':'assemble_records_v4.py'","'assemble':'assemble_records_v5.py'")
for name,raw in [('assemble_records_v5.py',s),('run_publication_v5.py',r)]:
 ast.parse(raw);p=OUT/'proposed-publication-v5'/name
 if p.exists() and p.read_text()!=raw:raise ValueError('Immutable proposal differs')
 p.write_text(raw)
print('Prepared two new versioned proposal files; historical v4 files unchanged.')
