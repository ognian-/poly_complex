"""Bounded append-only/pin/activation/successor integrity audit.

No native mathematical constructor or old theorem test is executed. Historical
coordinate-correction occurrences resolve to explicitly pinned physical bytes;
committed opening baselines resolve to their declared Git blobs, not live files.
"""
from pathlib import Path
import json,hashlib,re,subprocess,datetime
from collections import Counter
from atlas_delta_adapter import digest_value
from theory154_atlas import fast_materialize
from research_commitments import project,validate_scope
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory357/review/artifact-integrity.json'
COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')

def read(rel):return json.loads((ROOT/rel).read_text())
def sha(rel):
    h=hashlib.sha256()
    with (ROOT/rel).open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def pin(ref):
    if ref.get('commit'):
        raw=subprocess.check_output(['git','show',ref['commit']+':'+ref['path']],cwd=ROOT)
        actual=hashlib.sha256(raw).hexdigest()
    else:actual=sha(ref['path'])
    assert actual==ref['sha256'],ref['path']
    return actual

def grammar_pair(latest):
    """Read pinned segments once; compute only current/parent semantics.

    This avoids replaying every ancestor's aggregate serialization merely to
    check the new append-only boundary.
    """
    chain=[];path=latest
    while True:
        m=read(path);chain.append(m)
        if 'parent_manifest' not in m:break
        assert sha(m['parent_manifest'])==m['parent_manifest_sha256']
        path=m['parent_manifest']
    base=chain[-1];source=read(base['parent'])
    assert digest_value(source)==base['parent_digest']
    rows=list(source['productions']);parent_rows=None
    for m in reversed(chain):
        assert len(rows)==m['parent_length']
        assert sha(m['delta_path'])==m['delta_sha256']
        delta=[json.loads(x) for x in (ROOT/m['delta_path']).read_text().splitlines()]
        assert [r['ordinal'] for r in delta]==list(range(len(rows),len(rows)+len(delta)))
        if m is chain[0]:parent_rows=list(rows)
        rows.extend(r['payload'] for r in delta)
        assert len(rows)==m['target_length']
    assert digest_value(parent_rows)==chain[0]['parent_target_digest']
    assert digest_value(rows)==chain[0]['target_digest']
    return parent_rows,rows

