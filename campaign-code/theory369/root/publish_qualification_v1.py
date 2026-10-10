"""Append root-adjudicated written records; never decide mathematical truth."""
from pathlib import Path
from hashlib import sha256
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
from federated_atlas import manifest_chain, canonical
from theory253_global_index import grammar_chain


def encoded(x):
    return (json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2,
                       allow_nan=False) + '\n').encode()


def read(p):
    return json.loads((ROOT / p).read_bytes())


def pin(p):
    raw = (ROOT / p).read_bytes()
    return dict(path=p, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(p, value, raw=False):
    path = ROOT / p
    content = value if raw else encoded(value)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != content:
        raise ValueError('Frozen output differs: ' + p)
    path.write_bytes(content)
    return pin(p)


def digest(x):
    return sha256(canonical(x).encode('ascii')).hexdigest()


records = read('campaign-code/theory369/root/qualification-records-input-v1.json')['records']
note = pin('campaign-code/theory369/root/qualification-adjudication-v1.md')
scope = read('campaign-code/theory369/execution-scope-v1.json')
parents = {q['commitment_id'] for q in scope['questions']}
assert len(parents) == 63
assert len({r['id'] for r in records}) == len(records)
for r in records:
    assert set(r['parents']) <= parents and r['parents']
    assert r['automatic_promotions'] == 0 and not r['full_parent_closed']
    assert not r['semantic_executable'] and r['native_ports'] == 0
    for ref in r['evidence']:
        assert pin(ref['path']) == ref

record_ref = freeze('atlas-deltas/theory369/reviewed-records-qualification-v1.json',
    dict(schema='ReviewedFrontierRecords-v1', records=records,
         mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),
         pending_questions=sum(r['record_kind']=='pending-question' for r in records),
         automatic_promotions=0))
admission_ref = freeze('campaign-code/theory369/root/qualification-admission-v1.json',
    dict(schema='ReviewedFrontierAdmission-v1', adjudicated_by='root',
         status='ADMITTED-SCOPED-WITH-GUARDS', automatic_promotions=0,
         root_mathematics=note, decisions=[dict(id=r['id'],
           record_sha256=sha256(json.dumps(r,ensure_ascii=False,sort_keys=True,
             separators=(',',':'),allow_nan=False).encode()).hexdigest(),
           authority_class=r['authority_class'],original_parent_closed=False) for r in records]))
library = read('atlas-deltas/theory369/reviewed-frontier-manifest-v2.json')
library['libraries'].append(dict(campaign='Theory369',admission=admission_ref,records=record_ref))
library['previous_manifest'] = pin('atlas-deltas/theory369/reviewed-frontier-manifest-v2.json')
library_ref = freeze('atlas-deltas/theory369/reviewed-frontier-manifest-v3.json',library)

chain, base = manifest_chain(ROOT,'atlas-deltas/theory369/supplement/atlas/manifest.json')
target = json.loads(base.read_bytes())
cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
for entry in chain:
    m=entry['data']
    for col in cols:
        assert len(target[col]) == m['collections'][col]['parent_length']
        raw=(ROOT/m['deltas'][col]['path']).read_bytes()
        assert sha256(raw).hexdigest()==m['deltas'][col]['file_sha256']
        for line in raw.splitlines():
            item=json.loads(line)
            assert item['collection']==col and item['ordinal']==len(target[col])
            target[col].append(item['payload'])
        assert len(target[col])==m['collections'][col]['target_length']
    target=dict(m['top_level_overlay'],**{c:target[c] for c in cols})
old_manifest=chain[-1]['data']
assert digest(target)==old_manifest['target_semantic_digest']
parent_ids={cid:sorted(n['id'] for n in target['nodes'] if 'question' in n['id']
                     and n['id'].endswith('-'+cid))[0] for cid in parents}
