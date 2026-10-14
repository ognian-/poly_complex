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

def normalize_qualified_investigation_header(coverage,view,lifecycle,new_completion_count,qualification,coverage_pin):
    """Proposed qualification schema; adapt only to the final root-selected schema.

    The caller must verify both the qualification pin and coverage pin before
    invoking this pure normalizer. The returned copy feeds unchanged v3 exact
    operative projection. Original coverage bytes and every row stay untouched.
    """
    need(qualification.get('schema')=='Theory401CoverageContextCountQualification-v1','Explicit count-semantics schema required')
    need(qualification.get('root_adjudicated')is True and qualification.get('adjudicated_by')=='root','Root count qualification absent')
    need(type(qualification.get('automatic_promotions'))is int and qualification['automatic_promotions']==0,'Count authority boundary')
    need(qualification.get('coverage')==coverage_pin,'Qualification names another actual coverage')
    expected=context_counts(coverage,view,lifecycle,new_completion_count)
    need(qualification['derived_counts']==expected,'Qualification does not equal actual row-derived partition')
    need(qualification['historical_header']=={k:coverage[k]for k in ('active_contexts','completed_input_contexts','historical_contexts')},'Historical header differs')
    need(qualification.get('historical_bytes_preserved')is True,'Historical bytes preservation absent')
    result=deepcopy(coverage)
    result['active_contexts']=expected['opening_investigation_contexts']
    result['completed_input_contexts']=expected['inherited_completed_contexts']
    need(result['rows']==coverage['rows'],'Literal row content changed')
    need(result['active_contexts']+result['completed_input_contexts']==result['historical_contexts'],'Normalized investigation header inconsistent')
    return result,expected

def opening_artifact_cap(destination):
    """Only complete402 lane assignments need the larger repository-safe cap."""
    pattern=r'campaign-code/theory402/root/assignment-[a-z0-9-]+-v1\.json'
    return 100_000_000 if re.fullmatch(pattern,destination) else 1_000_000

def check_opening_artifact(destination,raw):
    cap=opening_artifact_cap(destination)
    need(type(raw)is bytes and len(raw)<cap,'Explicit opening artifact cap exceeded')
    return cap
