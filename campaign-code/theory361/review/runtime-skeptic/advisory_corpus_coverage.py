"""Explain observed advisory corpus IO through its existing typed guards."""
from hashlib import sha256
import json
import os
from pathlib import Path
import september_intake as intake

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent/'active-v1'
def read(p):return json.loads(p.read_bytes())
def digest(p):return sha256(p.read_bytes()).hexdigest()
def normalized(n):return os.path.relpath((ROOT/n).resolve(),ROOT)
backend=read(OUT/'backend-pin-inventory.json')['combined_backend_pins']
mutables={'search-current.json','search-manual.md','research-frontier-current.json',
          'discovery-frontier/commitments-v1.jsonl','global-relation-complex-roadmap.md'}
opened=set();sql=set();queries=[]
for p in OUT.glob('*.read-trace.json'):
    d=read(p);opened.update(d['paths']);sql.update(d.get('canonical_sqlite_connection_events',[]))
for p in OUT.glob('*.stdout.json'):
    if not p.stat().st_size:continue
    packet=read(p)
    literature=packet.get('result',{}).get('literature_candidates')
    if literature:
        assert literature['composable'] is False and literature['native_checker_calls']==0 and literature['automatic_promotions']==0
        queries.append({'path':str(p.relative_to(ROOT)),'sha256':digest(p),'literature':literature})
assert len(queries)==3,('expected three actual advisory queries',len(queries))
guards={};libraries=[]
def add(n,role,expected=None,owner=None):
    n=normalized(n)
    if n not in opened and n not in sql:return
    actual=digest(ROOT/n)
    if expected is not None:assert actual==expected,('advisory guard raw mismatch',n)
    row=guards.setdefault(n,{'path':n,'observed_raw_sha256':actual,'guards':[]})
    row['guards'].append({'kind':role,'expected_raw_sha256':expected,'owner':owner})
for library in ('literature/september-2026','literature/october-2026-high-value'):
    directory=ROOT/library
    # These are guard reconstruction reads, not another query or constructor.
    census,assignments=intake.load_assignments(directory)
    manifests=intake.load_shard_manifests(directory)
    observed_indices=[]
    for q in queries:
        current=next(x for x in q['literature']['libraries'] if x['library']==library)
        assert current['mechanisms']['native_checker_calls']==0 and current['mechanisms']['automatic_promotions']==0
        metadata=current['mechanisms']['index']
        intake._check_index_metadata(metadata,manifests,census,directory)
        observed_indices.append(metadata)
    assert all(x==observed_indices[0] for x in observed_indices)
    metadata=observed_indices[0]
    add(library+'/assignments-manifest.json','index metadata exact assignment-manifest raw SHA',metadata['assignments_manifest_sha256'],queries[0]['path'])
    for ref in [census['inventory'],*census['assignments']]:
        add(ref['path'],'exact raw declared inventory/assignment digest',ref['sha256'],library+'/assignments-manifest.json')
    correction=census.get('inventory_corrections')
    if correction:add(correction['path'],'exact raw declared inventory correction digest',correction['sha256'],library+'/assignments-manifest.json')
    for p in sorted((directory/'validated').glob('*.json')):
        manifest=read(p)
        add(str(p),'complete validated manifest collection semantic digest',None,
            {'library':library,'expected_collection_digest':metadata['shard_manifest_digest']})
        for ref in manifest['shards']:
            add(ref['path'],'exact raw validated source reading/mechanism shard digest',ref['sha256'],str(p.relative_to(ROOT)))
    for assignment in assignments.values():
        for source in assignment['sources']:
            for ref in source['source_files']:
                add(ref['path'],'issued physical source exact frozen assignment raw digest',ref.get('raw_sha256',ref['sha256']),assignment['assignment_id'])
    db=directory/'search.sqlite'
    # Earlier Python-open traces precede the added sqlite.connect audit hook.
    # Returned real query index metadata and pinned card_query code also identify
    # this explicit read-only database; no full raw database freeze is claimed.
    sql.add(str(db.relative_to(ROOT)))
    libraries.append({'library':library,'index_metadata':metadata,
        'read_only_derived_index':{'path':str(db.relative_to(ROOT)),'observed_raw_sha256':digest(db),
            'guard':'actual returned index metadata validates full manifest semantic digest/inventory/assignment/code pins; derived index is not a root theorem or native input'},
        'issued_card_source_pins_rechecked':True,'native_checker_calls':0,'composable':False})
outside=opened-set(backend)-mutables
operator_inputs=[]
state_name='campaign-code/theory358/search/cli-state-pinned-v2.json'
state=read(ROOT/state_name)
intake_state=read(OUT/'documented-mechanisms.stdout.json')['result']
assert all(intake_state['state'][k]==v for k,v in state.items())
assert intake_state['authority']=='advisory, proposal-only' and intake_state['automatic_promotions']==0
assert all(report['spent'].get('finite_checker_calls',report['spent'].get('exact_checker_calls',0))==0 for report in intake_state['reports'])
operator_inputs.append({'path':state_name,'observed_raw_sha256':digest(ROOT/state_name),
    'role':'explicit caller --state operand; validated by unchanged mechanism state validator; returned supplied state retained',
    'authority':'advisory proposal-only','native_checker_calls':0,'root_backend_immutable_pin_claimed':False})
operator_names={r['path'] for r in operator_inputs}
uncovered=sorted(outside-set(guards)-operator_names)
assert not uncovered,('observed corpus files without reconstructed typed guard',uncovered)
target=OUT/'advisory-corpus-coverage-v1.json';assert not target.exists()
packet={'schema':'Theory361ObservedAdvisoryCorpusCoverage-v1','authority':'bounded inherited advisory guard reconstruction; no promotion or receiver execution',
    'automatic_promotions':0,'observed_canonical_python_opens':len(opened),'backend_guarded_opens':len(opened&set(backend)),
    'operator_mutable_selection_opens':sorted(opened&mutables),'advisory_corpus_python_opens':len(outside-operator_names),
    'explicit_operator_state_inputs':operator_inputs,
    'uncovered_observed_opens':uncovered,'actual_query_outputs':[{'path':q['path'],'sha256':q['sha256']} for q in queries],
    'advisory_guards':[guards[k] for k in sorted(guards)],'libraries':libraries,
    'canonical_sqlite_events_observed':sorted(sql),'bounds':[
        'Core/eager source pins belong to strict combined backend._pins; live advisory corpus dependencies use the inherited intake guards.',
        'Validated manifest collection and derived SQLite index metadata have semantic guards, not a new Theory361 raw database freeze.',
        'Recorded raw hashes reproduce this observed advisory query environment; they do not admit source claims or supply native inputs.',
        'SQLite connection events were added after earlier traces; successful returned metadata also identifies the two explicit read-only indices.',
        'All three actual query outputs report zero native calls and a noncomposable advisory literature route.']}
target.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps({'receipt':str(target.relative_to(ROOT)),'sha256':digest(target),'backend_guarded_opens':packet['backend_guarded_opens'],
    'advisory_opens':len(outside),'uncovered':uncovered},sort_keys=True))
