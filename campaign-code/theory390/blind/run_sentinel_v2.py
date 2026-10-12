"""Fresh blind four-client sentinel; advisory output only, no promotions."""
from pathlib import Path
from datetime import datetime, timezone
from dataclasses import asdict
import hashlib, json, os, resource, subprocess, sys, time
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = '5dc4d17b275a5bd3177c2b86f37c056fd8bcc695'
sys.path.insert(0, str(ROOT / 'apoly'))

def save(name, obj):
    path = OUT / name
    assert not path.exists(), name
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def stamp(): return datetime.now(timezone.utc).isoformat()

def freeze():
    cached_pins = {}
    def cached_pin(p):
        if p not in cached_pins: cached_pins[p] = pin(p)
        return cached_pins[p]
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip() == BASE
    config = json.loads((ROOT / 'search-current.json').read_text())
    assert (ROOT/'search-current.json').read_bytes() == (ROOT/'theory389-search-current-v1.json').read_bytes()
    registry = json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
    clients = [json.loads((ROOT/r['path']).read_text()) for r in registry['clients']]
    queries = [dict(id=o['id'],client=c['client_id'],query=o['expected_type'],limit=3,
                    kind='exact-output-sort-name-retrieval') for c in clients for o in c['hard_obligations']]
    queries += [dict(id='NEAR-'+c,client=c,query=q,limit=3,kind='receiver-near-match') for c,q in [
        ('classical-hodge','cycle Chow rational effectivity filtered period'),
        ('categorical-kahler','off diagonal native same object nonlinear moment'),
        ('discrete-lie','equivariant chain building boundary rigidity'),
        ('condensed-perfectoid','solid Ainf tensor limit perfectoid descent')]]
    paths = {'AGENTS.md','benchmark-halo-protocol.md','search-current.json','search-manual.md',
             'theory389-search-current-v1.json','theory389-search-manual-v1.md',
             'benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json',
             'apoly/current_atlas_search_389.py','apoly/reviewed_frontier_qualified.py',
             'apoly/theory368_search.py','apoly/theory253_global_index.py',
             'apoly/federated_atlas.py','apoly/mechanism_discovery.py',
             'apoly/persistent_federated_atlas.py','campaign-code/theory390/blind/run_sentinel_v2.py'}
    paths.update(r['path'] for r in registry['clients'])
    paths.update(config['data'].values())
    def refs(value):
        if isinstance(value,dict):
            if {'path','bytes','sha256'} <= value.keys():
                p=value['path']; assert 'next-campaign-after-theory389' not in p and 'planning/after-theory389' not in p and 'campaign-code/theory389/root/successor-test-portfolio' not in p, p
                actual=cached_pin(p)
                assert all(actual[k]==value[k] for k in actual),p
                paths.add(p)
            for v in value.values():refs(v)
        elif isinstance(value,list):
            for v in value:refs(v)
    refs(config['reviewed_frontier'])
    rmanifest=json.loads((ROOT/config['reviewed_frontier']['manifest']['path']).read_text())
    refs(rmanifest)
    for library in rmanifest['libraries']:
        refs(json.loads((ROOT/library['records']['path']).read_text()))
        refs(json.loads((ROOT/library['admission']['path']).read_text()))
    refs(json.loads((ROOT/config['reviewed_frontier']['current_receiver_qualifications']['path']).read_text()))
    for key in ['current_written_atlas','current_written_grammar','native_composition_extension']:
        refs(config[key])
    refs(json.loads((ROOT/config['native_composition_extension']['admission']['path']).read_text()))
    for start in [config['data']['grammar'],config['current_written_grammar']['path']]:
        p=start
        while p:
            paths.add(p); g=json.loads((ROOT/p).read_text())
            for k in ['delta_path','path','base_path','parent']:
                if isinstance(g.get(k),str) and (ROOT/g[k]).is_file():paths.add(g[k])
            p=g.get('parent_manifest')
    save('search-current-frozen-v1.json',config)
    save('query-plan-v1.json',dict(created_utc=stamp(),queries=queries,
        exact_grammar_output_sorts=[o['expected_type'] for c in clients for o in c['hard_obligations']],
        grammar_scopes=[config['data']['grammar'],config['current_written_grammar']['path']],
        bounds=dict(reviewed_limit=3,exact_grammar_limit=8,native_execution_calls=0,
                    global_Source_initializations=0,total_reviewed_queries=19,
                    outer_wall_seconds=150,outer_address_space_bytes=4294967296,thread_count=1),
        reopening='A typed producer with receiver-local certificate and all client guards, or a changed pinned dependency, reopens this bounded search.'))
    save('input-freeze-v1.json',dict(schema='Theory390BlindFourClientInputs-v1',created_utc=stamp(),
        baseline_commit=BASE,files=[cached_pin(p) for p in sorted(paths)],
        frontier_read=False,prohibited_paths_read=False,corpus_read=False,
        mechanics_only_prior_reads=['campaign-code/theory389/blind/integral/run_blind.py',
        'campaign-code/theory389/blind/integral/run_grammar.py',
        'campaign-code/theory389/blind/geometry/freeze_and_probe.py',
        'campaign-code/theory389/blind/geometry/written_grammar_probe.py'],
        client_contracts=[{k:c[k] for k in ['client_id','spec_version','digest','initial_interfaces',
             'target_interface','type_guards','hard_obligations','normalized_residuals',
             'forbidden_relaxations','hostile_controls','reopening_policy']} for c in clients],
        authority='advisory only; exact declarations and qualified written retrieval are not native constructors',
        automatic_promotions=0))
    print('Frozen inputs:',len(paths),flush=True)