add={c:[] for c in cols}
for r in records:
    add['nodes'].append(dict(r,name=r['statement'],lineage='theory369-qualification',
        carrier=record_ref['path'],root_admission=admission_ref,executor=None))
    for cid in r['parents']:
        add['edges'].append(dict(id='t369-qualification-rel-'+r['id']+'-'+cid,
            source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',
            guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,
            automatic_promotions=0,evidence=record_ref,full_parent_closed=False))
    add['proof_routes'].append(dict(id='t369-qualification-route-'+r['id'],name=r['statement'],
        carrier=record_ref['path'],authority_class=r['authority_class'],evidence=r['evidence'],
        root_admission=admission_ref,semantic_executable=False,automatic_promotions=0,
        full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result'))
    add['residual_signatures'].append(dict(id='t369-qualification-residual-'+r['id'],
        parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],
        status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
meta={}; deltas={}
for col in cols:
    n=len(target[col]); target[col].extend(add[col])
    assert len({r['id'] for r in target[col]})==len(target[col]),col
    raw=''.join(canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n'
                for i,r in enumerate(add[col])).encode('ascii')
    p=freeze('atlas-deltas/theory369/qualification/atlas/'+col+'.jsonl',raw,raw=True)
    meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),
                   target_collection_digest=digest(target[col]))
    deltas[col]=dict(path=p['path'],file_sha256=p['sha256'],record_count=len(add[col]))
target['active_search']='theory369-search-current-v5.json'
target['reviewed_mathematical_extension']=dict(manifest=library_ref,
    authority_boundary='Root-scoped written/source/question records; no native promotion.')
target['current_written_coordinates']=pin('theory369-coordinate-delta.json')
target['new_counts']={c:len(add[c]) for c in cols}
target['global_counts']={c:len(target[c]) for c in cols}
atlas_ref=freeze('atlas-deltas/theory369/qualification/atlas/manifest.json',dict(format_version=2,
    parent_manifest='atlas-deltas/theory369/supplement/atlas/manifest.json',
    parent_manifest_sha256=pin('atlas-deltas/theory369/supplement/atlas/manifest.json')['sha256'],
    parent_semantic_digest=old_manifest['target_semantic_digest'],
    target_semantic_digest=digest(target),collections=meta,deltas=deltas,
    top_level_overlay={k:v for k,v in target.items() if k not in cols}))
old_grammar,_=grammar_chain(ROOT,'atlas-deltas/theory369/supplement/grammar-manifest.json')
written=[dict(id='t369-qualification-written-'+r['id'],name='Theory369Supplement['+r['id']+']',
    arity=1,input_sorts=['WrittenReceiverSpecification369'],output_sort='ScopedWrittenResult369',
    receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],
    semantic_executable=False,native_binding=None,evidence=record_ref,automatic_promotions=0)
    for r in records if r['record_kind']=='scoped-result']
gpath='atlas-deltas/theory369/qualification/grammar.jsonl'
gp=freeze(gpath,''.join(canonical(dict(ordinal=len(old_grammar)+i,payload=r))+'\n'
    for i,r in enumerate(written)).encode('ascii'),raw=True)
gm=read('atlas-deltas/theory369/supplement/grammar-manifest.json')
grammar_ref=freeze('atlas-deltas/theory369/qualification/grammar-manifest.json',dict(
    format_version=2,kind='grammar-delta',
    parent_manifest='atlas-deltas/theory369/supplement/grammar-manifest.json',
    parent_manifest_sha256=pin('atlas-deltas/theory369/supplement/grammar-manifest.json')['sha256'],
    parent_length=len(old_grammar),parent_target_digest=gm['target_digest'],
    delta_length=len(written),delta_path=gpath,delta_sha256=gp['sha256'],
    target_length=len(old_grammar)+len(written),target_digest=digest(old_grammar+written)))
freeze('theory369-mechanism-contracts-qualification-v1.json',dict(
    schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory369-mechanism-contracts-supplement-v1.json'),
    contracts=written,root_admission=admission_ref,new_native_rules=0,new_native_interfaces=0,
    new_written_contracts=len(written),automatic_promotions=0,semantic_executable=False))
freeze('theory369-scoped-math-publication-v3.json',dict(
    schema='Theory369ScopedMathematicsPublication-v2',previous=pin('theory369-scoped-math-publication-v2.json'),
    supplement_records=record_ref,root_admission=admission_ref,search_library=library_ref,
    atlas=atlas_ref,grammar=grammar_ref,new_counts={c:len(add[c]) for c in cols},
    global_counts={c:len(target[c]) for c in cols},new_native_rules=0,new_native_interfaces=0,
    automatic_promotions=0,complete_coverage_receipt_still_separate=True,
    clean_synthesis_not_yet_claimed=True))
print(json.dumps(dict(status='APPENDED-ROOT-SCOPED',records=len(records),
    new_counts={c:len(add[c]) for c in cols},automatic_promotions=0),indent=2))
