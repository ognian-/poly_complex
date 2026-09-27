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
    from theory287_live_search_current import CURRENT as PARENT
    from theory288_live_search_current import CURRENT
    from theory288_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory288-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory288-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==dict(nodes=27686,edges=29668,higher_cells=5810,proof_routes=169475,residual_signatures=5423)
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44654
    assert sum(r['semantic_executable'] for r in ng[len(og):])==2
    assert read(CURRENT['coordinates'])['target_count']==702
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(94,100,54)
    install('theory288-validation-structure.json',json_data({'parent_prefixes_preserved':True,'atlas_roundtrip':True,
      'atlas_counts':counts,'grammar':44654,'coordinates':702,'native':[94,100,54],'automatic_promotions':0}))
    print('PASS append-only structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory288[ActualNearbyPeriod]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization','--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t288-actual-real-plane'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','ShiftedGammaContourCertificate','--given',str(ex/'t288-contour-inputs.json')],
      ['native','--request',str(ex/'t284-frame-request.json'),'--given',str(ex/'t284-frame-inputs.json'),
       '--execute','--goal',str(ex/'t284-frame-goal.json'),'--reviewer','Theory288 endpoint validation',
       '--evidence','changed backend inherited framed response only','--checker-budget','1'],
      ['native','--request',str(ex/'t288-contour-request.json'),'--given',str(ex/'t288-contour-inputs.json'),
       '--execute','--goal',str(ex/'t288-contour-goal.json'),'--reviewer','Theory288 endpoint validation',
       '--evidence','literal shifted Gamma analytic contour, not general Fox-H','--checker-budget','1'],
      ['native','--request',str(ex/'t288-path-request.json'),'--given',str(ex/'t288-path-inputs.json'),
       '--execute','--goal',str(ex/'t288-path-goal.json'),'--reviewer','Theory288 endpoint validation',
       '--evidence','literal central dual-number path projective diagnostic','--checker-budget','1']]
    def check(task):
        i,args=task;p=f'theory288-validation-command-{i}.json'
        if (ROOT/p).exists():
            r=read(p);assert r['command']==[sys.executable,cli,*args]
        else:
            r=run([sys.executable,cli,*args]);install(p,json_data(r))
        d=json.loads(r['stdout']);assert d['backend']=='theory288_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[2,0]
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
        print('PASS CLI',args[0],flush=True)
        return pin(p)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    tests=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    new_tests=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory288*.py','-v'])
    halo=read('theory288-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    formal=read('theory288-formal.json');assert formal['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory288Core.lean')
    assert len(read('theory288-native-probes.json')['events'])==6
    reviews=[pin(p) for p in ['theory288-main-integration.md','theory288-review-spectral.md','theory288-review-mellin.md','theory288-review-ac.json','theory288-review-search.md','theory288-review-hodge.md','theory288-review-solid-differentials.md']]
    install('theory288-validation.json',json_data({'schema':'Theory288Validation-v1',
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,'grammar_count':44654,
      'coordinate_count':702,'native_rules':94,'native_interfaces':100,'literal_objects':54,
      'commands':outputs,'operator_tests':tests,'new_tests':new_tests,'independent_reviews':reviews,'formal':pin('theory288-formal.json'),
      'configuration_snapshot_matches':True,'manual_snapshot_matches':True,'automatic_promotions':0,
      'global_benchmark_discharge':0,'publication':pin('theory288-publication.json')}))
    print('Theory288 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory288-validation-failure-{n}.json').exists():n+=1
        install(f'theory288-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
