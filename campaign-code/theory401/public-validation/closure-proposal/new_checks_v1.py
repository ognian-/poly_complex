def runtime_with_native_counts(runtime,native_review,public,capture):
 """Copy six verified native counts into an otherwise unchanged service view."""
 need(runtime.get('schema')=='Theory401CandidateRuntimeAdmissionReview-v1'and runtime.get('status')=='PASS','Unexpected checked-service runtime review')
 need(native_review.get('schema')=='Theory401NativeAPIReview-v1'and native_review.get('status')=='PASS','Unexpected separate native review')
 for value,label in [(runtime,'runtime'),(native_review,'native review'),(public,'actual public')]:zero(value,label)
 need(native_review['frozen_configuration']==capture['current_search']and native_review['frozen_manual']==capture['current_manual'],'Native review opening capture differs')
 need(native_review['new_service_contracts']==runtime['reviewed_contracts'],'Native and service reviews select different contracts')
 expected=dict(new_native_rules=0,new_native_interfaces=0,
  inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],
  current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'])
 out=dict(runtime)
 for key,value in expected.items():
  need(type(value)is int and type(native_review.get(key))is int and native_review[key]==value,'Separate native count differs from capture: '+key)
  need(type(public.get(key))is int and public[key]==value,'Actual public native count differs: '+key)
  if key in runtime:need(type(runtime[key])is int and runtime[key]==value,'Conflicting sealed service-runtime native count: '+key)
  out[key]=value
 for left,right in [('local_supporting_engine_rules','local_Euler_supporting_engine_rules'),('local_supporting_engine_interfaces','local_Euler_supporting_engine_interfaces')]:
  need(type(native_review.get(left))is int and type(public.get(right))is int and native_review[left]==public[right],'Supporting engine count disagrees with actual public review')
 need({k:v for k,v in out.items()if k not in expected}=={k:v for k,v in runtime.items()if k not in expected},'Native projection changed another service-runtime field')
 return out

def qualified_coverage_counts(q,coverage,qualified,historical,opening,lifecycle,admission):
 """Reconstruct actual occurrence partitions; bindings are not context counts."""
 need(q.get('schema')=='Theory401CoverageCountSemanticsQualification-v1'and q.get('status')=='PASS','Unexpected coverage count qualification')
 need(q.get('root_adjudicated')is True and q.get('adjudicated_by')=='root','Root count qualification required')
 zero(q,'count qualification');zero(coverage,'historical coverage');zero(qualified,'qualified coverage')
 need(q.get('all_rows_and_mathematical_claims_unchanged')is True and q.get('root_adoption_status_qualified')is True,'Qualification must preserve mathematics and resolve adoption metadata')
 need(qualified.get('root_adjudicated')is True and qualified.get('root_adoption_required')is False,'Qualified coverage root authority differs')
 need(qualified.get('rows')==coverage['rows'],'Qualified coverage changed mathematical rows')
 counts=derive_counts(historical,coverage,opening,admission,lifecycle)
 mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts',
  'completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts',
  'newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts',
  'opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts',
  'successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
 for key,source in mapping.items():need(type(q.get(key))is int and q[key]==counts[source],'Count qualification disagrees with actual occurrence partition: '+key)
 old_header={k:coverage[k]for k in ('active_contexts','completed_input_contexts')}
 corrected=dict(active_contexts=counts['opening_investigated_contexts'],completed_input_contexts=counts['inherited_completed_contexts'])
 need(q['old_incorrect_header']==old_header and q['corrected_investigation_header']==corrected,'Coverage header qualification differs')
 expected=dict(coverage)
 expected.update(corrected)
 expected.update(root_adoption_required=False,original_coverage=q['coverage'],
  count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',
  inherited_completed_contexts=counts['inherited_completed_contexts'],newly_completed_contexts=counts['new_completed_contexts'],
  opening_investigation_bindings=counts['opening_investigated_bindings'],opening_investigation_contexts=counts['opening_investigated_contexts'],
  completed_local_bindings=counts['successor_completed_bindings'],successor_completed_contexts=counts['successor_completed_contexts'],
  successor_pending_bindings=counts['successor_pending_bindings'],successor_pending_contexts=counts['successor_active_contexts'])
 need(qualified==expected,'Qualified coverage differs beyond declared count/adoption metadata')
 need(counts['successor_active_contexts']+counts['successor_completed_contexts']==counts['historical_contexts'],'Successor context partition does not exhaust history')
 return counts
