"""Validate literal question/guard address preservation, not research authority."""
from pathlib import Path
from collections import Counter
import json,gzip,hashlib,datetime
ROOT=Path('/home/ogi-agent/github/poly_complex');IN=ROOT/'campaign-code/theory374/integral-history';OUT=Path(__file__).resolve().parent
def read(p):
    p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def can(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
issues=[];cache={};pin_count=0;reference_count=0;unique_refs=set();literal_count=0
def pin(p):
    global pin_count
    path=ROOT/p['path'];b=path.read_bytes()
    assert len(b)==p['bytes'] and sha(b)==p['sha256'],('physicalpin',p['path'])
    pin_count+=1
def resolve(obj,ptr):
    for s in ptr.split('/')[1:]:
        s=s.replace('~1','/').replace('~0','~');obj=obj[int(s)]if isinstance(obj,list)else obj[s]
    return obj
addresses=read(IN/'all676-full-guard-interpretation-addresses-v1.json.gz');docs=addresses['documents']
def ref(r):
    global reference_count
    if not('json_pointer'in r and 'canonical_sha256'in r):return
    m=r.get('manifest')
    if m is None:
        key=r.get('document')
        if r.get('scope_key')=='opening':key='opening_scope'
        m=docs.get(key)
    assert m is not None,('unresolveddocument',r)
    path=m['path'];k=(path,r['json_pointer'],r['canonical_sha256']);reference_count+=1
    if k in unique_refs:return resolve(cache[path],r['json_pointer'])
    unique_refs.add(k)
    if path not in cache:pin(m);cache[path]=read(ROOT/path)
    v=resolve(cache[path],r['json_pointer']);b=can(v)
    assert sha(b)==r['canonical_sha256'],('canonicaladdress',path,r['json_pointer'])
    if 'canonical_bytes'in r:assert len(b)==r['canonical_bytes']
    return v
decoder=json.JSONDecoder()
def walk(x):
    if isinstance(x,dict):
        if 'document_pin'in x and 'full_row_ref'in x:
            # A historical document label is relative to the sibling pin.
            pin(x['document_pin']);ref({**x['full_row_ref'],'manifest':x['document_pin']})
            for k,v in x.items():
                if k!='full_row_ref':walk(v)
            return
        ref(x)
        for v in x.values():walk(v)
    elif isinstance(x,list):
        for v in x:walk(v)
    elif isinstance(x,str) and ('json_pointer'in x or 'canonical_sha256'in x):
        # Guard prose can concatenate a full JSON operand and later feedback.
        cursor=0
        while cursor<len(x):
            starts=[z for z in [x.find('{',cursor),x.find('[',cursor)]if z>=0]
            if not starts:break
            start=min(starts)
            try:v,end=decoder.raw_decode(x,start)
            except ValueError:cursor=start+1;continue
            walk(v);cursor=end
seal=read(IN/'seal-v1.json')
for p in seal['artifacts']:pin(p)
assert sha((IN/'advisory-packet-v1.json').read_bytes())=='48ce3eb5258948a1a8b8b475622b54c52819b34e2037f85eea001142fd4d7ae0'
assert sha((IN/'seal-v1.json').read_bytes())=='9aec0a51740ebd4979f4fbe39f471ba9b0496f5c1281d36ec63e4c8e404001df'
freeze=read(IN/'source-first-question-freeze-v1.json.gz');requests={r['id']:r for r in freeze['requests']}
bindings=read(IN/'all676-literal-binding-investigations-v1.json.gz')['rows'];facets=read(IN/'all233-authored-facet-investigations-v1.json');parents=read(IN/'all30-parent-investigations-v1.json');actions=read(IN/'all22-original-literal-action-source-role-crosswalk-v1.json.gz')['rows']
assert len(bindings)==676 and len(addresses['rows'])==676 and len(facets)==233 and len(parents)==30 and len(actions)==22
assert len({r['id']for r in bindings})==676
manual={int(l.split('\t',1)[0]):l.split('\t',1)[1]for l in (IN/'manual-facet-investigations-v2.tsv').read_text().splitlines()[1:]}
qualification=read(IN/'literal-clock-schedule-qualification-v1.json');assert '111/123'in qualification['supersedes_only']
for r,a in zip(bindings,addresses['rows']):
    frozen=requests[r['id']]
    assert all(r[k]==v for k,v in frozen.items()),('lostliteral',r['id'])
    assert (a['ordinal'],a['parent'],a['facet'])==(r['ordinal'],r['parent'],r['facet'])
    assert a['full_original_operative_guards']==r['original_guards'] and a['current_question_and_operand']==r['current_remaining_operand']
    assert a['all_context_refs']==r['all_context_refs']
    original=ref(a['full_original_registered_context_ref']);current=ref(a['full_current_context_ref'])
    for k,v in a['original_guard_and_interpretation_fields'].items():assert original[k]==v
    for k,v in a['full_current_guard_and_interpretation_fields'].items():assert current[k]==v
    assert r['authored_facet_probe']==manual[r['facet_index']] or r['facet_index']in (111,123)
    assert not r['broader_parent_closed'] and not r['native_ports']
    pin(r['root_metadata_facet_query']);pin(r['root_metadata_parent_query'])
    walk(r);walk(a);literal_count+=1
for r in parents+actions:
    frozen=requests[r['id']];assert all(r[k]==v for k,v in frozen.items());walk(r)
for f in facets:
    rr=[r for r in bindings if r['facet']==f['facet_id']]
    assert f['all_literal_questions']==[r['literal_question']for r in rr]
    assert f['authored374_probe_and_feedback']==manual[f['facet_index']] or f['facet_index']in (111,123)
    assert not f['full_parent_closed'] and not f['new_native_action']
primary_spans=0;source_paths=set()
for r in actions:
    assert not r['original_action_closed'] and not r['actual_native_action_executed']
    for s in r['actual_primary_read']:
        pp=s['inherited_primary_pin'];p=pp['physical_source'];pin(p);path=ROOT/p['path'];source_paths.add(str(path))
        span='\n'.join(path.read_text(errors='replace').splitlines()[pp['start_line']-1:pp['end_line']])
        assert span==s['read_span'] and sha(span.encode())==pp['span_sha256'];primary_spans+=1
out=dict(schema='Theory374FreshIntegralLiteralAddressReview-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',all676_frozen_fields_equal=True,all676_original_current_guard_fields_resolved=True,all676_metadata_query_pins_verified=True,all233_literal_questions_preserved=True,all30_parent_fields_preserved=True,all22_original_action_fields_preserved=True,primary_action_spans=primary_spans,primary_action_source_files=len(source_paths),canonical_reference_occurrences=reference_count,unique_canonical_addresses=len(unique_refs),physical_pins_verified=pin_count,clock111_123_qualification_applied=True,no_parent_or_native_action_closed=True,authority='Exact documentary consistency only; fresh receiver-local pertinence is separately written in review-v1.md.',automatic_promotions=0)
(OUT/'coverage-receipt-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(out))
