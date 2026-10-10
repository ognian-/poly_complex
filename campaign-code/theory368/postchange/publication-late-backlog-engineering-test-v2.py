"""Bounded synthetic plan controls plus actual-root in-memory continuity audit.

Synthetic closed owners/full293 are invented routing fixtures, not evidence.
No Source/backend/index import, atlas materialization, global or Git writes.
"""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
import sys

sys.dont_write_bytecode=True
OWN=Path(__file__).resolve().parent
ROOT=OWN.parents[2]
def load(name,path):
    s=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
M=load('late_question_data_only',OWN/'publication-late-backlog-extension-v2.py')
S=load('supplement_question_data_only',OWN/'publication-supplement-extension-v4.py')
def actual_pin(path):
    raw=(ROOT/path).read_bytes(); return M.pin(path,raw)
def read_actual(path): return (ROOT/path).read_bytes()
dp=actual_pin('campaign-code/theory368/postchange/root-late-discovery-backlog-descriptor-v2.json')
ap=actual_pin('campaign-code/theory368/postchange/root-late-discovery-question-admission-v2.json')
descriptor=json.loads(read_actual(dp['path'])); admission=json.loads(read_actual(ap['path']))
checks=[]
M.validate_admission(descriptor,dp,admission,ap,read_actual)
checks.append('Actual root three-question/16-binding descriptor and ASCII/UTF8 digests, exact original parent/context pins verified')

def fixture():
    store={}
    def save(path,obj): store[path]=M.data(obj); return M.pin(path,store[path])
    context=json.loads((OWN/'publication-draft-publisher-question-context-v2.json').read_bytes())
    context['counts']=dict(parents=63,inherited_operative_contexts=804,new_facet_parent_bindings=215,
                           new_facets=46,total_contexts=1019)
    context['source_reopening_questions']=[{'id':'SYNTHETIC-supplement-'+str(i)} for i in range(4)]
    context['automatic_promotions']=0
    target={c:[{'id':'SYNTHETIC-'+c+'-'+str(i)} for i in range(M.OLD_COUNTS[c])] for c in M.COLS}
    target['nodes']=[{'id':'t368-question-'+r['commitment_id']} for r in context['rows']]+target['nodes'][63:]
    target.update(new_counts=deepcopy(M.OLD_COUNTS),global_frontiers=[],
                  phase_grouped_work_records=dict(first=41872,last=41896,count=25,records=[{'work':i} for i in range(41872,41897)]))
    out={M.CONTEXT:M.data(context),M.FINAL:M.data(dict(target_semantic_digest=M.digest(target),
         collections={c:dict(target_length=len(target[c])) for c in M.COLS})),
         'theory368-question-context-v1-primary.json':b'SYNTHETIC immutable primary context\n',
         'theory368-external-sourcecards-v1.json':M.data(dict(cards=[{'id':'SYNTHETIC-card-'+str(i)} for i in range(38)])),
         'theory368-mechanism-contracts-v1.json':b'SYNTHETIC unchanged76\n',
         'atlas-deltas/theory368/grammar-manifest.json':b'SYNTHETIC unchanged44\n',
         'theory368-coordinate-delta.json':b'SYNTHETIC unchanged20\n'}
    out[M.PUBLICATION]=M.data(dict(total_scoped_scientific_records=48,source_cards=38,written_contracts=76,
        total_question_nodes=67,grammar_added=44,coordinates_added=20,work_addresses=25,
        final_atlas=M.pin(M.FINAL,out[M.FINAL]),question_context=M.pin(M.CONTEXT,out[M.CONTEXT]),
        new_counts=deepcopy(M.OLD_COUNTS),automatic_promotions=0))
    for c in M.COLS: out['atlas-deltas/theory368/atlas/source-reopening-'+c+'-v1.jsonl']=b'SYNTHETIC unchanged existing delta\n'
    while len(out)<78: out['SYNTHETIC/unchanged-output-'+str(len(out))]=b'SYNTHETIC unchanged output\n'
    portfolio=save('SYNTHETIC/portfolio.json',{'invented_engineering_fixture':True})
    freeze=save('SYNTHETIC/freeze.json',{'invented_engineering_fixture':True})
    full=save('SYNTHETIC/full293.json',dict(status='PASS',request_count=293,expected_request_count=293,
        all_actual_owners_closed=True,all_frozen_requests_executed_with_complete_branch_capture=True,
        automatic_promotions=0,native_constructor_calls=0,actual_backend='theory368_batch_planned_live_search',
        pending_request_ids=[],unexpected_error_branches=[],requests=[{'request_id':'SYNTHETIC-'+str(i)} for i in range(293)],
        portfolio=portfolio,freeze=freeze,invented_engineering_fixture=True))
    closed=dict(schema='Theory368RootClosedSourceOwners-v1',attested_by='root',active_source_owner_count=0,
        expected_source_owner_ids=['SYNTHETIC-owner'],closed_source_owner_ids=['SYNTHETIC-owner'],
        all_expected_owners_closed=True,full_source293=full,invented_engineering_fixture=True)
    cp=save('SYNTHETIC/closed.json',closed)
    seal=dict(schema='Theory368RootLateBacklogExecutionSeal-v1',attested_by='root',automatic_promotions=0,
        descriptor=dp,admission=ap,closed_owners_receipt=cp,full_source293=full,
        publication_plan_authorized=True,actual_global_publication=False,invented_engineering_fixture=True)
    sp=save('SYNTHETIC/seal.json',seal)
    report=dict(authoritative_publication=False,global_writes=0,science=44,questions=63,written_contracts=76)
    def reader(path): return store[path] if path in store else read_actual(path)
    return store,out,report,{'atlas':M.FINAL},target,closed,cp,seal,sp,reader

