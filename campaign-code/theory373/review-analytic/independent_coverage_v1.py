"""Lossless delivery/source-extent audit, independent of the producer seal code."""
import collections,gzip,hashlib,json,re,runpy,sqlite3,time
from pathlib import Path
ROOT=Path.cwd();O=ROOT/'campaign-code/theory373/review-analytic';A=ROOT/'campaign-code/theory373/analytic';started=time.perf_counter()
def read(p):
    p=Path(p);return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else open(p))
def canonical(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(path):
    path=Path(path);b=path.read_bytes();return {'path':str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def checkpin(p):
    actual=pin(ROOT/p['path']);assert actual['sha256']==p['sha256'] and actual['bytes']==p['bytes'];return actual
manifest=read(A/'manifest-v1.json')
for p in manifest['files']:checkpin(p)
snapshot={p['path']:p for p in manifest['files']}
advisory=read(A/'advisory-v1.json');checkpin(advisory['manifest'])
original=read(A/'full-assignment-resolved-v1.json.gz')
# Explicit audit: reconstruct from the reviewed pinned reader without mutations.
reader=runpy.run_path(str(ROOT/'campaign-code/theory373/continuity-prep/read_inventory_v1.py'))
independent_payload=reader['lane_payload']('analytic')
assert canonical(original)==canonical(independent_payload)
receivers=read(A/'receiver-passes-v1.json.gz')['receivers'];facets=read(A/'facet-passes-v1.json.gz')['facets']
after=read(A/'afterfeedback-search-v1.json.gz');aftermap={(q['kind'],q['address']):q for q in after['queries']}
before=read(A/'questions-proposals-frozen-v1.json.gz');beforemap={(q['kind'],q['address']):q for q in before['queries']}
assert len(original['incidences'])==len(receivers)==596
contexts=0
for i,(actual,old) in enumerate(zip(receivers,original['incidences'])):
    b=old['original_operative_row'];contexts+=len(old['complete_context_occurrences'])
    assert actual['lane_ordinal']==i
    assert actual['binding']=={k:b[k] for k in ('commitment_id','facet_id')}
    for dst,src in [('full_original_literal_guards','guards'),('full_original_remaining_operand','remaining_operand'),('full_original_prior_receiver','prior_receiver')]:assert actual[dst]==b[src]
    assert actual['all_context_refs']==old['all_context_refs']
    assert actual['full_assignment_ref']['canonical_sha256']==hashlib.sha256(canonical(old)).hexdigest()
    assert actual['full_current_context_ref']['canonical_sha256']==hashlib.sha256(canonical(old['current_context'])).hexdigest()
    assert actual['literal_guard_tests'] and actual['new_receiver_probe'] and actual['parent_specific_remaining_comparison']
    assert not actual['semantic_original_execution'] and not actual['broader_parent_closed']
    aq=aftermap['binding',str(i)];bq=beforemap['binding',str(i)]
    assert aq['binding']==actual['binding']
    assert aq['changed_input']==actual['new_receiver_probe']
    assert aq['exact_missing_comparison']==actual['literal_receiver_scope_and_missing_adapter']
    expected_sources=sum(len(lib['matches']) for lib in aq['source_libraries'])
    assert len(actual['selected_source_guard_tests'])==expected_sources
    for source in actual['selected_source_guard_tests']:assert not source['source_theorem_imported'] and not source['source_theorem_independently_certified']
assert len({(r['binding']['commitment_id'],r['binding']['facet_id']) for r in receivers})==596
assert sum(len(f['literal_binding_indices']) for f in facets)==596 and len(facets)==186 and contexts==1550
for f in facets:
    assert all(receivers[i]['binding']['facet_id']==f['facet_id'] for i in f['literal_binding_indices'])
    assert not f['original_comparisons_closed']
parents=read(A/'parent-passes-v1.json')['parents'];sources=read(A/'source-passes-v1.json')['source_passes'];primary=read(A/'source-actions-primary-extracts-v1.json')
assert len(parents)==17 and len(sources)==len(primary)==12
for i,s in enumerate(sources):
    assert s['full_literal_action']==original['source_actions'][i]
    assert s['new_actual_source_receiver_probe'] and s['exact_missing_original_adapter']
    assert not s['actual_original_receiver_completed'] and not s['source_theorem_imported']
    assert ('source-action',str(i)) in beforemap and ('source-action',str(i)) in aftermap
source_ranges=0;unique_ranges=set();sourcepins={}
for row in primary:
    for r in row['literal_primary_ranges']:
        anchor=r['anchor'];p=(ROOT/anchor['path']).resolve();b=p.read_bytes()
        assert hashlib.sha256(b).hexdigest()==anchor['sha256'] and len(b)==r['source_file_bytes']
        assert '\n'.join(b.decode().splitlines()[anchor['start_line']-1:anchor['end_line']])==r['literal_text']
        unique_ranges.add((str(p),anchor['start_line'],anchor['end_line']));sourcepins[str(p)]=pin(p);source_ranges+=1
assert source_ranges==27

# All physical rows: retain every variant, including duplicate mechanism IDs.
stored=read(A/'physical-source-variants-v1.json.gz');physical={};pools=collections.defaultdict(list);filepins=[]
for file in sorted((ROOT/'literature').glob('*/mechanisms/*.jsonl')):
    filepins.append(pin(file));library=file.relative_to(ROOT).parts[1]
    for line,text in enumerate(file.read_text().splitlines(),1):
        if not text.strip():continue
        d=json.loads(text);key=f'{file.relative_to(ROOT)}:{line}'
        physical[key]={'physical_variant':key,'path':str(file.relative_to(ROOT)),'line':line,'canonical_sha256':hashlib.sha256(canonical(d)).hexdigest(),'mechanism_id':d.get('mechanism_id'),'source_id':d.get('source_id'),'full_record_preserved_at_physical_source':True}
        pools[library].append((key,set(re.findall('[a-z0-9]{3,}',json.dumps(d,ensure_ascii=False).casefold())),d))
assert len(physical)==19117 and len(pools['september-2026'])==17638 and len(pools['october-2026-high-value'])==1479
assert stored['pins']==filepins
assert {r['physical_variant']:r for r in stored['variants']}==physical
stop=set('actual original source full current with from into that this question receiver remaining pending complete construct supply scoped theory facet using after before already target mathematical native producer record metadata authority automatic promotions evidence guards'.split())
eligible_orders=0;display_rows=0
for query in before['queries']:
    terms=set(re.findall('[a-z0-9]{3,}',query['question'].casefold()))-stop
    for library in query['source_libraries']:
        pool=pools[library['library']]
        expected=sorted(((len(terms&words),key) for key,words,_ in pool if terms&words),key=lambda r:(-r[0],r[1]))
        actual=[(r['score'],r['physical_variant']) for r in library['full_eligible_order']]
        assert expected==actual and library['eligible_count']==len(expected) and library['physical_pool_count']==len(pool)
        assert [(r['score'],r['variant']['physical_variant']) for r in library['display']]==expected[:3]
        for r in library['display']:
            assert r['variant']==physical[r['variant']['physical_variant']]
            assert hashlib.sha256(canonical(r['full_record'])).hexdigest()==r['variant']['canonical_sha256']
        eligible_orders+=1;display_rows+=len(library['display'])
indexed={}
for name in pools:
    conn=sqlite3.connect((ROOT/'literature'/name/'search.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True)
    indexed[name]=conn.execute('select count(*) from cards').fetchone()[0];conn.close()
assert indexed['september-2026']==16639 and indexed['october-2026-high-value']==1479
assert len(before['queries'])==629 and len(after['queries'])==635
assert collections.Counter(q['kind'] for q in before['queries'])=={'binding':596,'parent':17,'source-action':12,'surprise':4}
assert collections.Counter(q['kind'] for q in after['queries'])=={'binding':596,'parent':17,'source-action':12,'surprise':10}
records=read(A/'candidate-records-v1.json')['records']
assert len(records)==14 and sum(r['record_kind']=='scoped-result' for r in records)==7
assert all(not r['full_parent_closed'] and r['automatic_promotions']==0 and r['native_ports']==0 and not r['formal_verification_claimed'] for r in records)
out={'schema':'Theory373IndependentAnalyticCoverage-v1','status':'PASS','sealed_file_hashes_verified':len(manifest['files']),'delivery_snapshot':snapshot,'literal_bindings':596,'facets':186,'parents':17,'historical_context_occurrences':contexts,'literal_source_actions':12,'literal_source_ranges':source_ranges,'distinct_source_ranges':len(unique_ranges),'source_pins':list(sourcepins.values()),'physical_mechanism_rows':19117,'physical_by_library':{k:len(v) for k,v in pools.items()},'actual_indexed_by_library':indexed,'complete_eligible_orders_verified_before_display_caps':eligible_orders,'display_rows_verified':display_rows,'prospective_queries':629,'afterfeedback_queries':635,'all_bindings_fresh_guard_and_source_queries':True,'scope_qualification':'Lossless references and fresh receiver-family/source guard passes; not 596 independent constructions, independent source theorem proofs or original receiver executions. Keyword eligibility is heuristic exposure, not complete mathematical relevance. September 17638 physical rows differ from the actual 16639 indexed quotient.','automatic_promotions':0,'native_interface_change_claimed':False,'elapsed_seconds':time.perf_counter()-started}
raw=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();(O/'independent-coverage-v1.json').write_bytes(raw)
print(json.dumps({k:v for k,v in out.items() if k not in ['delivery_snapshot','source_pins','scope_qualification']}))
