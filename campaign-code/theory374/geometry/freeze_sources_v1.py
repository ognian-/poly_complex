"""Fresh physical literature exposure of each literal receiver, before construction.

The complete compact inventory is a lossless reference payload, not an execution
receipt.  This script records actual source query orders and reads source spans.
It does not run a constructor or promote a theorem.
"""
import datetime, gzip, hashlib, json, pathlib, re

P = pathlib.Path(__file__).parent
def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
def digest(x): return hashlib.sha256(canonical(x)).hexdigest()
def pin(path):
    p = pathlib.Path(path); b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def write(name, x, compressed=False):
    p = P/name
    assert not p.exists(), p
    b = canonical(x)
    p.write_bytes(gzip.compress(b, mtime=0) if compressed else b+b'\n')
    return pin(p)
def terms(x): return set(re.findall(r'[a-z0-9][a-z0-9]{2,}', x.lower()))

A = json.loads(gzip.decompress((P/'compact-input-v1.json.gz').read_bytes()))
actions = json.loads((P/'source-actions-v1.json').read_bytes())['source_actions']
queries = []
for i, b in enumerate(A['incidences']):
    c, o = b['current_context'], b['original_operative_row']
    queries.append(dict(id=f'binding-{i}', binding_index=i,
        parent=b['commitment_id'], facet_id=b['facet_id'],
        question=c.get('current_remaining_operand', c),
        original_question=o, guards=c.get('literal_registered_guards', o.get('guards')),
        current_context_ref=dict(manifest=pin(P/'compact-input-v1.json.gz'), json_pointer=f'/incidences/{i}/current_context', canonical_sha256=digest(c)),
        all_context_refs=b['all_context_refs'], literal_binding_sha256=digest(b)))
for a in actions:
    queries.append(dict(id=f'action-{a["inventory_ordinal"]}', source_action_ordinal=a['inventory_ordinal'],
        parent=a['commitment_id'], question=a['literal_action'], literal_action_ref=a['full_action_ref']))
queries.extend([
    dict(id='CM15-common-finite-input', question='Exact common sublattice for both integral Q(zeta15) Hermitian isometries inverse denominators5 and155; finite Schwartz tensor product decomposition on common principal SU(2,1) surface, additive character and Weil lift; rational H1 images and nonzero ordered period separately.'),
    dict(id='GF4-all-terminal-continuation', question='All64 cubic and256 quartic actual Witt GF4 branches orders7 and9; complete nine-coordinate Grassmann chart digits general Eisenstein carry and exact ideal membership to new orders.'),
    dict(id='historical-common-level-separator', question='A lattice characteristic finite Schwartz function has an open substitution stabilizer; actual nonsplit Weil action includes Fourier transforms and lift scalars. Integral principal-level inclusion for commensurable lattices does not determine holomorphic theta one-form source images.'),
])
qpin=write('questions-before-constructor-v1.json.gz',dict(schema='Theory374GeometryLiteralQuestionFreeze-v1', time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    baseline_commit='d375d919d909dba77ee36bda5bcfedb1f11d746a', blind_seal=pin('campaign-code/theory374/blind/seal-v1.json'),
    compact_inventory=pin(P/'compact-input-v1.json.gz'), queries=queries, constructors_selected=False, automatic_promotions=0),True)
catalog=[];pools=[];orders=[];anchors={}
for folder in ['literature/september-2026/mechanisms', 'literature/october-2026-high-value/mechanisms']:
    lib=[]; pins=[]
    for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
        pins.append(pin(f))
        for n,line in enumerate(f.read_text().splitlines(),1):
            if not line.strip():continue
            r=json.loads(line); i=len(catalog)
            catalog.append(dict(index=i,path=str(f),line=n,record_sha256=digest(r),record=r));lib.append((i,terms(line)))
    pools.append(dict(library=folder,input_pins=pins,total_records=len(lib)))
    for q in queries:
        ts=terms(canonical(q['question']).decode()+canonical(q.get('original_question','')).decode())
        ranked=sorted(((len(ts&w),i)for i,w in lib),key=lambda z:(-z[0],catalog[z[1]]['path'],catalog[z[1]]['line']))
        selected=[i for score,i in ranked[:2] if score]
        orders.append(dict(question_id=q['id'],library=folder,question_sha256=digest(q),full_eligible_order=[[i,s]for s,i in ranked if s],selected_record_indices=selected))
        for i in selected:
            for an in catalog[i]['record'].get('anchors',[]):
                if all(k in an for k in ['path','start_line','end_line']):
                    anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=q['id'],catalog_index=i,expected_sha256=an.get('sha256')))
for a in actions:
    core=a['literal_action'].get('full_root_retained_source_action',{}).get('action',{})
    for an in core.get('source_anchors',[]):
        anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=f'action-{a["inventory_ordinal"]}',purpose='literal-accepted-action',expected_sha256=an.get('sha256')))
cpin=write('physical-source-catalog-v1.json.gz',dict(schema='Theory374GeometryPhysicalSourceCatalog-v1',pools=pools,records=catalog),True)
opin=write('before-constructor-source-orders-v1.json.gz',dict(schema='Theory374GeometryPhysicalSourceOrders-v1',question_freeze=qpin,catalog=cpin,query_results=orders,rank_rule='literal original and current receiver terms; full positive-overlap order, cap2 per physical pool; source proximity is not authority',automatic_promotions=0),True)
reads=[];missing=[]
for (path,lo,hi),uses in sorted(anchors.items()):
    f=pathlib.Path(path)
    if not f.is_file():missing.append(dict(path=path,start_line=lo,end_line=hi,uses=uses));continue
    b=f.read_bytes(); lines=b.decode('utf8',errors='replace').splitlines()
    reads.append(dict(source=pin(f),start_line=lo,end_line=hi,literal_lines=lines[lo-1:hi],uses=uses,
        digests_match=all(not u.get('expected_sha256')or u['expected_sha256']==hashlib.sha256(b).hexdigest()for u in uses)))
cm=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
for f in sorted(cm.glob('*.tex')):
    lines=f.read_text().splitlines();reads.append(dict(source=pin(f),start_line=1,end_line=len(lines),literal_lines=lines,
        uses=[dict(question_id='CM15-common-finite-input'),dict(question_id='historical-common-level-separator')],full_proof_read=True))
rpin=write('before-constructor-primary-source-reads-v1.json.gz',dict(schema='Theory374GeometryPrimarySourceReads-v1',orders=opin,reads=reads,missing=missing,mirror_mutations=0),True)
seal=write('before-constructor-seal-v1.json',dict(schema='Theory374GeometryBeforeConstructorSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    questions=qpin,catalog=cpin,orders=opin,primary_reads=rpin,parents=16,bindings=len(A['incidences']),facets=len({b['facet_id']for b in A['incidences']}),
    literal_actions=len(actions),construction_focus_queries=3,source_pool_denominators=[p['total_records']for p in pools],primary_spans=len(reads),missing_spans=len(missing),
    current_backend_queries='Independent root-owned all-literal current query packet; source-first physical exposure is already complete here.',
    constructors_selected=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED-BEFORE-CONSTRUCTION',seal=seal,queries=len(queries),primary_spans=len(reads),pools=[p['total_records']for p in pools],missing=len(missing))))
