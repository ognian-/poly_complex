"""Validate changed data endpoints, reviewed mathematics and maintained CLI."""
import json
import os
import subprocess
import sys
import traceback
from theory257_adjudication import ROOT, install, json_data, file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,
      env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    row={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(row))
    return row

def validate():
    assert (ROOT/'theory275-integration-review.json').is_file(), 'Await completed independent review before validation'
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory275_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory270_search import engine
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory275-search-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory275-search-manual-snapshot.md').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    counts={c:len(atlas[c]) for c in ['nodes','edges','higher_cells','proof_routes','residual_signatures']}
    assert sum(counts.values())==237089
    assert len(grammar)==44506 and read(CURRENT['coordinates'])['target_count']==593
    cat=catalogue();native=engine(cat)
    assert (len(native._rules),len(native._interfaces),len(cat))==(79,85,54)
    tests=[run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory275_*.py','-v']),
      run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v']),
      run([sys.executable,str(ROOT/'apoly/theory275_auxiliary.py'),'--check'])]
    formal=read('theory275-formal.json')
    assert formal['returncode']==0 and formal['general_variable_theorems']==4
    assert formal['source']==pin('env-lean/EnvLean/Theory275Core.lean')
    reviews=[pin(p) for p in ['theory275-hodge-review.json','theory275-solid-review.json',
      'theory275-spectral-review.json','theory275-search-review.json','theory275-integration-review.json']]
    print('PASS new tests, formal source, independent reviews and atlas roundtrip',flush=True)
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory275[RowFiniteInvisibleKernel]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization',
       '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t275-elliptic'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','RationalHomology','--given',str(ex/'t273-relations-inputs.json')],
      ['native','--request',str(ex/'t273-relations-request.json'),'--given',str(ex/'t273-relations-inputs.json'),
       '--execute','--goal',str(ex/'t273-relations-goal.json'),'--reviewer','Theory275 main validation',
       '--evidence','changed wrapper on explicit rational chain, not elliptic Chow or solid data','--checker-budget','1']]
    outputs=[]
    for i,args in enumerate(commands,1):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        p=f'theory275-validation-command-{i}.json';install(p,json_data(r))
        assert d['backend']=='theory275_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[2,4,2,-16,16]
        if args[0]=='interfaces':assert len(d['result']['requests'])==2 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            assert d['result']['library_cards']==87 and d['result']['reviewed_aliases']==72
            assert d['result']['bindings_verified']==0
        outputs.append({'command':args,'receipt':pin(p)})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory275-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    install('theory275-validation.json',json_data({'schema':'Theory275Validation-v1',
      'tests':tests,'formal_receipt':pin('theory275-formal.json'),'current_seven_surfaces_eight_recipes':outputs,
      'independent_reviews':reviews,'atlas_roundtrip':True,'atlas_counts':counts,
      'grammar_count':len(grammar),'coordinate_count':593,'native_rules':79,'native_interfaces':85,'literal_objects':54,
      'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'global_benchmark_discharge':0,'publication':pin('theory275-publication.json'),
      'current_pins':[pin(p) for p in CURRENT.values()],
      'test_scope':'new finite math/solid/search tests and maintained operator tests; no historical math replay',
      'development':'Initial validation passed math/tests but reached the final review pin before that advisory file was delivered; failure1 retained, then rerun after delivery.',
      'search_actual_runs':48,'search_baseline_receipts_reused':16,'search_policy_default_promoted':False,
      'validation_native_positive_checker_calls':1,'automatic_promotions':0}))
    print('Theory275 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        i=1
        while (ROOT/f'theory275-validation-failure-{i}.json').exists():i+=1
        install(f'theory275-validation-failure-{i}.json',json_data({'error':traceback.format_exc(),
          'scope':'preserved harness/validation failure; adjudicate before mathematical interpretation','automatic_promotions':0}))
        raise
