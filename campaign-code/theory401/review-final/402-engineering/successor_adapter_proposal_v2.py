"""Pure additive count adapter for the actual root-selected401 qualification.

No writes or authority mutation. The caller supplies pinned IO and the actual
closed successor view. v1's engine role and assignment-cap proposals remain.
"""
from successor_adapter_proposal_v1 import context_counts,need

def select_qualified_coverage(qualification_ref,pointer_coverage_ref,successor_view,read,pin):
    def checked(ref):
        need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact role pin required')
        need(pin(ref['path'])==ref,'Changed qualified input: '+ref['path'])
        return read(ref['path'])
    need(qualification_ref['path']=='campaign-code/theory401/root/count-semantics-qualification-v1.json','Wrong explicit qualification role')
    q=checked(qualification_ref)
    need(q.get('schema')=='Theory401CoverageCountSemanticsQualification-v1' and q.get('status')=='PASS','Wrong count qualification')
    need(q.get('root_adjudicated')is True and q.get('adjudicated_by')=='root' and type(q.get('automatic_promotions'))is int and q['automatic_promotions']==0,'Root count authority absent')
    need(q.get('all_rows_and_mathematical_claims_unchanged')is True and q.get('root_adoption_status_qualified')is True,'Scope/authority qualification absent')
    old=checked(q['coverage']);qualified=checked(q['qualified_coverage'])
    need(pointer_coverage_ref in (q['coverage'],q['qualified_coverage']),'Pointer coverage outside explicit qualified pair')
    life=checked(q['local_debt_lifecycle']);admission=checked(q['binding_completion_admission'])
    opening=checked(q['opening_operative_view']);inventory=checked(q['historical_context_inventory'])
    completed=life['completed_bindings'];additions=admission['completed_bindings']
    need(admission.get('root_adjudicated')is True and admission.get('full_parent_closed')is False and admission.get('all_broad_original_parents_pending')is True,'Exact root binding admission absent')
    need(completed[-len(additions):]==additions,'Admitted suffix differs')
    pair=lambda r:(r['commitment_id'],r['facet_id'])
    new={pair(r)for r in additions};done={pair(r)for r in completed}
    olddone={tuple(p)for p in opening['completed_local_pairs']}
    need(done==olddone|new and not olddone&new,'Completed prefix/suffix identity differs')
    need(successor_view['all_historical_pairs']==opening['all_historical_pairs'],'Historical binding order/content differs')
    need({tuple(p)for p in successor_view['completed_local_pairs']}==done,'Successor completed view differs')
    counts=context_counts(old,successor_view,life,len(additions))
    contexts=inventory['contexts']
    need(len(contexts)==counts['historical_contexts'],'Historical occurrence count differs')
    historical={tuple(p)for p in successor_view['all_historical_pairs']}
    live={tuple(p)for p in successor_view['operative_pairs']}
    need({pair(c)for c in contexts}==historical,'Historical context binding universe differs')
    for row in old['rows']:
        need(all(type(i)is int and 0<=i<len(contexts) and pair(contexts[i])==pair(row)for i in row['all_context_indices']),'Literal context identity mismatch')
    for field,group in [('successor_pending_contexts',live),('completed_contexts',done),('inherited_completed_contexts',olddone),('newly_completed_contexts',new)]:
        need(sum(pair(c)in group for c in contexts)==counts[field],'Independent historical context partition differs: '+field)
    need(all(q[k]==v for k,v in counts.items()),'Root qualification differs from actual row/context counts')
    need(q['old_incorrect_header']=={k:old[k]for k in ('active_contexts','completed_input_contexts')},'Old frozen header differs')
    need(q['corrected_investigation_header']==dict(active_contexts=counts['opening_investigation_contexts'],completed_input_contexts=counts['inherited_completed_contexts']),'Corrected header differs')
    expected=dict(old)
    expected.update(q['corrected_investigation_header'])
    expected.update(original_coverage=q['coverage'],root_adoption_required=False,
        count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',
        opening_investigation_bindings=counts['opening_investigation_bindings'],
        opening_investigation_contexts=counts['opening_investigation_contexts'],
        successor_pending_bindings=counts['successor_pending_bindings'],
        successor_pending_contexts=counts['successor_pending_contexts'],
        completed_local_bindings=counts['completed_local_bindings'],
        successor_completed_contexts=counts['completed_contexts'],
        inherited_completed_contexts=counts['inherited_completed_contexts'],
        newly_completed_contexts=counts['newly_completed_contexts'])
    need(qualified==expected,'Qualified coverage changes something beyond exact admitted metadata')
    need(qualified['rows']==old['rows'],'Literal evidence rows changed')
    return qualified,dict(schema='Theory402QualifiedPredecessorCoverageSelection-v1',automatic_promotions=0,
        qualification=qualification_ref,historical_coverage=q['coverage'],selected_coverage=q['qualified_coverage'],
        derived_counts=counts,all_literal_rows_and_provenance_equal=True,
        independent_historical_occurrence_partition_checked=True,root_adoption_status_explicitly_qualified=True)
