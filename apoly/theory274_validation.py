"""Changed current operator, new proof kernels and exact publication roundtrip."""
import json
import os
import subprocess
import sys
import traceback
from theory257_adjudication import ROOT, install, json_data, file_sha

def read(p): return json.loads((ROOT/p).read_text())
def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,
                     env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    row={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode: raise RuntimeError(json.dumps(row))
    return row

def validate():
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory274_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory270_search import engine
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory274-search-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory274-search-manual-snapshot.md').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    assert len(grammar)==44497 and read(CURRENT['coordinates'])['target_count']==587
    cat=catalogue();native=engine(cat)
    assert(len(native._rules),len(native._interfaces),len(cat))==(79,85,54)
    tests=[run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory274_*.py','-v']),
           run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v']),
           run([sys.executable,str(ROOT/'apoly/theory274_auxiliary.py'),'--check'])]
    formal=read('theory274-formal.json')
    assert formal['returncode']==0 and formal['source']==pin('env-lean/EnvLean/Theory274Core.lean')
    assert formal['general_variable_theorems']==5 and not formal['contains_sorry']
    assert read('theory274-mellin-corrigendum-approval.json')['corrected_source_sha256']==file_sha(ROOT/'theory274-mellin.md')
    assert read('theory274-solid.json')['pins']['theory274-solid.md']==file_sha(ROOT/'theory274-solid.md')
    print('PASS new tests, formal source and delta roundtrip',flush=True)
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory274[CompactQNullFactorization]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization',
       '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t274-hodge'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','RationalHomology','--given',str(ex/'t273-relations-inputs.json')],
      ['native','--request',str(ex/'t273-relations-request.json'),'--given',str(ex/'t273-relations-inputs.json'),
       '--execute','--goal',str(ex/'t273-relations-goal.json'),'--reviewer','Theory274 main validation',
       '--evidence','changed wrapper on explicit rational chain; not octic Chow data','--checker-budget','1']]
    outputs=[]
    for i,args in enumerate(commands,1):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        path=f'theory274-validation-command-{i}.json';install(path,json_data(r))
        assert d['backend']=='theory274_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='grammar': assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates': assert d['result']['matches'][0]['declaration']['values']==[8]
        if args[0]=='interfaces':
            assert len(d['result']['requests'])==2 and d['result']['checker_calls']==0
        if args[0]=='native': assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            p=d['result'];assert p['library_cards']==87 and p['reviewed_aliases']==72
            assert len(p['portfolio'])<=8 and p['bindings_verified']==0
        outputs.append({'command':args,'receipt':pin(path)})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory274-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    reviews=[pin(p) for p in ['theory274-hodge-independent-review.json','theory274-solid-independent-review.json',
      'theory274-mellin-review.json','theory274-mellin-corrigendum-approval.json','theory274-ac-independent-review.json',
      'theory274-integration-review.json','theory274-wave36-adjudication.json']]
    install('theory274-validation.json',json_data({
      'schema':'Theory274Validation-v1','tests':tests,'formal_receipt':pin('theory274-formal.json'),
      'current_seven_surfaces_eight_recipes':outputs,'independent_reviews':reviews,
      'atlas_roundtrip':True,'grammar_count':len(grammar),'coordinate_count':587,
      'native_rules':79,'native_interfaces':85,'literal_objects':54,
      'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'global_benchmark_discharge':0,'publication':pin('theory274-publication.json'),
      'current_pins':[pin(p) for p in CURRENT.values()],
      'AC_accounting':{'frozen_experiment_and_initial_replay':58106,'separate_independent_review_replay':344,
        'total':58450,'aggregate_unit_tests':'mock-only; zero native moves','full_experiment_replayed':False},
      'test_scope':'18 new tests and 11 maintained operator tests; finite algebra, not analytic proof by computation',
      'development':'One earlier 18-test main smoke and reviewer finite tests passed. Lean had a corrected development failure then clean compiles. This validation checks its exact source receipt rather than recompiling.',
      'validation_native_positive_checker_calls':1,'automatic_promotions':0}))
    print('Theory274 validation complete',flush=True)

if __name__=='__main__':
    try: validate()
    except Exception:
        i=1
        while (ROOT/f'theory274-validation-failure-{i}.json').exists():i+=1
        install(f'theory274-validation-failure-{i}.json',json_data({'error':traceback.format_exc(),
           'scope':'validation/harness failure retained; inspect before mathematical interpretation','automatic_promotions':0}))
        raise
