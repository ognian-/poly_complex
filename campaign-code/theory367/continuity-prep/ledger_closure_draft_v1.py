"""Root-usable append-only ledger/closure preparation; no authoritative writes.

build_events() emits one explicit change event BEFORE all 63 partial attempts.
It requires final root rows and actual CURRENT367 watches. check_draft() runs
the exact current project/validate_scope/closure_check APIs against a temporary
in-memory future ledger and verifies prospective closure except for the actual
installation of that future ledger/successor. It never prints a fake installed
closure PASS. Root publishes the draft and then runs the official CLI checker.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import json
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT, Resolver, digest, pin, pointer, read, write_new, canonical
sys.path.insert(0,str(ROOT/'apoly'))
import research_commitments as rc

OPENING='campaign-code/theory367/execution-scope-v1.json'
ASSIGNMENT='campaign-code/theory367/scope-design/assignment-view-v1.json'
EMPTY_CHANGES=dict(lines=[],inputs=[],commitment_ids=[])
REQUIRED_LANES=('prospective_search','source_mechanisms','atlas_publication','successor_scope')
RECURRENT_LANES=('benchmark_halo','corpus_observatory','trajectory_policy','orthogonal')

def latest_ledger():
    raw=(ROOT/rc.EVENTS).read_bytes()
    events=[json.loads(line)for line in raw.splitlines()if line]
    if not raw.endswith(b'\n'):raise ValueError('ledger must end at a complete line boundary')
    rc.project(events)
    return raw,events

def verify_current_watches(path,parents,resolver):
    watch=read(path)
    if watch.get('status')!='PASS' or watch.get('automatic_promotions')!=0 or watch.get('native_checker_calls')!=0 or watch.get('uncaptured_branches')!=0:
        raise ValueError('actual native-zero complete CURRENT367 watch receipt required')
    if watch.get('pending_request_ids') or watch.get('unexpected_error_branches'):
        raise ValueError('watch receipt retains unexecuted/error branches')
    found={}
    for row in watch['requests']:
        if row['kind']!='parent':continue
        cid=row.get('identity') or row['id'].removeprefix('parent.')
        if cid in found or cid not in parents:raise ValueError('duplicate/invented current parent watch')
        if row.get('query')!=parents[cid]['question']:raise ValueError('current watch narrowed original question')
        resolver.verify_pin(row['raw']);captured=read(row['raw']['path'])
        actual=captured.get('actual_query',captured.get('actual_source_result',captured))
        if actual.get('current_root_adjudication')!='theory367-commitment-adjudication-v1.json':
            raise ValueError('watch is historical or not actual CURRENT367')
        if captured.get('native_checker_calls',row.get('native_checker_calls'))!=0:
            raise ValueError('current watch silently executes native constructor')
        if row.get('source_query_branch_captured')is not True:
            raise ValueError('uncaptured current Source branch')
        found[cid]=row
    if set(found)!=set(parents):raise ValueError('all original63 parents require actual current watches')
    return watch,found

def build_events(final_adjudication,actual_watch_receipt,publication,changed_lines,changed_inputs):
    raw,events=latest_ledger();scope=read(OPENING);a=read(ASSIGNMENT);resolver=Resolver(a['scopes'])
    rc.validate_scope(events,scope,raw)
    current=rc.project(events)
    parents={q['commitment_id']:q for q in scope['questions']}
    final=read(final_adjudication)
    if final.get('adjudicated_by')!='root' or type(final.get('automatic_promotions'))is not int or final['automatic_promotions']!=0:
        raise ValueError('final root adjudication required')
    if final.get('postchange_queries_pending')is True or final.get('full_parent_closures',0)!=0:
        raise ValueError('final watch debt remains or broader-parent closure is outside this builder')
    rows=final.get('rows',final.get('parents'))
    if not isinstance(rows,list):raise ValueError('root final63 rows required')
    bound={r.get('commitment_id',r.get('parent')):(i,r)for i,r in enumerate(rows)}
    if len(rows)!=63 or set(bound)!=set(parents):raise ValueError('final adjudication drops/invents/duplicates original63')
    _,watches=verify_current_watches(actual_watch_receipt,parents,resolver)
    for ref in [pin(final_adjudication),pin(actual_watch_receipt),pin(publication)]:resolver.verify_pin(ref)
    if not changed_lines or not changed_inputs:raise ValueError('name actual changed lineages and producer/source inputs')
    change=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='change',scope_id=scope['scope_id'],
        automatic_promotions=0,reason='Root published new receiver-local Theory367 mathematics, source/guard refinements and current search services; each original unfinished question receives the later actual CURRENT367 watch and final root pass below.',
        changes=dict(lines=list(changed_lines),inputs=list(changed_inputs),commitment_ids=sorted(parents)),
        evidence=[pin(final_adjudication),pin(publication),pin(actual_watch_receipt)])
    new=[change]
    for cid in scope['carried_commitment_ids']:
        i,row=bound[cid];old=parents[cid]
        if row.get('question',row.get('original_question'))!=current[cid]['question'] or old['question']!=current[cid]['question']:
            raise ValueError('original registered question changed: '+cid)
        if row.get('completion_test',row.get('original_completion_test'))!=current[cid]['completion_test']:
            raise ValueError('original completion test changed: '+cid)
        if row.get('full_parent_closed')is True:raise ValueError('a local result cannot close broader parent')
        result=row.get('receiver_local_adjudication',row.get('new_parent_result',row.get('result')))
        next_action=row.get('next_action')
        residual=row.get('remaining_full_question',row.get('exact_missing_operand'))
        if not result or not next_action or not residual:raise ValueError('final row lacks substantive result/action/residual: '+cid)
        if not row.get('original_registered_next_action') or row['original_registered_next_action']!=old.get('original_registered_next_action'):
            raise ValueError('original promised action dropped/changed: '+cid)
        new.append(dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+len(new)+1,event='attempt',
            commitment_id=cid,scope_id=scope['scope_id'],question_addressed=current[cid]['question'],
            completion_test_addressed=current[cid]['completion_test'],original_registered_next_action=row['original_registered_next_action'],
            outcome='partial',result=result,evidence=[pin(final_adjudication),pin(publication),pin(actual_watch_receipt),watches[cid]['raw']],
            next_action=next_action,remaining_full_question=residual,
            atlas_disposition=dict(status='published',evidence=pin(publication),authority='root scoped written/finite/source mathematics only; broader original parent remains pending'),
            revisit_triggers=list(dict.fromkeys(old.get('watch_inputs',[])+old.get('watch_lines',[])+list(changed_inputs)+list(changed_lines))),
            changes=deepcopy(EMPTY_CHANGES),adjudicated_by='root',automatic_promotions=0,
            full_original_parent_ref=a['parents'][cid]['full_parent'],
            final_root_row_ref=dict(manifest=pin(final_adjudication),json_pointer='/'+('rows'if'rows'in final else'parents')+'/'+str(i),canonical_sha256=digest(row),full_record_preserved=True),
            actual_current_parent_watch=watches[cid]['raw'],full_parent_closed=False,
            current_local_facet_delta_refs=row.get('attached_new_facet_refs',[])))
    # Exact record consistency on the actual event schema; root mathematics remains
    # the final row's responsibility. All change events precede every attempt.
    rc.project(events+new)
    future_raw=raw+b''.join(canonical(e)+b'\n'for e in new)
    return dict(schema='Theory367LedgerAppendDraft-v1',automatic_promotions=0,
        base_ledger=dict(path=rc.EVENTS,bytes=len(raw),sha256=sha256(raw).hexdigest()),
        opening_scope=pin(OPENING),final_root_adjudication=pin(final_adjudication),actual_watch_receipt=pin(actual_watch_receipt),publication=pin(publication),
        append_events=new,future_event_count=len(events)+len(new),
        future_prefix=dict(path=rc.EVENTS,bytes=len(future_raw),sha256=sha256(future_raw).hexdigest()),
        authoritative_ledger_mutated=False,root_publication_pending=True,
        broad_parent_closures=0,new_parent_registrations=0,
        successor_scope_id='after-theory367-complete-scope-v1')

def check_draft(draft,successor,closure_evidence,recurrent_lanes):
    raw,events=latest_ledger()
    if draft['base_ledger']!=dict(path=rc.EVENTS,bytes=len(raw),sha256=sha256(raw).hexdigest()):raise ValueError('ledger changed after draft')
    future=events+draft['append_events'];future_raw=raw+b''.join(canonical(e)+b'\n'for e in draft['append_events'])
    scope=read(OPENING);scope['closure_evidence']=deepcopy(closure_evidence)
    for lane in REQUIRED_LANES:
        if not closure_evidence.get(lane):raise ValueError('missing actual closure lane: '+lane)
        for ref in closure_evidence[lane]:rc.check_ref(ROOT,ref)
    if len(closure_evidence['successor_scope'])!=1:raise ValueError('one complete standard successor required')
    if closure_evidence['successor_scope'][0]!=pin(successor):raise ValueError('successor evidence pin differs')
    for lane in RECURRENT_LANES:
        row=recurrent_lanes.get(lane,{})
        if row.get('status')not in {'ran','no-op','intentionally-deferred'}or not row.get('reason')or not row.get('evidence'):
            raise ValueError('missing explicit recurrent lane accounting: '+lane)
        for ref in row['evidence']:rc.check_ref(ROOT,ref)
    standard=read(successor)
    if standard.get('schema')!='ResearchCommitmentScope-v1':raise ValueError('materialized standard successor required by official checker')
    if standard['opening_event_count']!=len(future)or standard['opening_prefix']!=draft['future_prefix']:
        raise ValueError('successor event count/prefix must be the exact future ledger')
    if standard['scope_id']!=draft['successor_scope_id']:raise ValueError('successor must explicitly name after-theory367 scope')
    rc.validate_scope(future,standard,future_raw)
    # root=None avoids incorrectly rereading the not-yet-installed future ledger
    # from disk. Every lane and successor pin above was separately checked.
    coverage=rc.closure_check(future,scope,None)
    return dict(schema='Theory367ProspectiveLedgerClosureDraftCheck-v1',automatic_promotions=0,
        draft_record_consistency=coverage,successor=pin(successor),recurrent_lanes=recurrent_lanes,
        future_event_count=len(future),future_prefix=draft['future_prefix'],
        official_installed_closure_status='NOT-RUN: root has not appended these events or installed closure/successor',
        authority='Record/schema/coverage preparation only; mathematical admission and installed official closure remain root responsibilities')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--final-adjudication',required=True)
    parser.add_argument('--current-watch',required=True)
    parser.add_argument('--publication',required=True)
    parser.add_argument('--changed-line',action='append',required=True)
    parser.add_argument('--changed-input',action='append',required=True)
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    draft=build_events(args.final_adjudication,args.current_watch,args.publication,args.changed_line,args.changed_input)
    write_new(ROOT/args.output,draft)
    print(dict(append_events=len(draft['append_events']),future_event_count=draft['future_event_count'],broad_parent_closures=0,authoritative_ledger_mutated=False))
