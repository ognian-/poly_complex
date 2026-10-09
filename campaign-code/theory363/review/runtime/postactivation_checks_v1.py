"""Prospective actual current-data checks. Run only after sole root activation."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from threading import RLock
from types import MappingProxyType
import json,time
from theory363_live_search_current import AtlasObjectBoundSearch, CURRENT, EXTENSION_SHA
from continuation_search_extension import question_context
from verified_pin_snapshot import SnapshotRejected
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[3]
def sha(p):return sha256(p.read_bytes()).hexdigest()
def digest(value):return sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()
assert EXTENSION_SHA!='PENDING','root activation required'
config=json.loads((ROOT/'search-current.json').read_text());assert config['backend']=='theory363_live_search_current' and config['data']==CURRENT
cards=json.loads((ROOT/'theory363-external-sourcecards-v1.json').read_text())['cards']
valid=json.loads((ROOT/'search-examples/t361-graph-inputs.json').read_text())[0]
bad=deepcopy(valid);bad['id']='independent_boolean_orientation';bad['value']['leg_orientations']=[True,1,1]
card={'id':'independent_source_card_payload','type':valid['type'],'value':deepcopy(cards[0])}
start=time.monotonic();live=AtlasObjectBoundSearch(given=[valid,bad,card],use_catalogue=False,config=config['data'])
rows=[];controls=[]
try:
    assert live._eager is not None and live._snapshot is not None and len(live.native._rules)==420 and len(live.native._interfaces)==432
    assert live._snapshot.statistics['initial_sha_reads']==len(live._snapshot.expected)
    initial=dict(live._snapshot.statistics);print(json.dumps({'initialized_seconds':time.monotonic()-start,'initial_physical_pins':len(live._snapshot.expected)}),flush=True)
    source=live.source;index=source.global_index
    nodes=[json.loads(line)['payload'] for line in (ROOT/'atlas-deltas/theory363/atlas/nodes.jsonl').read_text().splitlines()]
    for node in nodes:
        h=index.handle(node['id']);loaded=index.load(h)
        assert loaded==node,(node['id'],'loaded differs')
        assert node['id'] in source.metadata.rows and source.metadata.rows[node['id']]['source']['path']=='atlas-deltas/theory363/atlas/nodes.jsonl'
        assert node['automatic_promotions']==0 and node.get('semantic_executable',False) is False
    coordinates=json.loads((ROOT/'theory363-coordinate-delta.json').read_text())['records']
    for c in coordinates:
        h=index.handle(c['id']);assert index.load(h)==c and c['id'] in source.metadata.rows
    controls.append({'name':'actual current eager Source loads every newly published node and coordinate under exact source handles','status':'PASS','nodes':len(nodes),'coordinates':len(coordinates)})
    for c in cards:
        response=source.query(c['paper_id'],limit=16)
        external=response['reviewed_external_source_candidates'];ids={r['id'] for r in external['portfolio']}
        assert c['id'] in ids and external['matching']=='explicit versioned source identifier'
        assert external['native_input_inferred'] is False and external['mirrored_corpus_counts_changed'] is False
        assert response['current_manual_receiver_bindings']['native_checker_calls']==0
        rows.append({'kind':'actual external version address','id':c['id'],'question':c['paper_id'],'status':'PASS','external_ids':sorted(ids)})
    context=json.loads((ROOT/'theory363-question-context-v1.json').read_text())
    for n,row in enumerate(context['rows']):
        q=row['question'];direct=question_context('theory363-question-context-v1.json',q)
        assert direct['rows']==[row] and direct['automatic_promotions']==0
        try:
            result=source.query(q,limit=4)
            assert result['retained_question_context']==direct
            assert result['current_root_adjudication']=='theory363-commitment-adjudication-v1.json'
            assert result['current_manual_receiver_bindings']['registry_record_count']==80
            assert result['current_manual_receiver_bindings']['native_input_inferred_from_question'] is False
            rows.append({'kind':'full exact original question','commitment_id':row['commitment_id'],'question':q,'status':'PASS','context_rows':1})
        except ValueError as e:
            if not any(part in str(e) for part in ['32','4096','shlex','conflicting-declared-intent','declared-intent-not-visible','balanced']):raise
            rows.append({'kind':'full exact original question','commitment_id':row['commitment_id'],'question':q,'status':'BOUNDED_REQUEST_REJECTED_CONTEXT_EXACT','rejection':str(e),'direct_context_rows':1,'short_request_substituted':False})
        if (n+1)%16==0:print(json.dumps({'full_questions_observed':n+1,'elapsed':time.monotonic()-start}),flush=True)
    assert len(context['rows'])==63
    near=question_context('theory363-question-context-v1.json',context['rows'][0]['question']+' ')
    assert near['rows']==[]
    controls.append({'name':'near exact question does not infer registered context','status':'PASS'})
    # Native planning is operational only: no old positive theorem is recomputed.
    request=json.loads((ROOT/'search-examples/t361-graph-request.json').read_text())
    envelope=live.propose(request,max_steps=1);goal=envelope['translation']['goal']
    stopped=live.run(envelope,goal=goal,reviewer='Theory363 independent runtime reviewer',evidence='zero-budget planning boundary',checker_budget=0)
    assert stopped['checker_calls']==0 and stopped['certificate'] is None and stopped['status']=='budget-stop'
    controls.append({'name':'supplied positive packet binds without mathematical checker at zero budget','status':'PASS','checker_calls':0})
    wrong=deepcopy(goal);wrong['output_type']='IndependentGlobalCycleCast'
    try:live.run(envelope,goal=wrong,reviewer='review',evidence='wrong target guard',checker_budget=1)
    except ValueError as e:assert 'goal differ' in str(e)
    else:raise AssertionError('wrong independently supplied goal accepted')
    controls.append({'name':'supplied independently wrong goal rejected before checker','status':'PASS'})
    for object_id,expected_error in [(bad['id'],'orientations'),(card['id'],'actual fields')]:
        env=live.propose({'interface':request['interface'],'inputs':[object_id]},max_steps=1)
        response=live.run(env,goal=env['translation']['goal'],reviewer='Theory363 independent runtime reviewer',evidence='changed supplied guard, no old theorem replay',checker_budget=1)
        assert response['checker_calls']==1 and response['certificate'] is None
        rejected=[e for e in response['events'] if e.get('result',{}).get('status')=='rejected']
        assert rejected,(object_id,response)
        assert expected_error in json.dumps(rejected),(object_id,rejected)
        controls.append({'name':'boolean orientation or source-card relabeling native guard','object_id':object_id,'status':'PASS','checker_calls':1,'rejection':rejected})
    try:live.native.registry.__class__([{'id':'raw_source_card','type':'SourceCard','value':deepcopy(cards[0])}],extra_raw_types=live.native.registry.raw_types)
    except ValueError as e:controls.append({'name':'raw SourceCard is not a native raw object sort','status':'PASS','rejection':str(e)})
    else:raise AssertionError('raw SourceCard was accepted')
    before=dict(live._pins);snapshot=live._snapshot;statbefore=dict(snapshot.statistics)
    selected=live.source_proposals('Gamma Mellin contour residue', 'mellin-residue-contour',limit=4)
    assert live._strict_source_extension is True and live._snapshot is snapshot
    assert selected['selected_sources_checked_at_issuance'] is True and selected['aliases_are_native_bindings'] is False
    assert any(not (ROOT/p).resolve().is_relative_to(ROOT) for p in before)
    assert dict(live._pins)=={**live._sealed_pins,**live._authorized_source_expansions}
    for p,h in selected['issuance_reference_pins'].items():assert sha(ROOT/p)==h
    live.verify()
    controls.append({'name':'actual safe existing selected scope succeeds with complete external closure and permanently strict full SHA','status':'PASS','scope':'mellin-residue-contour','selected_count':len(selected['portfolio']),'selected_refs':len(selected['issuance_reference_pins']),'new_pin_count':len(set(live._pins)-set(before)),'snapshot_not_resealed':live._snapshot is snapshot})
    if dict(live._pins)!=before:
        try:live.run(envelope,goal=goal,reviewer='review',evidence='old envelope after selected expansion',checker_budget=0)
        except ValueError as e:assert 'envelope pins' in str(e)
        else:raise AssertionError('old envelope survived changed source pins')
        controls.append({'name':'old native envelope exact source-pin equality requires reproposal after expansion','status':'PASS'})
    else:controls.append({'name':'selected safe scope references already lie within complete closure; no fabricated envelope pin change','status':'PASS'})
    # Verify the real current runtime watches native callable identity and fails permanently.
    original=live.native.bind;live.native.bind=lambda *a,**k:None
    try:live.verify()
    except SnapshotRejected as e:assert 'callable identity' in str(e)
    else:raise AssertionError('changed native callable accepted')
    live.native.bind=original
    try:live.verify()
    except SnapshotRejected as e:assert 'complete reinitialization' in str(e)
    else:raise AssertionError('callable repair silently healed failed backend')
    controls.append({'name':'actual native callable replacement poisons runtime and restoring callable cannot heal','status':'PASS'})
    receipt={'schema':'Theory363IndependentActualRuntimeControls-v1','status':'PASS_WITH_RETAINED_BOUNDED_REQUEST_RESULTS','authority':'fresh activated current software/data observations; no mathematical proof replay','automatic_promotions':0,'extension_sha':EXTENSION_SHA,'backend_sha':sha(ROOT/'apoly/theory363_live_search_current.py'),'config':{'path':'search-current.json','sha256':sha(ROOT/'search-current.json')},'initial_snapshot':initial,'controls':controls,'rows':rows,'full_question_count':63,'full_query_successes':sum(r['kind']=='full exact original question' and r['status']=='PASS' for r in rows),'full_query_guard_rejections':sum(r['kind']=='full exact original question' and r['status']!='PASS' for r in rows),'exact_context_direct_successes':63,'external_cards':len(cards),'new_nodes':len(nodes),'new_coordinates':len(coordinates),'positive_native_math_replayed':False,'native_rejection_checker_calls':2,'elapsed_seconds':time.monotonic()-start}
    (BASE/'postactivation-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':receipt['status'],'queries_passed':receipt['full_query_successes'],'query_guard_rejections':receipt['full_query_guard_rejections'],'controls':len(controls),'elapsed':receipt['elapsed_seconds']}),flush=True)
finally:live.close()