def run(f, installed=False):
    store,out,report,current,target,closed,cp,seal,sp,reader=f
    return M.extend_unpublished_late_plan(out,report,current,target,descriptor,dp,admission,ap,
        closed,cp,seal,sp,reader,lambda p:installed and p==M.FINAL)

f=fixture(); before=deepcopy(f[1:9]); out,report,current,target=run(f)
assert f[1:9]==before
assert len(out)==92 and report['planned_outputs']==92
assert report['contexts']==1035 and report['total_question_nodes']==70
assert target['new_counts']==dict(nodes=139,edges=292,higher_cells=0,proof_routes=118,residual_signatures=118)
assert out[M.HISTORY]==f[1][M.FINAL] and out[M.HISTORY_CONTEXT]==f[1][M.CONTEXT]
old_pub=json.loads(f[1][M.PUBLICATION]); historical=json.loads(out[M.HISTORY_PUBLICATION])
assert historical['final_atlas']['path']==M.HISTORY and historical['final_atlas']['sha256']==old_pub['final_atlas']['sha256']
assert historical['question_context']['path']==M.HISTORY_CONTEXT
assert out[M.ORIGINAL_PUBLICATION]==f[1][M.PUBLICATION]
assert len(report['history_named_pin_rewrites'])==2
assert all(out[p]==raw for p,raw in f[1].items() if p not in {M.FINAL,M.CONTEXT,M.PUBLICATION})
manifest=json.loads(out[M.FINAL])
for c in M.COLS:
    assert target[c][:len(f[4][c])]==f[4][c]
    d=manifest['deltas'][c]; rows=[json.loads(r) for r in out[d['path']].splitlines()]
    assert [r['ordinal'] for r in rows]==list(range(len(f[4][c]),len(target[c])))
    assert d['file_sha256']==sha256(out[d['path']]).hexdigest()
    assert manifest['collections'][c]['target_collection_digest']==M.digest(target[c])
ctx=json.loads(out[M.CONTEXT])
assert len(M.late_question_context(ctx,descriptor['questions'][0]['id'])['questions'])==1
assert M.late_question_context(ctx,'SYNTHETIC unmatched')['questions']==[]
checks.append('Synthetic92-output combined-plan extension: three-manifest history, named publication rebase, all old bytes, conventional deltas/ordinals/digests and139/292/118/1035/70 counts')

def reject(label, change=None, installed=False):
    f=fixture()
    if change: change(f)
    #Rebind changed synthetic fixtures so the precise predicate is tested.
    f[0][f[6]['path']]=M.data(f[5]); f[6].update(M.pin(f[6]['path'],f[0][f[6]['path']]))
    f[7]['closed_owners_receipt']=deepcopy(f[6])
    f[0][f[8]['path']]=M.data(f[7]); f[8].update(M.pin(f[8]['path'],f[0][f[8]['path']]))
    try: run(f,installed)
    except ValueError: checks.append('Rejected synthetic control: '+label)
    else: raise AssertionError('Forbidden plan accepted: '+label)

reject('already installed canonical manifest',installed=True)
reject('non-root execution seal',lambda f:f[7].update(attested_by='other'))
reject('unauthorized execution seal',lambda f:f[7].update(publication_plan_authorized=False))
reject('active Source owner',lambda f:f[5].update(active_source_owner_count=1))
reject('unaccounted Source owner',lambda f:f[5].update(closed_source_owner_ids=[]))
reject('incoming immutable canonical context SHA outside named publication field',lambda f:f[1].update({
    'SYNTHETIC/unchanged-output-77':M.data(dict(evidence=M.pin(M.CONTEXT,f[1][M.CONTEXT])))}))
reject('conventional incoming canonical parent_manifest SHA',lambda f:f[1].update({
    'SYNTHETIC/unchanged-output-77':M.data(dict(parent_manifest=M.FINAL,parent_manifest_sha256=M.pin(M.FINAL,f[1][M.FINAL])['sha256']))}))
reject('conventional incoming canonical file_sha256',lambda f:f[1].update({
    'SYNTHETIC/unchanged-output-77':M.data(dict(path=M.CONTEXT,file_sha256=M.pin(M.CONTEXT,f[1][M.CONTEXT])['sha256']))}))
reject('wrong combined78 inventory',lambda f:f[1].pop('SYNTHETIC/unchanged-output-77'))
reject('mutated input target',lambda f:f[4]['nodes'].append({'id':'SYNTHETIC wrong target'}))

