"""Changed-endpoint validation, independent review pins, append-only roundtrip."""
import json,os,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    proc=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)})
    result={'command':args,'returncode':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr}
    if proc.returncode:raise RuntimeError(json.dumps(result))
    return result

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory292_live_search_current import CURRENT as PARENT
    from theory293_live_search_current import CURRENT
    from theory293_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory293-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory293-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==read('theory293-publication.json')['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44750
    assert sum(r['semantic_executable'] for r in ng[len(og):])==4
    assert read(CURRENT['coordinates'])['target_count']==765
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(113,119,54)
    install('theory293-validation-structure.json',json_data({'parent_prefixes_preserved':True,
      'atlas_roundtrip':True,'atlas_counts':counts,'grammar':44750,'coordinates':765,
      'native':[113,119,54],'automatic_promotions':0}))
    print('PASS append-only structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory293[SpecialFibreHodgeGeneration]'],
      ['query','Fermat special fibre Hodge cycles and native circulation fold lifting','--limit','4'],
      ['coordinates','--id','coord-t293-special-hodge-profile'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','NativeFoldLiftCertificate','--given',str(ex/'t293-fold-inputs.json')]]
    for tag in ['fold','heat','cycles','comparison']:
        commands.append(['native','--request',str(ex/f't293-{tag}-request.json'),
          '--given',str(ex/f't293-{tag}-inputs.json'),'--execute','--goal',str(ex/f't293-{tag}-goal.json'),
          '--reviewer','Theory293 endpoint validation','--evidence','literal supplied guarded receiver; inspect inner status',
          '--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory293-validation-command-{i}.json'
        if (ROOT/path).exists():
            result=read(path);assert result['command']==[sys.executable,cli,*args]
        else:
            result=run([sys.executable,cli,*args]);install(path,json_data(result))
        out=json.loads(result['stdout'])
        assert out['backend']=='theory293_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==[24,4,2,2]
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True)
        return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    math=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory293*.py','-v'])
    reviews=[f'theory293-review-{tag}.json' for tag in ['root','hodge','fillers','coherence','aux','publication']]
    checked=[]
    def inspect(obj):
        if type(obj)is dict:
            if type(obj.get('path'))is str and type(obj.get('sha256'))is str:
                p=ROOT/obj['path']
                assert p.is_file(),str(p)
                assert file_sha(p)==obj['sha256'],str(p)
                checked.append(obj['path'])
            for key,value in obj.items():
                if (type(key)is str and key.endswith(('.md','.py','.json','.lean'))
                    and type(value)is str and len(value)==64
                    and all(c in '0123456789abcdef' for c in value)):
                    assert (ROOT/key).is_file(),key
                    actual=file_sha(ROOT/key)
                    assert actual==value,key
                    checked.append(key)
                inspect(value)
        elif type(obj)is list:
            for value in obj:inspect(value)
    for path in reviews:inspect(read(path))
    halo=read('theory293-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    formal=read('theory293-formal.json');assert formal['exit_code']==0 and len(formal['theorems'])==3
    assert formal['source']==pin('env-lean/EnvLean/Theory293Core.lean') and 'sorryAx' not in formal['stdout']
    probes=read('theory293-native-probes.json')
    assert len(probes['events'])==4 and len(probes['hostile_controls'])==8 and len(probes['feedback'])==3
    assert probes['source_record_bindings']==0
    install('theory293-validation.json',json_data({'schema':'Theory293Validation-v1',
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,'grammar_count':44750,
      'coordinate_count':765,'native_rules':113,'native_interfaces':119,'literal_objects':54,
      'commands':outputs,'operator_tests':operator,'mathematics_tests':math,'finite_receiver_tests':'included in Theory293 test discovery',
      'independent_reviews':[pin(p) for p in reviews],'reviewed_pin_occurrences_checked':len(checked),
      'formal':pin('theory293-formal.json'),'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'automatic_promotions':0,'global_benchmark_discharge':0,'publication':pin('theory293-publication.json')}))
    print('Theory293 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory293-validation-failure-{n}.json').exists():n+=1
        install(f'theory293-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise

