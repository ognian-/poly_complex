"""Canonical physical-chain review for the appended carrier qualification.

Historical mathematical producers are not executed. Physical payloads are the
necessary changed-target digest input; only review artifacts are written.
"""
import importlib.util, json, sys
from hashlib import sha256
from check_search_v1 import ROOT, canonical, pin, load, check, visit, freeze, CHECKS, ERRORS, PINS
from check_physical_publication_v1 import ascii_canonical, chain, COLS

def main():
    cfg=load('search-current.json');oldcfg=load('theory370-search-current-v1.json');visit(cfg)
    latest=cfg['current_written_atlas']['path'];oldpath=oldcfg['current_written_atlas']['path'];m=load(latest)
    check(latest!=oldpath and m['parent_manifest']==oldpath
          and m['parent_manifest_sha256']==pin(oldpath)['sha256'], 'qualified physical atlas exact prequalification370 parent link')
    achain=chain(latest,'atlas qualification')
    check(pin(achain[0][1]['parent'])['sha256']==achain[0][1]['parent_file_sha256'],'qualified physical atlas base bytes')
    spec=importlib.util.spec_from_file_location('qualified370_atlas_parser',ROOT/'apoly/federated_atlas.py')
    parser=importlib.util.module_from_spec(spec);sys.modules[spec.name]=parser;spec.loader.exec_module(parser)
    whole=sha256();whole.update(b'{');counts={};new={}
    for ki,key in enumerate(sorted(set(COLS)|set(m['top_level_overlay']))):
        if ki:whole.update(b',')
        whole.update(ascii_canonical(key)+b':')
        if key not in COLS:whole.update(ascii_canonical(m['top_level_overlay'][key]));continue
        col=sha256();col.update(b'[');whole.update(b'[');count=0;ids=set();new[key]=[]
        def accept(row):
            nonlocal count
            assert row['id'] not in ids;ids.add(row['id']);raw=ascii_canonical(row)
            if count:col.update(b',');whole.update(b',')
            col.update(raw);whole.update(raw);count+=1
        for _,_,row in parser.base_objects(ROOT/achain[0][1]['parent'],key):accept(row)
        for path,item in achain:
            meta=item['collections'][key];assert count==meta['parent_length']
            ref=item['deltas'][key];raw=(ROOT/ref['path']).read_bytes();assert sha256(raw).hexdigest()==ref['file_sha256']
            rows=[json.loads(line) for line in raw.splitlines()]
            assert len(rows)==ref['record_count']==meta['delta_length']
            for row in rows:
                assert row['collection']==key and row['ordinal']==count
                accept(row['payload'])
                if path==latest:new[key].append(row['payload'])
            assert count==meta['target_length']
            digest=col.copy();digest.update(b']')
            if 'target_collection_digest' in meta:assert digest.hexdigest()==meta['target_collection_digest']
        col.update(b']');whole.update(b']');counts[key]=count
        check(col.hexdigest()==m['collections'][key]['target_collection_digest'],'qualified exact full collection canonical digest '+key)
    whole.update(b'}')
    check(whole.hexdigest()==m['target_semantic_digest'],'qualified full canonical physical atlas target independently reconstructed')
    manifest=load(cfg['reviewed_frontier']['manifest']['path']);rows=[r for l in manifest['libraries'] for r in load(l['records']['path'])['records']]
    byid={r['id']:r for r in rows};priorids={r['id'] for l in load(oldcfg['reviewed_frontier']['manifest']['path'])['libraries']
                                           for r in load(l['records']['path'])['records']}
    added=set(byid)-priorids
    check(len(new['nodes'])==1 and {r['id'] for r in new['nodes']}==added,
          'one physical qualification node matches exact latest admitted new address')
    check(all(r['semantic_executable'] is False and r['native_ports']==0 and r['executor'] is None for r in new['nodes']),
          'qualification nodes written not native')
    check(bool(new['edges']) and all(r['semantic_executable'] is False and r['automatic_promotions']==0 for r in new['edges']),
          'qualification relation edges typed and nonexecuting')
    grammar=cfg['current_written_grammar']['path'];gchain=chain(grammar,'grammar qualification');base=load(gchain[0][1]['parent'])
    assert sha256(ascii_canonical(base)).hexdigest()==gchain[0][1]['parent_digest']
    grows=list(base['productions']);ids={r['id'] for r in grows};delta=[]
    for path,item in gchain:
        assert len(grows)==item['parent_length'];raw=(ROOT/item['delta_path']).read_bytes()
        assert sha256(raw).hexdigest()==item['delta_sha256'];part=[json.loads(line) for line in raw.splitlines()]
        assert len(part)==item['delta_length']
        for row in part:
            assert row['ordinal']==len(grows) and row['payload']['id'] not in ids
            grows.append(row['payload']);ids.add(row['payload']['id'])
            if path==grammar:delta.append(row['payload'])
        assert len(grows)==item['target_length']
    check(sha256(ascii_canonical(grows)).hexdigest()==gchain[-1][1]['target_digest'],'qualified full canonical grammar target independently reconstructed')
    if grammar!=oldcfg['current_written_grammar']['path']:
        check(gchain[-1][1]['parent_manifest']==oldcfg['current_written_grammar']['path']
              and all(r['semantic_executable'] is False and r['native_binding'] is None and r['automatic_promotions']==0 for r in delta),
              'qualified grammar exact prior parent and appended written boundary')
    coord=load(cfg['current_written_coordinates']['path']);visit(coord)
    raw=(ROOT/coord['jsonl']).read_bytes();coordinate_rows=[json.loads(line) for line in raw.splitlines()]
    check(coord['parent_manifest']==oldcfg['current_written_coordinates'] and coord['parent_count']==1547
          and coord['new_count']==len(coordinate_rows)==1 and coord['target_count']==1548,
          'carrier coordinate exact append1547plus1equals1548')
    check(coordinate_rows==coord['records'] and sha256(raw).hexdigest()==coord['jsonl_sha256']
          and sha256(ascii_canonical(coordinate_rows)).hexdigest()==coord['digest'],
          'qualified coordinate exact bytes and canonical segment digest')
    value=coordinate_rows[0]['values']
    check(value['full_Jacobian_dimension']==7 and value['full_H1_rank']==14 and value['full_H4_coordinates']==1001
          and value['primitive_factor_dimension']==4 and value['primitive_H1_rank']==8 and value['primitive_H4_coordinates']==70
          and value['tau_factor_multidegree_X15_J3_J5']==[2,1,1] and value['other_orbit_multidegree_X15_J3_J5']==[2,0,2]
          and value['integral_product_marking'] is False,
          'new typed coordinate explicit full and primitive carriers mixed summands and no integral product')
    check(coordinate_rows[0]['carrier'] in added and coordinate_rows[0]['semantic_executable'] is False
          and coordinate_rows[0]['automatic_promotions']==0 and coordinate_rows[0]['guards'],
          'carrier coordinate guarded and attached to exact new qualification address')
    halo=load('halo-deltas/theory370/manifest.json')
    check(len(halo['clients'])==4 and halo['hard_gates']==15 and halo['hard_gates_closed']==0
          and halo['automatic_promotions']==0,'all15hard benchmark gates still open after carrier qualification')
    report=dict(schema='Theory370IndependentQualifiedPhysicalIntegrity-v1',status='BOUNDED-PASS' if not ERRORS else 'FAIL',
        counts=dict(atlas_manifests=len(achain),grammar_manifests=len(gchain),global_counts=counts,
                    qualification_additions={c:len(new[c]) for c in COLS},coordinate_count=1548,checks=len(CHECKS),pins=len(PINS)),
        checks=CHECKS,errors=ERRORS,current_config=pin(cfg['immutable_configuration']),atlas=cfg['current_written_atlas'],
        grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],
        qualification_node_ids=sorted(added),full_canonical_changed_target_reconstructed=True,
        Source_instances=0,native_checker_calls=0,automatic_promotions=0,atlas_mutations=0,
        replay_reason='New carrier-qualification physical append target changed; its canonical digest requires historical physical payloads, not old mathematical trust replay.')
    ref=freeze('qualified-physical-integrity-v1.json',report)
    print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))

if __name__=='__main__':main()
