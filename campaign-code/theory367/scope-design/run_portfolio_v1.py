#!/usr/bin/env python3
"""Execute separately authorized public Source; preserve each entire branch."""
import argparse
from collections import Counter
import gzip
import importlib
import json
from pathlib import Path
import re
import sys
from common_v1 import ROOT,OWN,metadata,read,pin,verify_pin,digest,canonical,pointer,resolve_ref,check_references,write,now,exact_zero,assert_zero_tree
SCHEMA='Theory367CompactProspectivePortfolio-v1'
LITERAL_REJECTIONS={'declared-intent-not-visible','conflicting-declared-intent'}
sys.dont_write_bytecode=True

def compressed(path,value,out):
    p=(out/path).resolve();assert p.is_relative_to(OWN)
    raw=canonical(value)
    with p.open('xb')as h:h.write(gzip.compress(raw,mtime=0))
    return pin(p)

def validate_ready(portfolio_path,ready_path):
    portfolio,ready=read(portfolio_path),read(ready_path)
    assert portfolio['schema']==SCHEMA and ready['schema']==SCHEMA+':SearchReady'
    assert ready['campaign']=='theory367'and ready['authorized_by']=='/root'
    for k in ('root_ready','blind_ready','source_runner_authorized','immutable_inputs_and_code_reviewed'):assert ready[k]is True,'Root readiness false: '+k
    assert exact_zero(ready['automatic_promotions'])and exact_zero(portfolio['automatic_promotions'])
    assert ready['portfolio']==pin(portfolio_path)['path']
    pins={r['path']:r for r in ready['pins']}
    required=[pin(portfolio_path),portfolio['complete_retained_contexts'],portfolio['authoritative_scope'],portfolio['immutable_predecessor'],portfolio['opening_gate'],portfolio['blind_packet'],portfolio['baseline_configuration'],portfolio['baseline_manual'],portfolio['baseline_original_question_context'],*portfolio['code_pins']]
    for r in required:assert pins[r['path']]==r;verify_pin(r)
    assert pin(__file__)==portfolio['prepared_runner']
    gate=metadata.verify_opening_gate(ROOT,ready['opening_gate'],ready['scope'],'theory367')
    assert gate['blind_packet']==ready['blind_packet']
    for key,ref,live in [('config','baseline_configuration','search-current.json'),('manual','baseline_manual','search-manual.md')]:
        assert ready[key]==portfolio[ref]['path']and(ROOT/ready[key]).read_bytes()==(ROOT/live).read_bytes()
    view=read(portfolio['complete_retained_contexts']['path']);registry=view['scopes'];cache={}
    refs=check_references(view,registry,cache)
    used=set()
    for row in portfolio['requests']:
        assert row['query']not in used;used.add(row['query'])
        record=pointer(view,row['full_context']['json_pointer']);assert digest(record)==row['full_context']['canonical_sha256']
        assert row['full_context']['manifest']==portfolio['complete_retained_contexts']and row['explicit_intent_arguments']=={}and row['limit_per_arm']==4 and exact_zero(row['native_checker_budget'])
        for r in row['operand_references']:resolve_ref(registry,r,cache)
        if row['exact_original_parent_question']:assert row['query']==record['question']and row['kind']=='parent'
        else:metadata.lexical_bounds(row['query'])
    assert len(used)==portfolio['request_count']==245
    return portfolio,ready,read(ready['config']),pins,refs

def validate_result(result,row,config):
    assert result['question']==row['query']and exact_zero(result['automatic_promotions']);assert_zero_tree(result)
    for _,item in metadata.walk(result):
        for key in ('native_checker_calls','native_constructor_calls'):
            if key in item:assert exact_zero(item[key]),'Unexpected native execution'
    for key in ('literature_candidates','current_manual_receiver_bindings'):assert exact_zero(result[key]['native_checker_calls'])
    assert result['current_root_adjudication']==config['current_root_adjudication']
    if row['exact_original_parent_question']:
        matches=result['retained_question_context']['rows'];assert len(matches)==1 and matches[0]['commitment_id']==row['identity']and matches[0]['question']==row['query']

def load_trace(path):return json.loads(gzip.decompress((ROOT/path).read_bytes()))

