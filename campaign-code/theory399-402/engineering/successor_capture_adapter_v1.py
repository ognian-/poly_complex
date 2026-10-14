"""Pure proposed adapters. No file writes, capture, opening or authority mutation.

Root must review and install a new transition version before using these.
The inherited transition and its historical engine manifest stay unchanged.
"""
from copy import deepcopy
import ast
import io
import re
import tokenize

REPLACEMENTS={
    'publication-prep/publish_scoped_math_v11.py':'publication-prep/publish_scoped_math_v12.py',
    'publication-prep/run_publication_v16.py':'publication-prep/run_publication_v18.py',
    'publication-prep/finalize_continuity_v8.py':'publication-prep/finalize_continuity_v9.py',
    'publication-engineering/finish_campaign_v7.py':'publication-engineering/finish_campaign_v8.py',
}
ADDITIONAL_ROLES={'publication-prep/optional_search_admission_v1.py','review-publication/derive_context_counts_v1.py'}

def need(ok,message):
    if not ok:raise ValueError(message)

def translate_current_engine(source):
    """Explicit reviewed source401 -> destination402; preserve runtime identities."""
    mapping={400:401,401:402,402:403}
    result=[]
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        text=token.string
        if token.type==tokenize.NUMBER and text in map(str,mapping):
            text=str(mapping[int(text)])
        elif token.type in (tokenize.STRING,tokenize.COMMENT,tokenize.NAME,getattr(tokenize,'FSTRING_MIDDLE',-1)):
            text=re.sub(r'(?i)(theory)(400|401|402)(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),text)
            text=re.sub(r'\bt401(?=[-_])','t402',text)
        result.append(token._replace(string=text))
    output=tokenize.untokenize(result)
    ast.parse(output)
    for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',source):
        need(output.count(runtime)==source.count(runtime),'Historical runtime identity changed')
    return output

def replace_generated_publication_roles(inherited_generated,reviewed_sources):
    """In-memory plan only. Caller pin-checks the explicit401 source manifest.

    These current sources already contain required storage/search adaptations. Applying
    the old398 storage/search text patches to them a second time is incorrect.
    """
    expected=set(REPLACEMENTS.values())|ADDITIONAL_ROLES
    need(set(reviewed_sources)==expected,'Exact reviewed source roles required')
    result=dict(inherited_generated)
    prefix='campaign-code/theory402/'
    for old,new in REPLACEMENTS.items():
        need(prefix+old in result and prefix+new not in result,'Unexpected generated role set')
        del result[prefix+old]
        result[prefix+new]=translate_current_engine(reviewed_sources[new]).encode()
    for role in ADDITIONAL_ROLES:
        need(prefix+role not in result,'Repeated helper role')
        source=translate_current_engine(reviewed_sources[role])
        if role=='review-publication/derive_context_counts_v1.py':
            source=adapt_zero_closure_counts(source)
        result[prefix+role]=source.encode()
    need(len(result)==len(inherited_generated)+len(ADDITIONAL_ROLES),'Engine role conservation differs')
    return result

def adapt_zero_closure_counts(source):
    """Only generated402 helper: None means no newly admitted local closures.

    Nonempty lifecycle changes without admission still fail the exact partition.
    Empty/malformed mappings are not silently interpreted as absent admission.
    Source401 is kept byte-identical and separately pinned in the manifest.
    """
    old="    closed={(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}"
    new="    closed=set() if admission is None else {(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}"
    need(source.count(old)==1,'Exact zero-admission helper adaptation anchor absent')
    result=source.replace(old,new)
    ast.parse(result)
    return result

def context_counts(coverage,view,lifecycle,new_completion_count):
    """Derive binding and occurrence counts from actual values, never headers."""
    def pair(row):return row['commitment_id'],row['facet_id']
    rows=coverage['rows'];keys=[pair(r)for r in rows]
    need(len(keys)==len(set(keys)),'Repeated investigation binding')
    live={tuple(p)for p in view['operative_pairs']}
    done={tuple(p)for p in view['completed_local_pairs']}
    historical={tuple(p)for p in view['all_historical_pairs']}
    need(not live&done and live|done==historical,'Not an exact historical binding partition')
    complete=lifecycle['completed_bindings']
    need({pair(r)for r in complete}==done and len(complete)==len(done),'Lifecycle/view mismatch')
    need(type(new_completion_count)is int and 0<=new_completion_count<=len(complete),'Invalid new count')
    additions=complete[-new_completion_count:]if new_completion_count else[]
    newly_done={pair(r)for r in additions}
    need(set(keys)==live|newly_done and not live&newly_done,'Opening investigations not pending plus exact new completions')
    need(all(r['facet_closed']is(pair(r)in newly_done)and r['broader_parent_closed']is False for r in rows),'Exact closure flags differ')
    all_occurrences=[i for r in rows for i in r['all_context_indices']]
    need(len(all_occurrences)==len(set(all_occurrences)),'Repeated investigation context occurrence')
    opening_contexts=len(all_occurrences)
    pending_contexts=sum(len(r['all_context_indices'])for r in rows if pair(r)in live)
    new_contexts=sum(len(r['all_context_indices'])for r in rows if pair(r)in newly_done)
    need(opening_contexts==pending_contexts+new_contexts,'Context partition differs')
    total=coverage['historical_contexts']
    need(type(total)is int and total>=opening_contexts,'Invalid historical context count')
    return dict(opening_investigation_bindings=len(rows),opening_investigation_contexts=opening_contexts,
        successor_pending_bindings=len(live),successor_pending_contexts=pending_contexts,
        completed_local_bindings=len(done),historical_contexts=total,
        completed_contexts=total-pending_contexts,inherited_completed_contexts=total-opening_contexts,
        newly_completed_binding_count=len(newly_done),newly_completed_contexts=new_contexts)


def opening_artifact_cap(destination):
    """Only complete402 lane assignments need the larger repository-safe cap."""
    pattern=r'campaign-code/theory402/root/assignment-[a-z0-9-]+-v1\.json'
    return 100_000_000 if re.fullmatch(pattern,destination) else 1_000_000

def check_opening_artifact(destination,raw):
    cap=opening_artifact_cap(destination)
    need(type(raw)is bytes and len(raw)<cap,'Explicit opening artifact cap exceeded')
    return cap

"""Pure additive count adapter for the actual root-selected401 qualification.

No writes or authority mutation. The caller supplies pinned IO and the actual
closed successor view. v1's engine role and assignment-cap proposals remain.
"""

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

"""Explicit closed-frontier gate, appended to the proposed installed helper."""

def select_frontier_qualified_coverage(n,pointer,successor_view,read,pin):
    need(n==402,'This reviewed count bridge is specific to401 ->402')
    def checked(ref):
        need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact frontier role pin required')
        need(pin(ref['path'])==ref,'Changed frontier role: '+ref['path'])
        return read(ref['path'])
    need(pointer.get('active_campaign')==401 and pointer.get('active_campaign_status')=='actual-clean-closed','Actual closed401 frontier required')
    qref=pointer['coverage_count_qualification']
    aref=pointer['coverage_count_qualification_admission']
    need(aref['path']=='campaign-code/theory401/root/closure-count-qualification-v1.json','Wrong explicit closure-count admission role')
    admission=checked(aref)
    need(admission.get('schema')=='Theory401ClosureCountQualificationAdmission-v1','Unknown closure-count admission schema')
    need(admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root' and type(admission.get('automatic_promotions'))is int and admission['automatic_promotions']==0,'Root closure-count admission absent')
    need(admission['qualification']==qref,'Frontier and admission count qualification differ')
    q=checked(qref)
    need(admission['historical_coverage']==q['coverage'] and admission['qualified_coverage']==q['qualified_coverage'],'Closure admission coverage pair differs')
    need(pointer['current_receiver_coverage']==q['qualified_coverage'],'Current coverage is not the explicitly qualified v2')
    clean=checked(admission['actual_clean_closure'])
    validation=checked(admission['validation'])
    checked(admission['independent_review'])
    need(admission['actual_clean_closure']==pointer['actual_clean_closure'],'Current actual clean receipt differs')
    need(admission['validation']==pointer['current_validation']==clean['validation'],'Actual clean validation differs')
    need(clean.get('campaign')==401 and clean.get('clean_tree')is True and clean.get('next_campaign_unopened')is True,'Wrong/unclosed predecessor receipt')
    need(clean['complete_successor']==pointer['commitment_scope'],'Actual clean successor differs')
    need(validation['full_coverage']==q['coverage'],'Historic validation coverage is not the qualified predecessor')
    if 'campaign_closure'in admission:
        checked(admission['campaign_closure'])
        need(admission['campaign_closure']==pointer['campaign_closure']==clean['closure'],'Campaign closure bridge differs')
    coverage,receipt=select_qualified_coverage(qref,pointer['current_receiver_coverage'],successor_view,read,pin)
    receipt.update(closure_count_admission=aref,actual_clean_closure=admission['actual_clean_closure'],validation=admission['validation'],independent_review=admission['independent_review'])
    return coverage,receipt
