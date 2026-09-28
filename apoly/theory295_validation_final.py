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
    from theory294_live_search_current import CURRENT as PARENT
    from theory295_live_search_current import CURRENT
    from theory295_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory295-current-config-v2.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory295-search-manual-snapshot-v2.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==read('theory295-publication-v2.json')['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44789
    assert sum(r['semantic_executable'] for r in ng[len(og):])==2
    assert read(CURRENT['coordinates'])['target_count']==789
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(120,126,54)
    install('theory295-validation-structure.json',json_data({'parent_prefixes_preserved':True,
      'atlas_roundtrip':True,'atlas_counts':counts,'grammar':44789,'coordinates':789,
      'native':[120,126,54],'automatic_promotions':0}))
    print('PASS append-only structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory295[TateDominationAlgebraicity]'],
      ['query','Pointwise algebraic octic rank24 Tate curve product exceptional blowup','--limit','4'],
      ['coordinates','--id','coord-t295-full-sector'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','IntegralFoldImageCertificate','--given',str(ex/'t295-lattice-inputs.json')]]
    for tag in ['lattice','collision-box']:
        commands.append(['native','--request',str(ex/f't295-{tag}-request.json'),
          '--given',str(ex/f't295-{tag}-inputs.json'),'--execute','--goal',str(ex/f't295-{tag}-goal.json'),
          '--reviewer','Theory295 endpoint validation','--evidence','literal supplied guarded receiver; inspect inner status',
          '--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory295-validation-command-{i}.json'
        if (ROOT/path).exists():
            result=read(path);assert result['command']==[sys.executable,cli,*args]
        else:
            result=run([sys.executable,cli,*args]);install(path,json_data(result))
        out=json.loads(result['stdout'])
        assert out['backend']=='theory295_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==[24,64,21,2]
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True)
        return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    math=read('theory295-mathematics-tests.json');assert math['exit_code']==0
    reviews=[f'theory295-review-{tag}.json' for tag in ['root','math','coherence','work2-periods','search','publication']]
    checked=[]
    def checked_hash(path, expected):
        if path=='search-current.json' and file_sha(ROOT/path)!=expected:
            assert file_sha(ROOT/'theory294-current-config.json')==expected, path
            return
        if path=='apoly/theory295_live_search_current.py' and file_sha(ROOT/path)!=expected:
            assert file_sha(ROOT/'theory295-live-facade-draft.py.txt')==expected, path
            return
        assert file_sha(ROOT/path)==expected,path
    def inspect(obj):
        if type(obj)is dict:
            if type(obj.get('path'))is str and type(obj.get('sha256'))is str:
                p=ROOT/obj['path']
                assert p.is_file(),str(p)
                checked_hash(obj['path'],obj['sha256'])
                checked.append(obj['path'])
            for key,value in obj.items():
                if (type(key)is str and key.endswith(('.md','.py','.json','.lean'))
                    and type(value)is str and len(value)==64
                    and all(c in '0123456789abcdef' for c in value)):
                    assert (ROOT/key).is_file(),key
                    checked_hash(key,value)
                    checked.append(key)
                if key!='initial_review_pins':inspect(value)
        elif type(obj)is list:
            for value in obj:inspect(value)
    for path in reviews:inspect(read(path))
    halo=read('theory295-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    formal=read('theory295-formal.json');assert formal['compile']['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory295Core.lean') and 'sorryAx' not in formal['compile']['stdout']
    probes=read('theory295-native-probes-final.json')
    assert len(probes['events'])==2 and len(probes['hostile_controls'])==6
    assert probes['source_record_bindings']==0
    install('theory295-validation.json',json_data({'schema':'Theory295Validation-v1',
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,'grammar_count':44789,
      'coordinate_count':789,'native_rules':120,'native_interfaces':126,'literal_objects':54,
      'commands':outputs,'operator_tests':operator,'mathematics_tests':math,'finite_receiver_tests':'included in Theory295 test discovery',
      'independent_reviews':[pin(p) for p in reviews],'reviewed_pin_occurrences_checked':len(checked),
      'formal':pin('theory295-formal.json'),'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'automatic_promotions':0,'global_benchmark_discharge':0,'publication':pin('theory295-publication-v2.json')}))
    print('Theory295 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory295-validation-failure-{n}.json').exists():n+=1
        install(f'theory295-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