def run():
    frozen=json.loads((OUT/'input-freeze-v1.json').read_text())
    for p in frozen['files']: assert pin(p['path'])==p,p['path']
    config=json.loads((OUT/'search-current-frozen-v1.json').read_text())
    plan=json.loads((OUT/'query-plan-v1.json').read_text())
    from reviewed_frontier_qualified import QualifiedReviewedFrontier
    owner=QualifiedReviewedFrontier(config)
    results=[]
    try:
        for q in plan['queries']:
            start=time.monotonic(); result=owner.query(q['query'],q['limit'])
            save(q['id']+'-query-v1.json',dict(query_contract=q,result=result,elapsed_seconds=time.monotonic()-start))
            summary=dict(id=q['id'],eligible=result['eligible_records'],returned=[r['id'] for r in result['matches']],native_checker_calls=result['native_checker_calls'])
            results.append(summary); print(json.dumps(summary),flush=True)
        rejects=[]
        for label,q,limit in [('boolean-limit','CycleClassMap',True),('zero-limit','CycleClassMap',0),('excess-limit','CycleClassMap',17),('empty-question','',3)]:
            try: owner.query(q,limit)
            except ValueError as e: rejects.append(dict(id=label,rejected=True,reason=str(e)))
            else: rejects.append(dict(id=label,rejected=False))
        save('retrieval-hostile-controls-v1.json',dict(results=rejects,all_rejected=all(r['rejected'] for r in rejects),automatic_promotions=0))
    finally: owner.close()
    save('query-summary-v1.json',results)
    from theory253_global_index import grammar_chain
    rows=[]
    for manifest in plan['grammar_scopes']:
        declarations,handles=grammar_chain(ROOT,manifest)
        matches=[]
        for typ in plan['exact_grammar_output_sorts']:
            found=[r for r in declarations if r.get('output_sort')==typ]
            matches.append(dict(output_sort=typ,total_matches=len(found),returned=[dict(declaration=r,source=asdict(handles[r['id']]),native_binding_admitted_by_this_probe=False) for r in found[:8]]))
        rows.append(dict(manifest=pin(manifest),total_declarations=len(declarations),queries=matches,
                         authority='exact declaration address; flags are not current native execution bindings'))
    save('exact-two-scope-grammar-v1.json',dict(results=rows,automatic_promotions=0,native_execution_calls=0))
    for p in frozen['files']:assert pin(p['path'])==p,p['path']
    print('Frozen pins unchanged; all actual probes complete.',flush=True)

if __name__=='__main__':
    if sys.argv[1]=='freeze':freeze()
    elif sys.argv[1]=='run':run()
    else:raise ValueError('freeze or run required')
