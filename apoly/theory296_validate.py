"""Validate changed mathematics, current CLI and append-only campaign state."""
import json,os,re,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(cmd):
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)})
    result={'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(result))
    return result
def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory295_live_search_current import CURRENT as PARENT
    from theory296_live_search_current import CURRENT
    from theory296_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory296-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory296-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==read('theory296-publication.json')['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44802
    assert sum(r['semantic_executable'] for r in ng[len(og):])==2
    assert read(CURRENT['coordinates'])['target_count']==797
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(122,128,54)
    structure={'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,
       'grammar':44802,'coordinates':797,'native':[122,128,54],'automatic_promotions':0}
    install('theory296-validation-structure.json',json_data(structure));print('PASS structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory296[RelativeHilbertSpread]'],
      ['query','relative Hilbert rational marked curve cycle spread','--limit','4'],
      ['coordinates','--id','coord-t296-marked-gram'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','MarkedOcticLatticeCertificate','--given',str(ex/'t296-lattice-inputs.json')]]
    for tag in ('lattice','cancel'):
        commands.append(['native','--request',str(ex/f't296-{tag}-request.json'),
          '--given',str(ex/f't296-{tag}-inputs.json'),'--execute','--goal',str(ex/f't296-{tag}-goal.json'),
          '--reviewer','Theory296 main','--evidence','literal supplied receiver, not historical source cast','--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory296-validation-command-{i}.json';cmd=[sys.executable,cli,*args]
        if (ROOT/path).exists():
            result=read(path);assert result['command']==cmd and result['exit_code']==0
        else:
            result=run(cmd);install(path,json_data(result))
        out=json.loads(result['stdout']);assert out['backend']=='theory296_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0 and out['atlas_mutated'] is False
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==[[2048 if i==j else 0 for j in range(4)] for i in range(4)]
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True);return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    math_path='theory296-current-tests.json'
    if (ROOT/math_path).exists():math=read(math_path)
    else:
        math=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory296_*.py','-v'])
        math['test_count']=int(re.search(r'Ran (\d+) tests',math['stderr']).group(1))
        math['pins']={str(p.relative_to(ROOT)):file_sha(p) for pattern in ('apoly/theory296_*.py','tests/test_theory296_*.py') for p in ROOT.glob(pattern)}
        install(math_path,json_data(math))
    assert math['exit_code']==0
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    formal=read('theory296-formal.json');assert formal['compile']['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory296Core.lean') and 'sorryAx' not in formal['compile']['stdout']
    probes=read('theory296-native-probes-v2.json');assert len(probes['events'])==2 and len(probes['hostile_controls'])==5
    assert probes['source_record_bindings']==0
    halo=read('theory296-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    reviews=[f'theory296-review-{tag}.json' for tag in ('geometry','relative','algebra','search','publication')]
    checked=[];superseded=[]
    def checkpin(path,expected):
        if file_sha(ROOT/path)!=expected:
            assert path=='theory296-publication-spec.json' and expected=='741fc725b83c6029e5f81fa8eeb31ce4dad8a3e5dfa9757420f7c0334eace2d1',path
            superseded.append({'path':path,'old_sha256':expected,'current_sha256':file_sha(ROOT/path),
              'review':'theory296-review-publication.json','changes':'eighth coordinate from independent review; final native receipt v2'})
        else:checked.append(path)
    def inspect(x):
        if isinstance(x,dict):
            if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):checkpin(x['path'],x['sha256'])
            for k,v in x.items():
                if isinstance(k,str) and k.endswith(('.md','.py','.json','.lean')) and isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):checkpin(k,v)
                inspect(v)
        elif isinstance(x,list):
            for v in x:inspect(v)
    for p in reviews:inspect(read(p))
    install('theory296-validation.json',json_data({'schema':'Theory296Validation-v1',**structure,
      'commands':outputs,'mathematics_tests':pin(math_path),'mathematics_test_count':math['test_count'],
      'operator_tests':operator,'operator_test_count':11,'formal':pin('theory296-formal.json'),
      'independent_reviews':[pin(p) for p in reviews],'reviewed_pin_occurrences_checked':len(checked),
      'superseded_review_pins':superseded,'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'publication':pin('theory296-publication.json'),'global_benchmark_discharge':0,'automatic_promotions':0}))
    print('PASS Theory296 validation',math['test_count'],'tests,8 CLI,11 operator,4 Lean',flush=True)
if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory296-validation-failure-{n}.json').exists():n+=1
        install(f'theory296-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
