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
    from theory293_live_search_current import CURRENT as PARENT
    from theory294_live_search_current import CURRENT
    from theory294_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory294-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory294-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==read('theory294-publication.json')['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44772
    assert sum(r['semantic_executable'] for r in ng[len(og):])==5
    assert read(CURRENT['coordinates'])['target_count']==778
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(118,124,54)
    install('theory294-validation-structure.json',json_data({'parent_prefixes_preserved':True,
      'atlas_roundtrip':True,'atlas_counts':counts,'grammar':44772,'coordinates':778,
      'native':[118,124,54],'automatic_promotions':0}))
    print('PASS append-only structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory294[ExactMarkedHodgeGerms]'],
      ['query','Curved marked Hodge germ and Fox-H projective period native cycle producer','--limit','4'],
      ['coordinates','--id','coord-t294-mixed-plane-gram'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','SpectralFoldLeakageCertificate','--given',str(ex/'t294-fold-inputs.json')]]
    for tag in ['inverse','period','fold','comparison','heat']:
        commands.append(['native','--request',str(ex/f't294-{tag}-request.json'),
          '--given',str(ex/f't294-{tag}-inputs.json'),'--execute','--goal',str(ex/f't294-{tag}-goal.json'),
          '--reviewer','Theory294 endpoint validation','--evidence','literal supplied guarded receiver; inspect inner status',
          '--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory294-validation-command-{i}.json'
        if (ROOT/path).exists():
            result=read(path);assert result['command']==[sys.executable,cli,*args]
        else:
            result=run([sys.executable,cli,*args]);install(path,json_data(result))
        out=json.loads(result['stdout'])
        assert out['backend']=='theory294_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==[96,96]
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True)
        return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    math=read('theory294-mathematics-tests.json');assert math['exit_code']==0
    reviews=[f'theory294-review-{tag}.json' for tag in ['root','hodge','algebra','circulation','search','publication']]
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
                if key!='initial_review_pins':inspect(value)
        elif type(obj)is list:
            for value in obj:inspect(value)
    for path in reviews:inspect(read(path))
    halo=read('theory294-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    formal=read('theory294-formal.json');assert formal['compile']['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory294Core.lean') and 'sorryAx' not in formal['compile']['stdout']
    probes=read('theory294-native-probes-final.json')
    assert len(probes['events'])==5 and len(probes['hostile_controls'])==10 and len(probes['feedback'])==4
    assert probes['source_record_bindings']==0
    install('theory294-validation.json',json_data({'schema':'Theory294Validation-v1',
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,'grammar_count':44772,
      'coordinate_count':778,'native_rules':118,'native_interfaces':124,'literal_objects':54,
      'commands':outputs,'operator_tests':operator,'mathematics_tests':math,'finite_receiver_tests':'included in Theory294 test discovery',
      'independent_reviews':[pin(p) for p in reviews],'reviewed_pin_occurrences_checked':len(checked),
      'formal':pin('theory294-formal.json'),'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'automatic_promotions':0,'global_benchmark_discharge':0,'publication':pin('theory294-publication.json')}))
    print('Theory294 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory294-validation-failure-{n}.json').exists():n+=1
        install(f'theory294-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
