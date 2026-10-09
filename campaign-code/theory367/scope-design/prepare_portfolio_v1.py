#!/usr/bin/env python3
"""Freeze 245 complete-context requests without constructing Source."""
import argparse
from pathlib import Path
from common_v1 import ROOT, OWN, metadata, read, pin, pointer, digest, resolve_ref, short_query, lexical_bounds, verify_pin, write, now

SCHEMA='Theory367CompactProspectivePortfolio-v1'
KINDS=('parent','facet','candidate','cp-test','prym-test','cp-action','old-route','new-route','topology-test','ranking-test')

def main():
    p=argparse.ArgumentParser();p.add_argument('--assignment',default='campaign-code/theory367/scope-design/assignment-view-v1.json');p.add_argument('--opening-ready',default='campaign-code/theory367/discovery-prep/opening-ready-v1.json');p.add_argument('--config',default='theory366-search-current-v2.json');p.add_argument('--manual',default='theory366-search-manual-v2.md');a=p.parse_args()
    view=read(a.assignment);registry=view['scopes'];scopepath=registry['opening']['path'];scope=read(scopepath);cache=dict(opening=scope)
    gate=metadata.verify_opening_gate(ROOT,a.opening_ready,scopepath,'theory367')
    config=read(a.config)
    assert (ROOT/a.config).read_bytes()==(ROOT/'search-current.json').read_bytes()
    assert (ROOT/a.manual).read_bytes()==(ROOT/'search-manual.md').read_bytes()
    assert config['backend']=='theory366_live_search_current' and config['automatic_promotions']==0
    baseline=read(config['retained_question_context']);by_id={r['commitment_id']:r for r in baseline['rows']}
    assert set(by_id)==set(view['parents'])
    for q in scope['questions']:
        prior=by_id[q['commitment_id']]
        for key in ('question','completion_test','original_registered_next_action'):assert prior[key]==q[key]
    contextpin=pin(a.assignment);rows=[];used=set()
    def append(kind,identity,context,parents,operand_refs,lexical_override=None):
        operands=[resolve_ref(registry,r,cache)for r in operand_refs]
        record=pointer(view,context)
        if kind=='parent':
            query=record['question'];assert query not in used;used.add(query)
            extraction=dict(policy='Exact original registered question; punctuation and terms unchanged; no implicit typed operands.')
            bounds=dict(characters=len(query),exact_original_question=True,unchanged_punctuation_and_terms=True,typed_intent_inferred=False)
        else:
            query,extraction=short_query(operands,identity,used,lexical_override)
            bounds=lexical_bounds(query)
        rows.append(dict(request_id=kind+'.'+identity,kind=kind,identity=identity,query=query,lexical_bounds=bounds,lexical_extraction=extraction,
            full_context=dict(manifest=contextpin,json_pointer=context,canonical_sha256=digest(record)),operand_references=operand_refs,
            target_parent_ids=sorted(set(parents)),limit_per_arm=4,explicit_intent_arguments={},native_checker_budget=0,
            supported_api='AtlasObjectBoundSearch.source.query(query, limit=4)',anticipated_trace_suffix='queries/'+kind+'/'+identity+'.json.gz',
            exact_original_parent_question=kind=='parent',short_request_infers_exact_original_context=False,
            complete_questions_guards_proofs_attempts_producers_watches_preserved=True,completed_local_tests_are_inputs_not_replayed=True,
            source_read_or_constructor_selected=False,automatic_promotions=0))
    for cid,r in view['parents'].items():
        append('parent',cid,'/parents/'+cid,[cid],[r['field_references']['question_and_completion']['current_parent_remaining_operand']])
    for fid,r in view['operative_facets'].items():append('facet',fid,'/operative_facets/'+fid,r['parents'],r['operand_refs'])
    for fid,r in view['pending_candidates'].items():
        operand=scope['pending_candidate_current_remaining_operands'][fid];op='/pending_candidate_current_remaining_operands/'+fid
        if isinstance(operand,dict)and' missing_receiver_maps' in operand:op+='/missing_receiver_maps';operand=operand[' missing_receiver_maps']
        if isinstance(operand,dict)and'missing_receiver_maps' in operand:op+='/missing_receiver_maps';operand=operand['missing_receiver_maps']
        from common_v1 import reference
        append('candidate',fid,'/pending_candidates/'+fid,r['parents'],[reference(op,operand)])
    for rid,r in view['auxiliary_requests'].items():append(r['kind'],r['identity'],'/auxiliary_requests/'+rid,r['parents'],[r['operand']])
    assert len(rows)==245 and len(used)==245 and len({r['request_id']for r in rows})==245
    assert {p for r in rows for p in r['target_parent_ids']}==set(view['parents'])
    # Reserve every execution route BEFORE opening a live Source instance.
    for run in ('prospective-v1','prospective-resume-v2','prospective-resume-v3'):
        out=OWN/'runs'/run;out.mkdir(parents=True,exist_ok=True)
        for kind in KINDS:(out/'queries'/kind).mkdir(parents=True,exist_ok=True)
    owncode=[pin(OWN/name)for name in ('common_v1.py','prepare_scope_v1.py','prepare_portfolio_v1.py','run_portfolio_v1.py')]
    commonpin=pin('campaign-code/theory366/discovery-prep/common.py')
    portfolio=dict(schema=SCHEMA,campaign='theory367',created_utc=now(),authority='Frozen advisory proposal metadata only; no Source, corpus or mathematical attempt.',
        execution_status='prepared; separate root readiness seal required',automatic_promotions=0,request_count=len(rows),counts=view['counts'],requests=rows,
        authoritative_scope=registry['opening'],immutable_predecessor=registry['predecessor'],complete_retained_contexts=contextpin,
        opening_gate=pin(a.opening_ready),blind_packet=pin(gate['blind_packet']),baseline_configuration=pin(a.config),baseline_manual=pin(a.manual),
        baseline_original_question_context=pin(config['retained_question_context']),baseline_backend=config['backend'],baseline_entrypoint=config['entrypoint'],
        code_pins=owncode+[commonpin],prepared_runner=pin(OWN/'run_portfolio_v1.py'),preparation_script=pin(OWN/'prepare_portfolio_v1.py'),
        native_checker_budget=0,native_constructor_calls=0,math_completion_claimed=False,source_verification_executed=False,
        no_path_boundary='Bounded by frozen full question/context, literal lexical subset, atlas/grammar/sources, limit4 and exact guards. No unrestricted impossibility or native realization is inferred.',
        storage_boundary='One pinned complete opening scope plus indexed references; no whole-parent/advisory prose duplicated per request.')
    pref=write('prospective-portfolio-v1.json',portfolio)
    required=[pref,contextpin,registry['opening'],registry['predecessor'],pin(a.opening_ready),pin(gate['blind_packet']),pin(a.config),pin(a.manual),pin(config['retained_question_context'])]+owncode+[commonpin]
    write('source-ready-template-v1.json',dict(schema=SCHEMA+':SearchReady',campaign='theory367',authorized_by='/root',root_ready=False,blind_ready=False,source_runner_authorized=False,
        immutable_inputs_and_code_reviewed=False,portfolio=pref['path'],scope=scopepath,config=a.config,manual=a.manual,opening_gate=a.opening_ready,blind_packet=gate['blind_packet'],pins=required,automatic_promotions=0))
    write('portfolio-metadata-preflight-v1.json',dict(schema=SCHEMA+':Preflight',status='PASS',portfolio=pref,request_count=len(rows),counts=dict(__import__('collections').Counter(r['kind']for r in rows)),
        complete_parent_queries_unchanged=True,short_lexical_nonparents_max32=True,full_nonparent_operands_separately_referenced=True,all_output_kind_directories_precreated=True,
        source_calls=0,corpus_calls=0,native_checker_calls=0,mathematical_attempts=0,automatic_promotions=0))
    print(dict(status='PASS',requests=len(rows),portfolio=pref),flush=True)

if __name__=='__main__':main()