def main():
    p=argparse.ArgumentParser();p.add_argument('--portfolio',default='campaign-code/theory367/scope-design/prospective-portfolio-v1.json');p.add_argument('--ready',required=True);p.add_argument('--run-id',default='prospective-v1');p.add_argument('--continue-from',action='append',default=[]);a=p.parse_args()
    assert re.fullmatch('[a-z0-9][a-z0-9_-]*',a.run_id)
    portfolio,ready,config,pins,refcount=validate_ready(a.portfolio,a.ready);pref=pin(a.portfolio);out=OWN/'runs'/a.run_id
    assert out.is_dir()and all((out/'queries'/r['kind']).is_dir()for r in portfolio['requests']),'Precreate all output routes before live Source'
    assert not(out/'freeze.json').exists(),'Occupied append-only run'
    by_id={r['request_id']:r for r in portfolio['requests']};previous={};ancestors=[]
    for path in a.continue_from:
        receipt=read(path);assert receipt['portfolio']==pref and receipt['schema']in(SCHEMA+':ExecutionReceipt',SCHEMA+':ExecutionFailure');ancestors.append(pin(path))
        for r in receipt['requests']:
            row=by_id[r['request_id']];assert r['frozen_proposal_sha256']==digest(row);verify_pin(r['raw']);verify_pin(r['query_receipt'])
            raw=load_trace(r['raw']['path']);assert raw['status']=='PASS'and raw['frozen_proposal']==row
            if raw['branch']=='returned-full-portfolio':validate_result(raw['actual_query'],row,config)
            else:assert raw['branch']=='bounded-literal-intent-rejection'and raw['error']['reason']in LITERAL_REJECTIONS
            assert r['request_id']not in previous or previous[r['request_id']]==r;previous[r['request_id']]=r
    freeze=write('freeze.json',dict(schema=SCHEMA+':ExecutionFreeze',started_utc=now(),portfolio=pref,ready=pin(a.ready),scope=portfolio['authoritative_scope'],complete_contexts=portfolio['complete_retained_contexts'],verified_context_references=refcount,
        continued_from=ancestors,previously_completed_ids_not_replayed=sorted(previous),automatic_promotions=0,native_checker_budget=0,
        question_to_proposal_frozen_before_constructor_choice=True,one_actual_backend_instance=True,guards_and_source_arms_unchanged=True,
        trusted_metadata_boundary='All output routes precreated; no global/top-level/new apoly names or pinned source changes while live. Fail-stop; no monkeypatch, reseal or autoheal.'),out)
    live=None;terminal=None;active=None;done=[];errors=[];statistics=None
    sys.path.insert(0,str(ROOT/'apoly'))
    try:
        live=importlib.import_module(config['backend']).AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
        from continuation_search_extension import question_context
        live.verify()
        for row in portfolio['requests']:
            if row['request_id']in previous:continue
            active=row;actual=None;error=None
            exact=question_context(config['retained_question_context'],row['query'])
            if row['exact_original_parent_question']:assert len(exact['rows'])==1 and exact['rows'][0]['commitment_id']==row['identity']
            try:
                actual=live.source.query(row['query'],limit=4);validate_result(actual,row,config);branch='returned-full-portfolio'
            except BaseException as exc:
                allowed=isinstance(exc,ValueError)and str(exc)in LITERAL_REJECTIONS
                error=dict(exception_type=type(exc).__name__,reason=str(exc),bounded_literal_intent_rejection=allowed,mathematical_no_path_claimed=False)
                branch='bounded-literal-intent-rejection'if allowed else'unexpected-error'
            status='FAIL'if branch=='unexpected-error'else'PASS'
            raw=compressed(row['anticipated_trace_suffix'],dict(schema=SCHEMA+':ActualQueryRaw',status=status,branch=branch,frozen_proposal=row,full_context=row['full_context'],actual_query=actual,error=error,
                exact_original_context=exact if row['exact_original_parent_question']else None,actual_public_source_call=True,source_query_branch_captured=True,native_checker_calls=0,automatic_promotions=0),out)
            qr=write(row['anticipated_trace_suffix'].removesuffix('.json.gz')+'.receipt.json',dict(schema=SCHEMA+':QueryReceipt',status=status,branch=branch,request_id=row['request_id'],raw=raw,frozen_proposal_sha256=digest(row),source_query_branch_captured=True,automatic_promotions=0),out)
            r=dict(request_id=row['request_id'],kind=row['kind'],identity=row['identity'],query=row['query'],parents=row['target_parent_ids'],branch=branch,raw=raw,query_receipt=qr,frozen_proposal_sha256=digest(row),exact_original_parent_question=row['exact_original_parent_question'],source_query_branch_captured=True,automatic_promotions=0,native_checker_calls=0,full_question_closed=False)
            (errors if status=='FAIL'else done).append(r);print('CHECKPOINT prospective '+row['request_id']+' '+branch,flush=True)
            if status=='FAIL':raise RuntimeError('Unexpected public Source branch preserved: '+error['reason'])
            live.verify()
        live.verify();statistics=dict(live._snapshot.statistics)if live._snapshot else dict(mode='full-sha')
        for r in pins.values():verify_pin(r)
    except BaseException as exc:terminal=exc
    finally:
        if live is not None:
            try:live.close()
            except BaseException as exc:
                if terminal is None:terminal=exc
    complete={**previous,**{r['request_id']:r for r in done}};success=terminal is None and len(complete)==portfolio['request_count']
    receipt=dict(schema=SCHEMA+(':ExecutionReceipt'if success else':ExecutionFailure'),status='PASS'if success else'FAIL',ended_utc=now(),campaign='theory367',portfolio=pref,freeze=freeze,
        requests=list(complete.values()),request_count=len(complete),expected_request_count=portfolio['request_count'],new_public_source_calls=len(done)+len(errors),consumed_previous_branches_without_replay=len(previous),
        full_source_portfolios=sum(r['branch']=='returned-full-portfolio'for r in complete.values()),bounded_literal_rejections=sum(r['branch']=='bounded-literal-intent-rejection'for r in complete.values()),
        exact_original_parent_count=sum(r['exact_original_parent_question']for r in complete.values()),uncaptured_branches=0,unexpected_error_branches=errors,pending_request_ids=[rid for rid in by_id if rid not in complete],continued_from=ancestors,
        verification_statistics=statistics,actual_backend=config['backend'],automatic_promotions=0,native_checker_calls=0,native_constructor_calls=0,full_parent_closures=0,backend_and_default_data_changed=False,corpus_mirror_mutated=False,
        mathematical_completion_claimed=False,all_frozen_requests_executed_with_complete_branch_capture=success,authority='Public Source retrieval evidence only; receiver-local mathematics, source verification and promotion are separate.')
    if terminal:receipt.update(error_type=type(terminal).__name__,reason=str(terminal),active_request_id=active['request_id']if active else None)
    r=write('receipt.json'if success else'failure.json',receipt,out);print(('PASS'if success else'FAIL')+' prospective '+str(r),flush=True)
    if not success:raise SystemExit(1)

if __name__=='__main__':main()
