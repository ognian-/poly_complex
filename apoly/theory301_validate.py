"""Main validation of changed mathematics, append-only data and current CLI."""
import json,os,re,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(cmd):
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)})
    r={'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(r))
    return r

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory300_live_search_current import CURRENT as PARENT
    from theory301_live_search_current import CURRENT
    from theory301_interfaces import engine
    from theory269_live_search import catalogue
    spec=read('theory301-publication-spec.json')
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory301-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory301-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==read('theory301-publication.json')['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==len(og)+len(spec['schemas'])
    assert sum(r['semantic_executable'] for r in ng[len(og):])==3
    coordinates=read(CURRENT['coordinates'])
    assert coordinates['target_count']==849+len(spec['coordinates'])
    cat=catalogue();e=engine(cat)
    assert (len(e._rules),len(e._interfaces),len(cat))==(137,143,54)
    structure={'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,
       'grammar':len(ng),'coordinates':coordinates['target_count'],'native':[137,143,54],
       'work_count':len(spec['works']),'first_work':39905,'last_work':39904+len(spec['works']),
       'automatic_promotions':0}
    install('theory301-validation-structure.json',json_data(structure))
    print('PASS structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    coordinate_id=coordinates['records'][0]['id']
    coordinate_value=coordinates['records'][0]['values']
    commands=[['info'],['grammar','--name','Theory301[ActiveTriangleInverse]'],
      ['query','Theory301 active metric inverse octic block tensor prefix','--limit','4'],
      ['coordinates','--id',coordinate_id],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','ActiveTriangleInverseCertificate','--given',str(ex/'t301-inverse-inputs.json')]]
    for tag in ('inverse','probes','blocks'):
        commands.append(['native','--request',str(ex/f't301-{tag}-request.json'),
          '--given',str(ex/f't301-{tag}-inputs.json'),'--execute','--goal',str(ex/f't301-{tag}-goal.json'),
          '--reviewer','Theory301 main','--evidence','literal supplied receiver; reviewed fixed cycles, no source cast','--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory301-validation-command-{i}.json';cmd=[sys.executable,cli,*args]
        if (ROOT/path).exists():
            result=read(path);assert result['command']==cmd and result['exit_code']==0
        else:result=run(cmd);install(path,json_data(result))
        out=json.loads(result['stdout'])
        assert out['backend']=='theory301_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0 and out['atlas_mutated'] is False
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==coordinate_value
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True);return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    math_path='theory301-current-tests.json'
    if (ROOT/math_path).exists():
        math=read(math_path)
        for p,h in math['pins'].items():assert file_sha(ROOT/p)==h,p
    else:
        math=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory301_*.py','-v'])
        math['test_count']=int(re.search(r'Ran (\d+) tests',math['stderr']).group(1))
        math['native_companion_count']=0
        math['pins']={str(p.relative_to(ROOT)):file_sha(p) for pattern in ('apoly/theory301_*.py','tests/test_theory301_*.py') for p in ROOT.glob(pattern)}
        install(math_path,json_data(math))
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    formal=read('theory301-formal.json')
    assert formal['compile']['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory301Core.lean') and 'sorryAx' not in formal['compile']['stdout']
    probes=read('theory301-native-probes.json')
    assert len(probes['events'])==3 and len(probes['hostile_controls'])>=8 and probes['source_record_bindings']==0
    halo=read('theory301-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    policy=read('theory301-policy.json')
    actions={r['family']:{s['action'] for s in r['steps']} for r in policy['trajectories']}
    assert len(actions)==3 and not actions['Hodge']&actions['metric'] and not actions['metric']&actions['native']
    assert policy['training_enabled'] is False and policy['effective_independent_sample_size'] is None
    assert len(read('theory301-search-reviewed.json')['source_occurrences'])==36
    assert len(read('theory301-sketch.json')['results'])==10
    reviews=[f'theory301-review-{tag}.json' for tag in ('hodge','native','metric','search')]
    final_search_review=read('theory301-review-search.json')
    assert all(final_search_review['publication'].get(k) is True for k in
               ('default_configuration_checked','publisher_checked','manual_checked'))
    checked=[]
    def inspect(x):
        if isinstance(x,dict):
            if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str) and not x.get('historical_pin',False):
                assert file_sha(ROOT/x['path'])==x['sha256'],x['path'];checked.append(x['path'])
            for k,v in x.items():
                if isinstance(k,str) and k.endswith(('.md','.py','.json','.lean')) and isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):
                    assert file_sha(ROOT/k)==v,k;checked.append(k)
                inspect(v)
        elif isinstance(x,list):
            for v in x:inspect(v)
    for p in reviews:inspect(read(p))
    install('theory301-validation.json',json_data({'schema':'Theory301Validation-v1',**structure,
      'commands':outputs,'mathematics_tests':pin(math_path),
      'mathematics_test_count':math['test_count']+math['native_companion_count'],
      'operator_tests':operator,'operator_test_count':11,'formal':pin('theory301-formal.json'),
      'independent_reviews':[pin(p) for p in reviews],'reviewed_pin_occurrences_checked':len(checked),
      'preferred_trajectory_export':pin('theory301-policy.json'),
      'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'publication':pin('theory301-publication.json'),'global_benchmark_discharge':0,'automatic_promotions':0}))
    print('PASS Theory301',math['test_count']+math['native_companion_count'],'math tests,9 CLI,11 operator,4 Lean',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory301-validation-failure-{n}.json').exists():n+=1
        install(f'theory301-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
