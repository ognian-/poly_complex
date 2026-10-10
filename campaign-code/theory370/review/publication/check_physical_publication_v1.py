"""Independent streaming canonical reconstruction of the published370 delta.

Reads all historical physical atlas segments because their canonical payload is
the necessary input to the new target digest; this is not a Source trust replay.
"""
import importlib.util, json, sys
from hashlib import sha256
from check_search_v1 import ROOT, OUT, canonical, pin, load, check, visit, freeze, CHECKS, ERRORS, PINS

COLS=('nodes','edges','higher_cells','proof_routes','residual_signatures')

def ascii_canonical(v):
    return json.dumps(v,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode('ascii')

def chain(latest, kind):
    backwards=[];seen=set();p=latest
    while True:
        assert p not in seen,'cyclic '+kind+' manifest';seen.add(p)
        m=load(p);backwards.append((p,m))
        if 'parent_manifest' not in m:break
        check(pin(m['parent_manifest'])['sha256']==m['parent_manifest_sha256'],kind+' parent content link '+p)
        p=m['parent_manifest']
    return list(reversed(backwards))

def main():
    pubpath='theory370-scoped-math-publication-v1.json';pub=load(pubpath);visit(pub)
    records=load(pub['records']['path'])['records'];byid={r['id']:r for r in records}
    check(len(records)==62 and len(byid)==62 and sum(r['record_kind']=='scoped-result' for r in records)==41,
          'new62 exact records41 scoped21 pending')
    check(pub['cumulative_reviewed_records']==124 and pub['cumulative_scoped']==85 and pub['cumulative_pending']==39
          and pub['new_native_rules']==pub['new_native_interfaces']==pub['automatic_promotions']==0,
          'publication cumulative12485scoped39pending no native promotion')
    operative={(p,r['id']) for r in records for p in r['parents']}
    repeated=[dict(id=r['id'],raw_parents=r['parents'],operative_parent_ids=sorted(set(r['parents'])))
              for r in records if len(r['parents'])!=len(set(r['parents']))]
    check(len(operative)==188,'new operative188 distinct record-parent bindings',raw_occurrences=sum(len(r['parents']) for r in records))
    atlaspath=pub['atlas']['path'];atlas=load(atlaspath);achain=chain(atlaspath,'atlas')
    check(atlas['parent_manifest']=='atlas-deltas/theory369/qualification/atlas/manifest.json', 'new atlas exact369 qualified parent')
    check(pin(achain[0][1]['parent'])['sha256']==achain[0][1]['parent_file_sha256'],'physical atlas base byte digest')
    spec=importlib.util.spec_from_file_location('publication370_base_parser',ROOT/'apoly/federated_atlas.py')
    parser=importlib.util.module_from_spec(spec);sys.modules[spec.name]=parser;spec.loader.exec_module(parser)
    final_hasher=sha256();final_hasher.update(b'{')
    final_counts={};new_rows={}
    keys=sorted(set(COLS)|set(atlas['top_level_overlay']))
    for key_index,key in enumerate(keys):
        if key_index:final_hasher.update(b',')
        final_hasher.update(ascii_canonical(key)+b':')
        if key not in COLS:
            final_hasher.update(ascii_canonical(atlas['top_level_overlay'][key]));continue
        col_hasher=sha256();col_hasher.update(b'[');final_hasher.update(b'[')
        count=0;ids=set();new_rows[key]=[]
        def accept(row):
            nonlocal count
            assert row['id'] not in ids,'duplicate '+key+' '+row['id'];ids.add(row['id'])
            raw=ascii_canonical(row)
            if count:col_hasher.update(b',');final_hasher.update(b',')
            col_hasher.update(raw);final_hasher.update(raw);count+=1
        for _,_,row in parser.base_objects(ROOT/achain[0][1]['parent'],key):accept(row)
        for path,m in achain:
            collection=m['collections'][key]
            check(count==collection['parent_length'],'atlas exact parent length '+path+'/'+key)
            ref=m['deltas'][key];raw=(ROOT/ref['path']).read_bytes()
            check(sha256(raw).hexdigest()==ref['file_sha256'],'atlas exact append segment digest '+path+'/'+key)
            rows=[json.loads(line) for line in raw.splitlines()]
            check(len(rows)==ref['record_count']==collection['delta_length'],'atlas append segment count '+path+'/'+key)
            for row in rows:
                check(row['collection']==key and row['ordinal']==count,'atlas exact contiguous ordinal '+path+'/'+key+'/'+str(count))
                accept(row['payload'])
                if path==atlaspath:new_rows[key].append(row['payload'])
            check(count==collection['target_length'],'atlas exact target length '+path+'/'+key)
            digest=col_hasher.copy();digest.update(b']')
            if 'target_collection_digest' in collection:
                check(digest.hexdigest()==collection['target_collection_digest'],'atlas canonical collection digest '+path+'/'+key)
        col_hasher.update(b']');final_hasher.update(b']');final_counts[key]=count
        check(col_hasher.hexdigest()==atlas['collections'][key]['target_collection_digest'],'latest full canonical collection digest '+key)
    final_hasher.update(b'}')
    check(final_hasher.hexdigest()==atlas['target_semantic_digest'],'full atlas canonical target semantic digest reconstructed')
    check(final_counts==pub['global_counts'],'physical atlas complete current counts')
    check({r['id'] for r in new_rows['nodes']}==set(byid),'physical new nodes equal all62 admitted addresses')
    check(all(r['executor'] is None and r['semantic_executable'] is False and r['native_ports']==0 for r in new_rows['nodes']),
          'written physical nodes have no native executor')
    check({(r['parent_commitment_id'],r['source']) for r in new_rows['edges']}==operative
          and len(new_rows['edges'])==len(operative),'physical edges exact once per set-valued operative binding')
    check(all(r['semantic_executable'] is False and r['automatic_promotions']==0 and r['full_parent_closed'] is False
              for key in ('edges','proof_routes') for r in new_rows[key]),'physical edge and proof routes remain written with broad parents pending')
    check(len(new_rows['higher_cells'])==0,'no new higher cells')

    gpath=pub['grammar']['path'];gchain=chain(gpath,'grammar');base=load(gchain[0][1]['parent'])
    check(sha256(ascii_canonical(base)).hexdigest()==gchain[0][1]['parent_digest'],'grammar base canonical digest')
    grows=list(base['productions']);gids={r['id'] for r in grows};new_grammar=[]
    for path,m in gchain:
        check(len(grows)==m['parent_length'],'grammar parent length '+path)
        raw=(ROOT/m['delta_path']).read_bytes();rows=[json.loads(line) for line in raw.splitlines()]
        check(sha256(raw).hexdigest()==m['delta_sha256'],'grammar exact append bytes '+path)
        check(len(rows)==m['delta_length'],'grammar append count '+path)
        for row in rows:
            assert row['ordinal']==len(grows) and row['payload']['id'] not in gids
            grows.append(row['payload']);gids.add(row['payload']['id'])
            if path==gpath:new_grammar.append(row['payload'])
        check(len(grows)==m['target_length'],'grammar target length '+path)
    check(sha256(ascii_canonical(grows)).hexdigest()==gchain[-1][1]['target_digest'],'full grammar canonical target digest independently reconstructed')
    check(len(new_grammar)==41 and {r['receiver_record_id'] for r in new_grammar}=={r['id'] for r in records if r['record_kind']=='scoped-result'},
          'written grammar exactly41 scoped results no pending question rule')
    check(all(r['semantic_executable'] is False and r['native_binding'] is None and r['automatic_promotions']==0 for r in new_grammar),
          'all41 grammar records written not native')

    coord=load(pub['coordinates']['path']);visit(coord);prior=load('theory369-coordinate-delta.json')
    raw=(ROOT/coord['jsonl']).read_bytes();coords=[json.loads(line) for line in raw.splitlines()]
    check(coord['parent_manifest']==pin('theory369-coordinate-delta.json') and coord['parent_delta']==prior['jsonl']
          and coord['parent_delta_sha256']==prior['jsonl_sha256'],'coordinate exact old1537 parent manifest and segment')
    check(coord['parent_count']==prior['target_count']==1537 and coord['new_count']==len(coords)==10 and coord['target_count']==1547,
          'coordinate1537 plus10 equals1547')
    check(coords==coord['records'] and sha256(raw).hexdigest()==coord['jsonl_sha256']
          and sha256(ascii_canonical(coords)).hexdigest()==coord['digest'],'coordinate exact segment and canonical digest')
    check(len({r['id'] for r in coords})==10 and all(r['carrier'] in byid and r['semantic_executable'] is False
          and r['automatic_promotions']==0 and r['guards'] for r in coords),'all10 typed coordinates guarded and nonnative')
    contracts=load('theory370-mechanism-contracts-v1.json');visit(contracts)
    check(contracts['contracts']==new_grammar and contracts['new_native_rules']==contracts['new_native_interfaces']==0,
          'mechanism descriptions exactly41 written rules no new native binding')
    cfg=load('theory370-search-current-v1.json')
    check(cfg['current_written_atlas']==pub['atlas'] and cfg['current_written_grammar']==pub['grammar']
          and cfg['current_written_coordinates']==pub['coordinates'],'current config exact physical publication pins')
    backlog=load('theory370-discovery-backlog-v1.json');visit(backlog)
    check({r['facet_id'] for r in backlog['new_facets']}==set(byid) and all(r['status']=='pending'
          and r['broad_parent_closed'] is False and r['automatic_promotions']==0 for r in backlog['new_facets']),
          'all62new residual facets persist pending')
    report=dict(schema='Theory370IndependentPhysicalPublicationIntegrity-v1',status='BOUNDED-PASS' if not ERRORS else 'FAIL',
        counts=dict(atlas_manifests=len(achain),grammar_manifests=len(gchain),global_counts=final_counts,new_nodes=62,
                    new_edges=len(operative),new_written_rules=len(new_grammar),coordinate_parent=1537,new_coordinates=10,
                    checks=len(CHECKS),pins=len(PINS)),checks=CHECKS,errors=ERRORS,
        raw_parent_array_repetitions_preserved=repeated,operative_binding_policy='Set union per record; raw admitted parent arrays preserved byte-exactly.',
        evidence=[pin(p) for p in [pubpath,'theory370-search-current-v1.json','theory370-search-manual-v1.md',
            'theory370-mechanism-contracts-v1.json','theory370-discovery-backlog-v1.json']],
        full_canonical_physical_digests_reconstructed=True,Source_instances=0,native_checker_calls=0,
        automatic_promotions=0,atlas_mutations=0,
        replay_reason='Historical physical bytes are a necessary input to the changed370 canonical append-chain target; no Source owner or native mathematics replay.',
        mathematical_authority='Record-local root decisions remain separate; no proof or broad closure arises from structural checks.')
    ref=freeze('physical-publication-integrity-v1.json',report)
    print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))

if __name__=='__main__':main()
