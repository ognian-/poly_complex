"""Validate the changed current endpoint and append-only publication."""
import json,os,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    r={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(r))
    return r

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory288_live_search_current import CURRENT as PARENT
    from theory289_live_search_current import CURRENT
    from theory289_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory289-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory289-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==dict(nodes=27706,edges=29699,higher_cells=5814,proof_routes=169486,residual_signatures=5434)
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44670
    assert sum(r['semantic_executable'] for r in ng[len(og):])==2
    assert read(CURRENT['coordinates'])['target_count']==710
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(96,102,54)
    install('theory289-validation-structure.json',json_data({'parent_prefixes_preserved':True,'atlas_roundtrip':True,
      'atlas_counts':counts,'grammar':44670,'coordinates':710,'native':[96,102,54],'automatic_promotions':0}))
    print('PASS append-only structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory289[ActualOppositePeriod]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization','--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t289-actual-complex-plane'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','UnequalGammaContourCertificate','--given',str(ex/'t289-contour-inputs.json')],
      ['native','--request',str(ex/'t284-frame-request.json'),'--given',str(ex/'t284-frame-inputs.json'),
       '--execute','--goal',str(ex/'t284-frame-goal.json'),'--reviewer','Theory289 endpoint validation',
       '--evidence','changed backend inherited framed response only','--checker-budget','1'],
      ['native','--request',str(ex/'t289-contour-request.json'),'--given',str(ex/'t289-contour-inputs.json'),
       '--execute','--goal',str(ex/'t289-contour-goal.json'),'--reviewer','Theory289 endpoint validation',
       '--evidence','literal unequal Gamma contour transfer, not individual values','--checker-budget','1'],
      ['native','--request',str(ex/'t289-extension-request.json'),'--given',str(ex/'t289-extension-inputs.json'),
       '--execute','--goal',str(ex/'t289-extension-goal.json'),'--reviewer','Theory289 endpoint validation',
       '--evidence','literal noncentral square-zero extension diagnostic','--checker-budget','1']]
    def check(task):
        i,args=task;p=f'theory289-validation-command-{i}.json'
        if (ROOT/p).exists():
            r=read(p);assert r['command']==[sys.executable,cli,*args]
        else:
            r=run([sys.executable,cli,*args]);install(p,json_data(r))
        d=json.loads(r['stdout']);assert d['backend']=='theory289_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[2,0]
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
        print('PASS CLI',args[0],flush=True)
        return pin(p)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    tests=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    new_tests=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory289*.py','-v'])
    halo=read('theory289-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    formal=read('theory289-formal.json');assert formal['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory289Core.lean')
    assert len(read('theory289-native-probes.json')['events'])==6
    reviews=[pin(p) for p in ['theory289-main-integration.md','theory289-review-hodge.md','theory289-review-hodge-v2.json','theory289-review-solid.md','theory289-review-solid.json']]
    install('theory289-validation.json',json_data({'schema':'Theory289Validation-v1',
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,'grammar_count':44670,
      'coordinate_count':710,'native_rules':96,'native_interfaces':102,'literal_objects':54,
      'commands':outputs,'operator_tests':tests,'new_tests':new_tests,'independent_reviews':reviews,'formal':pin('theory289-formal.json'),
      'configuration_snapshot_matches':True,'manual_snapshot_matches':True,'automatic_promotions':0,
      'global_benchmark_discharge':0,'publication':pin('theory289-publication.json')}))
    print('Theory289 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory289-validation-failure-{n}.json').exists():n+=1
        install(f'theory289-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