#Read-only actual31MB root successor, all existing ancestry retained in memory.
sys.path.insert(0,str(ROOT/'campaign-code/theory368/scope-design'))
prepare=load('actual_generic_full_inventory',ROOT/'campaign-code/theory368/scope-design/prepare_scope_v1.py')
recipe=load('actual_root_lossless_recipe',ROOT/'campaign-code/theory368/scope-design/successor_recipe_v1.py')
recipe_path='campaign-code/theory368/postchange/continuity-draft-lossless-recipe-v3.json'
base=recipe.materialize(json.loads(read_actual(recipe_path)))
primary_inv=prepare.full_inventory(base)
sdpath='campaign-code/theory368/postchange/root-supplement-descriptor-v5.json'
suppdesc=json.loads(read_actual(sdpath)); smpin=actual_pin('campaign-code/theory368/postchange/root-supplement-mathematical-review-v1.json')
supp=dict(schema='Theory368RootSourceReopeningSupplement-v2',adjudicated_by='root',automatic_promotions=0,
          root_review=smpin,questions=deepcopy(suppdesc['questions']),isolated_engineering_projection=True)
combined_scope=S.extend_successor_questions(base,supp,actual_pin(sdpath))
ci=prepare.full_inventory(combined_scope)
extended=M.extend_successor_questions(combined_scope,descriptor,dp,admission,ap,read_actual)
ei=prepare.full_inventory(extended)
expected={(q['id'],b['commitment_id']) for q in descriptor['questions'] for b in q['parent_bindings']}
oldpairs={(fid,cid) for fid,f in ci[2].items() for cid in f['parents']}
newpairs={(fid,cid) for fid,f in ei[2].items() for cid in f['parents']}
assert len(ci[0])==len(ei[0])==63 and len(ci[2])==225 and len(ei[2])==228
assert len(oldpairs)==1019 and len(newpairs)==1035 and newpairs==oldpairs|expected
original_variants={(fid,v['canonical_sha256']) for fid,f in primary_inv[1].items() for v in f['variants']}
final_variants={(fid,v['canonical_sha256']) for fid,f in ei[1].items() for v in f['variants']}
assert original_variants<=final_variants
opening=json.loads(read_actual('planning/after-theory367/scope-v1.json'))
opening_inv=prepare.full_inventory(opening)
opening_variants={(fid,v['canonical_sha256']) for fid,f in opening_inv[1].items() for v in f['variants']}
assert len(opening_variants)==1508 and opening_variants<=final_variants
checks.append('Actual pure generic full_inventory on root lossless successor plus actual admitted4+3 questions:63 parents,225 to228 facets,1019 to1035 incidences; original1508 historical variants preserved')
for p,old in zip(extended['questions'],combined_scope['questions']):
    assert p['question']==old['question'] and p['completion_test']==old['completion_test']
    assert p['current_facet_receiver_interpretations'][:len(old['current_facet_receiver_interpretations'])]==old['current_facet_receiver_interpretations']
    for row in p.get('late_discovery_facets_from_theory368',[]): assert set(row['guards'])==M.GUARDS
try: M.extend_successor_questions(extended,descriptor,dp,admission,ap,read_actual)
except ValueError: checks.append('Rejected repeated successor extension; exact old prefixes/questions/completion tests/nine guards retained')
else: raise AssertionError('Repeated successor accepted')

result=dict(schema='Theory368LateBacklogEngineeringReceipt-v2',status='PASS-synthetic-plan-and-actual-root-continuity-projection-only',
    expected=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-expected-v2.json'),
    helper=actual_pin('campaign-code/theory368/postchange/publication-late-backlog-extension-v2.py'),
    engineering_test=actual_pin(str(Path(__file__).relative_to(ROOT))),descriptor=dp,root_admission=ap,
    actual_generic_inventory=actual_pin('campaign-code/theory368/scope-design/prepare_scope_v1.py'),
    actual_root_successor_recipe=actual_pin(recipe_path),checks=checks,check_groups=len(checks),
    synthetic_planned_outputs=92,synthetic_new_counts=target['new_counts'],contexts=1035,current_facets=228,
    original_historical_variants_preserved=1508,late_pending_questions=3,late_exact_parent_bindings=16,
    no_new_science_or_source_cards_or_contracts=True,new_native_ports=0,automatic_promotions=0,
    actual_Source_owner_instances=0,actual_source_queries=0,actual_global_publication=False,
    actual_atlas_materialization=False,actual_successor_freeze=False,actual_closed_owner_receipt_supplied=False,
    synthetic_closed_owner_receipt_not_evidence=True,
    root_actual_execution_seal_and_complete_closed_full293_pending=True,
    original_uninstalled_publication_bytes_preserved_as_documentary_only=True)
dest=OWN/'publication-late-backlog-engineering-receipt-v2.json'
with dest.open('xb') as stream: stream.write(M.data(result))
print(json.dumps(dict(status=result['status'],receipt=actual_pin(str(dest.relative_to(ROOT))),check_groups=len(checks),contexts=1035)))