def main():
    central=['theory357-publication.json','theory357-runtime-dependencies.json','adjudication/theory357/manifest.json','discovery-frontier/manifest-v3.json','planning/after-theory357/scope-v1.json','research-frontier-current.json']
    opening_hashes={p:sha(p) for p in central}
    publication=read(central[0]);assert type(publication['automatic_promotions']) is int and publication['automatic_promotions']==0
    pin(publication['publisher']);pin(publication['specification'])
    atlasref=publication['current']['atlas'];am=read(atlasref)
    assert am['parent_manifest']==publication['parent']['atlas']
    assert sha(am['parent_manifest'])==am['parent_manifest_sha256']
    full=fast_materialize(atlasref)
    parent={**read(am['parent_manifest'])['top_level_overlay'],
        **{name:full[name][:am['collections'][name]['parent_length']] for name in COLS}}
    atlas={}
    for name in COLS:
        old=parent[name];new=full[name];assert new[:len(old)]==old
        meta=am['collections'][name];ref=am['deltas'][name]
        assert sha(ref['path'])==ref['file_sha256']
        rows=[json.loads(x) for x in (ROOT/ref['path']).read_text().splitlines()]
        assert len(rows)==meta['delta_length']==ref['record_count']
        assert [r['ordinal'] for r in rows]==list(range(len(old),len(new)))
        assert all(r['collection']==name for r in rows)
        assert digest_value(new)==meta['target_collection_digest']
        assert len(new)==meta['target_length']==publication['global_counts'][name]
        assert len(rows)==publication['new_counts'][name]
        assert len({r['id'] for r in new})==len(new)
        for row in rows:
            p=row['payload'];assert type(p['automatic_promotions']) is int and p['automatic_promotions']==0
            if isinstance(p.get('evidence'),dict):pin(p['evidence'])
            if isinstance(p.get('main_review'),dict):pin(p['main_review'])
        atlas[name]={'parent':len(old),'new':len(rows),'target':len(new),'exact_parent_prefix':True}
    node_ids={r['id'] for r in full['nodes']}
    assert all(e['source'] in node_ids and e['target'] in node_ids for e in full['edges'][len(parent['edges']):])
    assert digest_value(parent)==am['parent_semantic_digest'] and digest_value(full)==am['target_semantic_digest']
    gm=read(publication['current']['grammar']);assert gm['parent_manifest']==publication['parent']['grammar']
    assert sha(gm['parent_manifest'])==gm['parent_manifest_sha256']
    oldg,g=grammar_pair(publication['current']['grammar'])
    assert g[:len(oldg)]==oldg and len(g)-len(oldg)==publication['grammar_added']==45
    assert len(g)==publication['grammar_total']==45634
    for row in g[len(oldg):]:
        assert type(row['automatic_promotions']) is int and row['automatic_promotions']==0
        pin(row['receipt'])
    cm=read(publication['current']['coordinates']);pin(cm['parent_manifest'])
    assert cm['parent_manifest']['path']==publication['parent']['coordinates']
    assert sha(cm['parent_delta'])==cm['parent_delta_sha256']
    assert sha(cm['jsonl'])==cm['jsonl_sha256']
    co=[json.loads(x) for x in (ROOT/cm['jsonl']).read_text().splitlines()]
    assert co==cm['records'] and len(co)==cm['new_count']==publication['coordinates_added']==16
    assert cm['parent_count']+cm['new_count']==cm['target_count']==publication['coordinate_total']==1398
    summary=dict(cm);claimed=summary.pop('digest');assert digest_value(summary)==claimed
    for row in co:
        assert type(row['automatic_promotions']) is int and row['automatic_promotions']==0
        assert digest_value(row['values'])==row['raw_value_hash'] and digest_value(row['shape'])==row['shape_hash']
        typed={key:row[key] for key in ('carrier','coefficient','coordinate_type','values','axes','receiver_scope')}
        assert digest_value(typed)==row['typed_value_hash']
        other=dict(row);semantic=other.pop('semantic_hash');assert digest_value(other)==semantic
        assert [len(axis['labels']) for axis in row['axes']]==row['shape']
        pin({k:v for k,v in row['provenance'].items() if k in ('path','sha256')});pin(row['provenance']['adjudication'])
    works=am['top_level_overlay']['phase_grouped_work_records'];assert works['count']==publication['work_addresses']==42
    assert works['first']==41578 and works['last']==41619
    assert [w['work'] for w in works['records']]==list(range(41578,41620))
    for w in works['records']:
        pin(w);pin(w['evidence']);ev=read(w['evidence']['path'])
        assert ev['work']==w['work'] and type(ev['automatic_promotions']) is int and ev['automatic_promotions']==0
        pin(ev['source']);pin(ev['main_review'])
        text=(ROOT/w['path']).read_text();assert ev['source']['path'] in text and w['evidence']['path'] in text
    rm=read('theory357-runtime-dependencies.json');assert len(rm['pins'])==2243
    assert len({r['path'] for r in rm['pins']})==2243
    for ref in rm['pins']:pin(ref)
    pin(rm['coordinate_correction']);pin(rm['root_review'])
    service=(ROOT/'apoly/theory357_services.py').read_text();active=sha('theory357-runtime-dependencies.json')
    literal="DEPENDENCY_SHA = '"+active+"'"
    assert service.count(literal)==1
    draft=service.replace(literal,"DEPENDENCY_SHA = 'PENDING'",1)
    assert hashlib.sha256(draft.encode()).hexdigest()==rm['reviewed_unactivated_service']['sha256']
    assert len(re.findall(r"^DEPENDENCY_SHA = '[^']+'$",service,re.M))==1
    assert type(rm['automatic_promotions']) is int and rm['automatic_promotions']==0
    # Inspect the activated guard only; no native construction is invoked.
    import theory357_services
    theory357_services.verify()
    reg=read('adjudication/theory357/manifest.json');pin(reg['records'])
    for ref in reg['pins']:pin(ref)
    records=[json.loads(x) for x in (ROOT/reg['records']['path']).read_text().splitlines()]
    assert len(records)==reg['record_count']==27 and len({r['id'] for r in records})==27
    import theory357_interfaces
    interfaces={r.name:r for r in theory357_interfaces.INTERFACES}
    registry=[]
    for row in records:
        assert row['adjudicated_by']=='root' and type(row['automatic_promotions']) is int and row['automatic_promotions']==0
        assert row['source_card_cast'] is False and row['universal_benchmark_discharge'] is False
        for ref in row['evidence']:pin(ref)
        b=row['native_binding'];inputs=read(b['input_path']);request=read(b['request_path']);goal=read(b['goal_path'])
        assert type(inputs) is list and len(inputs)==1
        obj=inputs[0];packet=obj['value']
        assert obj['type']==b['input_sort'] and type(packet['automatic_promotions']) is int and packet['automatic_promotions']==0
        assert packet.get('source_card_cast',False) is False
        if 'mode' in packet or 'case' in packet:
            assert packet.get('mode',packet.get('case'))==b['profile']
        else:
            assert b['profile']=='actual-a1' and b['input_sort']=='Theory357DiffuseGammaInput' and packet['a']=='1'
        assert request['interface']==b['interface'] and request['inputs']==[obj['id']]
        assert goal['output_type']==b['output_sort']
        assert goal['alternatives']==[{'inputs':[{'object':obj['id']}],'rule':b['interface']}]
        assert b['interface'] in interfaces
        registry.append({'id':row['id'],'profile':b['profile'],'input_sort':b['input_sort'],'output_sort':b['output_sort'],'triple_present_and_linked':True})
    # Historical code and tests use two explicit physical resolution receipts.
    correction=read('campaign-code/theory357/computation/coordinate-correction.json')
    supplement=read('campaign-code/theory357/computation/test-coordinate-correction-supplement.json')
    pin(correction['original_manifest']);pin(correction['corrected_code']);pin(correction['corrected_test'])
    pin(supplement['original_correction']);pin(supplement['original_manifest']);pin(supplement['current_tests'])
    resolutions={}
    for occ in (correction['historical_pin'],supplement['historical_test_occurrence']):
        pin(occ['physical_snapshot']);assert occ['expected_sha256']==occ['physical_snapshot']['sha256']
        resolutions[(occ['logical_origin'],occ['expected_sha256'])]=occ['physical_snapshot']['path']
    frozen_receipts=[]
    for rel in ('campaign-code/theory357/blind/freeze-manifest.json','campaign-code/theory357/questions/manifest.json','campaign-code/theory357/geometry/freeze-manifest.json','campaign-code/theory357/poly-work2/manifest.json','campaign-code/theory357/computation/manifest.json','campaign-code/theory357/primitive-cm/freeze-manifest.json','campaign-code/theory357/conditioned/freeze-manifest.json','campaign-code/theory357/trajectory/freeze-manifest.json'):
        data=read(rel);refs=[]
        refs+=data.get('artifacts',[])+data.get('files',[])+data.get('output_pins',[])+data.get('source_pins',[])+data.get('baseline_pins',[])
        for key in ('artifact_hashes','root_packet_hashes'):
            refs += [{'path':p,'sha256':s} for p,s in data.get(key,{}).items()]
        physical=[];historical=[]
        for ref in refs:
            key=(ref['path'],ref['sha256'])
            if key in resolutions:
                path=resolutions[key];assert sha(path)==ref['sha256']
                historical.append({'logical_origin':ref['path'],'expected_sha256':ref['sha256'],'physical_snapshot':path,'live_match_claimed':False})
            else:pin(ref);physical.append(ref['path'])
        frozen_receipts.append({'manifest':rel,'direct_or_git_pin_checks':len(physical),'explicit_historical_resolutions':historical})
    # Exact source anchors, bounded to existing frozen source-reading receipts.
    sources=[]
    source_roots=['campaign-code/theory357/mechanisms/source-review.json','campaign-code/theory357/poly-work2/source-investigation.json','campaign-code/theory357/geometry/attempt-packet.json','campaign-code/theory357/gamma/exact-companions.json']
    def visit(value):
        if isinstance(value,dict):
            if isinstance(value.get('path'),str) and value['path'].startswith(('../poly-assist/','../openai/')) and value.get('sha256'):
                pin(value);sources.append((value['path'],value['sha256']))
            for v in value.values():visit(v)
        elif isinstance(value,list):
            for v in value:visit(v)
    for rel in source_roots:visit(read(rel))
    # Ledger events and the complete successor retain original question identity.
    frontier=read('discovery-frontier/manifest-v3.json');scope=read('planning/after-theory357/scope-v1.json')
    raw=(ROOT/frontier['event_prefix']['path']).read_bytes();prefix=raw[:frontier['event_prefix']['bytes']]
    assert hashlib.sha256(prefix).hexdigest()==frontier['event_prefix']['sha256']
    events=[json.loads(x) for x in raw.splitlines()];assert len(events)==frontier['event_count']==154
    items=project(events);opening=validate_scope(events,scope,raw)
    pending={cid for cid,item in items.items() if item['status']!='closed'}
    assert len(items)==76 and len(pending)==frontier['pending']==62 and len(items)-len(pending)==frontier['closed']==14
    assert sum(bool(item['attempts']) for item in items.values())==76
    questions={q['commitment_id']:q for q in scope['questions']};assert set(questions)==pending
    for cid,q in questions.items():
        item=opening[cid]
        assert q['question']==item['question'] and q['completion_test']==item['completion_test']
        assert set(item.get('facets',[]))<=set(q['retained_facets'])
        assert set(item.get('guards',[]))<=set(q['retained_guards'])
        assert q['dependencies']==item['dependencies'] and q['lines']==item['lines']
        assert q['next_action'] and q['watch_lines'] and q['watch_inputs']
        for ref in q['last_attempt_evidence']:pin(ref)
    filtered=questions['poly-snc-integral-weight-comparison'];group=questions['group-tree-path-presentation']
    assert '4+20+60' in filtered['next_action']
    assert any('20' in f and '60' in f for f in filtered['new_facets_from_theory357'])
    assert any('Z40' in f and 'Z14' in f for f in group['new_facets_from_theory357'])
    for key in ('parent_manifest','publication','root_adjudication','scope','successor'):pin(frontier[key])
    current=read('research-frontier-current.json')
    for key in ('commitment_scope','frontier_manifest','historical_scope','scope'):pin(current[key])
    closure=read('campaign-code/theory357/closure-check.json');assert closure['status']=='PASS' and set(closure['pending'])==pending and closure['attempted']==76
    assert all(sha(p)==s for p,s in opening_hashes.items()),'central generation changed during integrity pass'
    receipt={'schema':'Theory357FinalArtifactIntegrity-v1','automatic_promotions':0,'status':'PASS',
      'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'central_snapshot_pins':opening_hashes,'atlas_append_only':atlas,'new_edge_endpoints_resolved':True,
      'grammar':{'parent':len(oldg),'new':45,'target':len(g),'exact_parent_prefix':True},
      'coordinates':{'parent':cm['parent_count'],'new':16,'target':1398,'all_semantic_axis_value_hashes_verified':True},
      'works':{'first':41578,'last':41619,'count':42,'all_work_evidence_source_refs_verified':True},
      'runtime':{'physical_pins':2243,'all_physical_pins_verified':True,'sole_activation_literal':active,'reviewed_draft_digest_verified':True,'activated_guard_verified':True,'mathematical_constructors_executed':0},
      'registry':{'count':27,'manifest_pins':len(reg['pins']),'literal_triples':registry,'native_execution_performed':False},
      'source_and_freeze':{'manifest_checks':frozen_receipts,'unique_pinned_source_files_checked':len(set(sources)),
        'historical_code_and_test_pins_resolved':True,'old_manifests_or_source_files_edited':False,
        'declared_remote_authority_boundary':'Geometry bbt_primary is explicitly URL/selected-text only with sha256=None; no physical full-source freeze is claimed.'},
      'successor':{'events':154,'questions':76,'attempted':76,'closed':14,'pending':62,'all62_carried_required_and_batched':True,'original_questions_completion_tests_facets_guards_preserved':True,'filtered4_20_60_target_retained':True,'source_Z40_native_Z14_separator_retained':True},
      'remaining_warnings':[], 'mathematical_authority':'Artifact integrity only; no new proof or automatic promotion, no mathematical replay.'}
    OUT.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'path':str(OUT.relative_to(ROOT)),'sha256':sha(str(OUT.relative_to(ROOT))),'status':'PASS','runtime_pins':2243,'registry':27,'pending':62}))
if __name__=='__main__':main()
