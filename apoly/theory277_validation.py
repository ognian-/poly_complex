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
    assert (ROOT/'theory277-integration-review.json').is_file(), 'Await completed independent review before validation'
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory277_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory277_native import engine
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory277-search-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory277-search-manual-snapshot.md').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    counts={c:len(atlas[c]) for c in ['nodes','edges','higher_cells','proof_routes','residual_signatures']}
    assert sum(counts.values())==237226
    assert len(grammar)==44524 and read(CURRENT['coordinates'])['target_count']==608
    cat=catalogue();native=engine(cat)
    assert (len(native._rules),len(native._interfaces),len(cat))==(80,86,54)
    tests=[run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory277_*.py','-v']),
      run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v']),
      run([sys.executable,str(ROOT/'apoly/theory277_auxiliary.py'),'--check']),
      run([sys.executable,str(ROOT/'apoly/theory277_spectral.py'),'--check']),
      run([sys.executable,str(ROOT/'apoly/theory277_spectral_review.py')]),
      run([sys.executable,str(ROOT/'apoly/theory277_hodge.py')]),
      run([sys.executable,'-c',
           'import sys,json;sys.path.insert(0,'+repr(str(ROOT/'apoly'))+');'
           'from theory277_hodge_review import reconstruct;print(json.dumps(reconstruct(),sort_keys=True))']),
      run([sys.executable,str(ROOT/'apoly/theory277_solid_review.py')])]
    formal=read('theory277-formal.json')
    assert formal['returncode']==0 and formal['general_variable_theorems']==3
    assert formal['source']==pin('env-lean/EnvLean/Theory277Core.lean')
    reviews=[pin(p) for p in ['theory277-hodge-review.json','theory277-solid-review.json',
      'theory277-spectral-review.json','theory277-search-review.json','theory277-integration-review.json']]
    print('PASS new tests, formal source, independent reviews and atlas roundtrip',flush=True)
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory277[WeightedRootMellin]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization',
       '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t277-root-exponent'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','RationalHomology','--given',str(ex/'t273-relations-inputs.json')],
      ['native','--request',str(ex/'t273-relations-request.json'),'--given',str(ex/'t273-relations-inputs.json'),
       '--execute','--goal',str(ex/'t273-relations-goal.json'),'--reviewer','Theory277 main validation',
       '--evidence','changed wrapper on explicit rational chain, not elliptic Chow or solid data','--checker-budget','1']]
    commands.append(['native','--request',str(ex/'t277-root-request.json'),
      '--given',str(ex/'t277-root-inputs.json'),'--execute','--goal',str(ex/'t277-root-goal.json'),
      '--reviewer','Theory277 weighted-root validation','--evidence','supplied Z boundary finite certificate, not analytic execution',
      '--checker-budget','1'])
    outputs=[]
    for i,args in enumerate(commands,1):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        p=f'theory277-validation-command-{i}.json';install(p,json_data(r))
        assert d['backend']=='theory277_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==['1/6','1/6','1/8']
        if args[0]=='interfaces':assert len(d['result']['requests'])==2 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            assert d['result']['library_cards']==87 and d['result']['reviewed_aliases']==72
            assert d['result']['bindings_verified']==0
        outputs.append({'command':args,'receipt':pin(p)})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory277-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    install('theory277-validation.json',json_data({'schema':'Theory277Validation-v1',
      'tests':tests,'formal_receipt':pin('theory277-formal.json'),'current_seven_surfaces_nine_recipes':outputs,
      'independent_reviews':reviews,'atlas_roundtrip':True,'atlas_counts':counts,
      'grammar_count':len(grammar),'coordinate_count':608,'native_rules':80,'native_interfaces':86,'literal_objects':54,
      'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'global_benchmark_discharge':0,'publication':pin('theory277-publication.json'),
      'current_pins':[pin(p) for p in CURRENT.values()],
      'test_scope':'new finite math/solid/search tests and maintained operator tests; no historical math replay',
      'development':'First validation called the exclusive-create Hodge review writer instead of its pure reconstruct function; FileExistsError preserved before any CLI ran. Corrected harness calls reconstruct only. No author artifact changed; prior expensive search not replayed.',
      'search_actual_runs':18,'search_baseline_receipts_reused':0,'search_policy_default_promoted':False,
      'validation_native_positive_checker_calls':2,'automatic_promotions':0}))
    print('Theory277 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        i=1
        while (ROOT/f'theory277-validation-failure-{i}.json').exists():i+=1
        install(f'theory277-validation-failure-{i}.json',json_data({'error':traceback.format_exc(),
          'scope':'preserved harness/validation failure; adjudicate before mathematical interpretation','automatic_promotions':0}))
        raise
