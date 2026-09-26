"""Validate changed endpoints and preserved evidence, not replay old campaigns."""
import json
import os
import subprocess
import sys
import traceback
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    r={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(r))
    return r

def validate():
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory278_live_search_current import CURRENT as PARENT
    from theory279_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory279_native import engine
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory279-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory279-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    counts={c:len(new[c]) for c in cols};assert sum(counts.values())==237364
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44543
    assert sum(r['semantic_executable'] for r in ng[len(og):])==1
    assert read(CURRENT['coordinates'])['target_count']==623
    cat=catalogue();native=engine(cat)
    assert (len(native._rules),len(native._interfaces),len(cat))==(82,88,54)
    formal=read('theory279-formal.json')
    assert formal['returncode']==0 and formal['general_variable_theorems']==3
    assert formal['source']==pin('env-lean/EnvLean/Theory279Core.lean')
    tests=[run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v']),
      run([sys.executable,str(ROOT/'apoly/theory279_auxiliary.py'),'--check'])]
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory279[CharacterKernelProduct]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization',
       '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t279-dynamic-moments'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','CharacterKernelCertificate','--given',str(ex/'t279-kernel-inputs.json')],
      ['native','--request',str(ex/'t273-relations-request.json'),'--given',str(ex/'t273-relations-inputs.json'),
       '--execute','--goal',str(ex/'t273-relations-goal.json'),'--reviewer','Theory279 endpoint validation',
       '--evidence','changed backend on explicit rational chain; not Hodge or solid execution','--checker-budget','1'],
      ['native','--request',str(ex/'t279-kernel-request.json'),'--given',str(ex/'t279-kernel-inputs.json'),
       '--execute','--goal',str(ex/'t279-kernel-goal.json'),'--reviewer','Theory279 endpoint validation',
       '--evidence','supplied integral matrix and kernels; no infinite limit execution','--checker-budget','1']]
    outputs=[]
    for i,args in enumerate(commands,1):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        path=f'theory279-validation-command-{i}.json';install(path,json_data(r))
        assert d['backend']=='theory279_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[16,18]
        if args[0]=='interfaces':assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            assert d['result']['library_cards']==87 and d['result']['reviewed_aliases']==72
            assert d['result']['bindings_verified']==0
        outputs.append({'command':args,'receipt':pin(path)})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory279-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    search=read('theory279-search-adjudication.json');assert (search['reserved_slots'],search['occupied_slots'])==(20,18)
    probes=read('theory279-search-probes.json');assert len(probes['events'])==5
    # Endpoint tests may run alongside independent integration review, but
    # no passing campaign receipt may be emitted without that final review.
    assert (ROOT/'theory279-integration-review.json').is_file()
    reviews=[pin('theory279-'+x+'-review.json') for x in
      ('hodge','solid','spectral','ac','native','search','integration')]
    install('theory279-validation.json',json_data({'schema':'Theory279Validation-v1','tests':tests,
      'independent_reviews':reviews,'formal_receipt':pin('theory279-formal.json'),
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,
      'grammar_count':44543,'coordinate_count':623,'native_rules':82,'native_interfaces':88,'literal_objects':54,
      'all_seven_CLI_surfaces_nine_recipes':outputs,'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'current_pins':[pin(p) for p in CURRENT.values()],'publication':pin('theory279-publication.json'),
      'test_scope':'changed current backend and operator tests; original author experiments and independent mathematical reviews retained, not reexecuted',
      'search_receipt':pin('theory279-search-adjudication.json'),'supplied_probes':pin('theory279-search-probes.json'),
      'validation_native_positive_checker_calls':2,'global_benchmark_discharge':0,'automatic_promotions':0}))
    print('Theory279 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        i=1
        while (ROOT/f'theory279-validation-failure-{i}.json').exists():i+=1
        install(f'theory279-validation-failure-{i}.json',json_data({'error':traceback.format_exc(),
          'scope':'retained validation failure; no silent replay of completed experiment','automatic_promotions':0}))
        raise
