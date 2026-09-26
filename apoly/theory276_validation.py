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
    assert (ROOT/'theory276-integration-review.json').is_file(), 'Await completed independent review before validation'
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory276_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory270_search import engine
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory276-search-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory276-search-manual-snapshot.md').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    counts={c:len(atlas[c]) for c in ['nodes','edges','higher_cells','proof_routes','residual_signatures']}
    assert sum(counts.values())==237154
    assert len(grammar)==44515 and read(CURRENT['coordinates'])['target_count']==600
    cat=catalogue();native=engine(cat)
    assert (len(native._rules),len(native._interfaces),len(cat))==(79,85,54)
    tests=[run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory276_*.py','-v']),
      run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v']),
      run([sys.executable,str(ROOT/'apoly/theory276_auxiliary.py'),'--check']),
      run([sys.executable,str(ROOT/'apoly/theory276_spectral.py'),'--check']),
      run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),
           '-p','theory276_spectral_review.py','-v']),
      run([sys.executable,str(ROOT/'apoly/theory276_hodge.py')]),
      run([sys.executable,str(ROOT/'apoly/theory276_hodge_review.py')]),
      run([sys.executable,str(ROOT/'apoly/theory276_solid_review.py')])]
    formal=read('theory276-formal.json')
    assert formal['returncode']==0 and formal['general_variable_theorems']==4
    assert formal['source']==pin('env-lean/EnvLean/Theory276Core.lean')
    reviews=[pin(p) for p in ['theory276-hodge-review.json','theory276-solid-review.json',
      'theory276-spectral-review.json','theory276-search-review.json','theory276-integration-review.json']]
    print('PASS new tests, formal source, independent reviews and atlas roundtrip',flush=True)
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory276[RootIncidenceMellin]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization',
       '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t276-root-exponent'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','RationalHomology','--given',str(ex/'t273-relations-inputs.json')],
      ['native','--request',str(ex/'t273-relations-request.json'),'--given',str(ex/'t273-relations-inputs.json'),
       '--execute','--goal',str(ex/'t273-relations-goal.json'),'--reviewer','Theory276 main validation',
       '--evidence','changed wrapper on explicit rational chain, not elliptic Chow or solid data','--checker-budget','1']]
    outputs=[]
    for i,args in enumerate(commands,1):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        p=f'theory276-validation-command-{i}.json';install(p,json_data(r))
        assert d['backend']=='theory276_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==['1/2','1/3','1/4','1/5']
        if args[0]=='interfaces':assert len(d['result']['requests'])==2 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            assert d['result']['library_cards']==87 and d['result']['reviewed_aliases']==72
            assert d['result']['bindings_verified']==0
        outputs.append({'command':args,'receipt':pin(p)})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory276-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    install('theory276-validation.json',json_data({'schema':'Theory276Validation-v1',
      'tests':tests,'formal_receipt':pin('theory276-formal.json'),'current_seven_surfaces_eight_recipes':outputs,
      'independent_reviews':reviews,'atlas_roundtrip':True,'atlas_counts':counts,
      'grammar_count':len(grammar),'coordinate_count':600,'native_rules':79,'native_interfaces':85,'literal_objects':54,
      'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'global_benchmark_discharge':0,'publication':pin('theory276-publication.json'),
      'current_pins':[pin(p) for p in CURRENT.values()],
      'test_scope':'new finite math/solid/search tests and maintained operator tests; no historical math replay',
      'development':'Only new companion checks and changed endpoint surfaces; prior expensive search not replayed.',
      'search_actual_runs':21,'search_baseline_receipts_reused':0,'search_policy_default_promoted':False,
      'validation_native_positive_checker_calls':1,'automatic_promotions':0}))
    print('Theory276 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        i=1
        while (ROOT/f'theory276-validation-failure-{i}.json').exists():i+=1
        install(f'theory276-validation-failure-{i}.json',json_data({'error':traceback.format_exc(),
          'scope':'preserved harness/validation failure; adjudicate before mathematical interpretation','automatic_promotions':0}))
        raise
