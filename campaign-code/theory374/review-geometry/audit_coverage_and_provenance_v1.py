"""Fresh lossless coverage/provenance audit, separate from mathematical admission."""
from pathlib import Path
import json,gzip,hashlib,datetime
OUT=Path(__file__).resolve().parent;GEO=OUT.parent/'geometry'
def read(p):
    b=Path(p).read_bytes();return json.loads(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b)
def sha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def pin(p):
    b=Path(p).read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def checked_pin(p):
    actual=pin(p['path']);assert actual['sha256']==p['sha256'] and actual['bytes']==p['bytes']

seal=read(GEO/'seal-v2.json')
for p in seal['files']:checked_pin(p)
prior=read(GEO/'seal-v1.json')
assert all(p in seal['files'] for p in prior['files'])
inp=read(GEO/'compact-input-v1.json.gz')
facets=read(GEO/'172-authored-facet-receiver-tests-v1.json')['facets']
bind=read(GEO/'517-complete-literal-binding-passes-v1.json.gz')['bindings']
parents=read(GEO/'16-primary-parent-passes-v1.json')['parents']
actions=read(GEO/'12-complete-literal-action-passes-v1.json')['source_actions']
assert len(bind)==len(inp['incidences'])==517
assert len(facets)==len({b['facet_id'] for b in inp['incidences']})==172
assert len(parents)==len(inp['questions'])==16 and len(actions)==12
fmap={r['facet_id']:r for r in facets}
for n,(b,r) in enumerate(zip(inp['incidences'],bind)):
    assert r['binding_index']==n and (r['commitment_id'],r['facet_id'])==(b['commitment_id'],b['facet_id'])
    assert r['literal_binding_ref']['canonical_sha256']==sha(b)
    assert r['full_literal_original_operative_ref']['canonical_sha256']==sha(b['original_operative_row'])
    assert r['full_literal_current_context_ref']['canonical_sha256']==sha(b['current_context'])
    assert r['literal_original_guards']==b['original_operative_row'].get('guards')
    assert r['literal_current_guards']==b['current_context'].get('literal_registered_guards')
    assert r['literal_current_remaining_operand']==b['current_context'].get('current_remaining_operand')
    assert r['parent_original_completion_test']==b['current_context'].get('original_parent_completion_test')
    assert r['all_literal_history_context_refs']==b['all_context_refs']
    assert r['original_operative_reconstruction_chain']==b['original_operative_reconstruction_chain']
    assert r['authored_new_receiver_test']==fmap[b['facet_id']]['authored_new_receiver_test']
    assert not r['full_parent_closed'] and r['automatic_promotions']==r['nativeports']==0 and r['all_gates_open']==15
for r,q in zip(parents,inp['questions']):
    assert r['full_literal_parent_question']==q and r['commitment_id']==q['commitment_id']
    assert r['all_original_completion_tests_pending'] and not r['full_parent_closed']
assert [r['inventory_ordinal'] for r in actions]==[0,1,2,9,10,11,31,35,36,37,41,42]
for r in actions:
    assert r['original_guard_variants_unchanged'] and r['original_missing_producers_pending']
    assert r['automatic_promotions']==r['nativeports']==0
    assert r['original_primary_source_cards'] and r['original_source_primary_reads']
    assert len(r['individually_authored_new_source_receiver_pass'])>100

cache={};spanchecks=[]
for name in ['before-constructor-primary-source-reads-v1.json.gz','after-feedback-primary-source-reads-v1.json.gz']:
    obj=read(GEO/name);assert not obj['missing'];count=0
    for r in obj['reads']:
        source=r['source'];p=Path(source['path']);enc=r.get('encoding','utf-8')
        enc={'latin1lossless':'latin1','utf8':'utf-8','utf8lossless':'utf-8'}.get(enc,enc)
        cachekey=(str(p),enc)
        if cachekey not in cache:
            checked_pin(source);raw=p.read_bytes();cache[cachekey]=raw.decode(enc,errors='replace').splitlines()
        lo,hi=r['start_line'],r['end_line']
        assert cache[cachekey][lo-1:hi]==r['literal_lines']
        assert all(u.get('expected_sha256',source['sha256'])==source['sha256'] for u in r['uses'])
        count+=1
    spanchecks.append({'packet':name,'all_literal_primary_spans_verified_against_pinned_source':count})
result={'schema':'Theory374GeometryFreshCoverageAndProvenanceReview-v1','time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'status':'PASS-LOSSLESS-CONTROLS-WITH-MANUAL-GUARD-REVIEW',
        'final_geometry_seal':pin(GEO/'seal-v2.json'),'all_final_file_pins_verified':len(seal['files']),
        'all_prior55_pins_preserved':True,'bindings':517,'facets':172,'parents':16,'actions':12,
        'all_original_and_current_guard_fields_compared':True,'all_history_refs_compared':True,
        'history_context_occurrences':sum(len(b['all_context_refs']) for b in inp['incidences']),
        'primary_source_read_spans':spanchecks,'unique_source_files_checked':len({p for p,e in cache}),
        'manual_review':'All172 authored tests, all16 parent passes and all12 action passes were inspected. Every pass names a changed local result/hostile or exact missing producer; machine coverage does not certify that any broader receiver map exists.',
        'operative_qualification_required':['Use ef40bbad6f61bcc8d816ac22f93d6c10890672f4 as the clean373 checkpoint; d375d919 is the opening374 freeze.',
           'Facet77 scalar-rational support descent is supplied; physical Betti marking/CH3/standing-target descent remains open.',
           'Facet145: coefficients5/9 are metric coefficients; volume densities at x=1 are sqrt5/3.'],
        'all_broader_parents_closed':False,'automatic_promotions':0,'native_ports':0,
        'authority':'File/coverage/source transcription integrity plus manual advisory guard review; no atlas or grammar admission'}
(OUT/'coverage-and-source-provenance-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','bindings':517,'spans':[r['all_literal_primary_spans_verified_against_pinned_source'] for r in spanchecks],'source_files':len(cache)}))
