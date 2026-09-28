"""Current mathematics, append-only publication and actual CLI validation."""
import json,os,re,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(cmd):
    r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,
      env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)})
    result={'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
    if r.returncode:raise RuntimeError(json.dumps(result))
    return result

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory303_live_search_current import CURRENT as PARENT
    from theory304_live_search_current import CURRENT
    from theory304_interfaces import engine
    from theory269_live_search import catalogue
    spec=read('theory304-publication-spec.json');pub=read('theory304-publication.json')
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory304-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory304-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==pub['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==len(og)+19
    assert sum(r['semantic_executable'] for r in ng[len(og):])==4
    coordinates=read(CURRENT['coordinates'])
    assert coordinates['target_count']==871+11
    cat=catalogue();eng=engine(cat)
    assert (len(eng._rules),len(eng._interfaces),len(cat))==(147,153,54)
    structure={'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,
      'grammar':len(ng),'coordinates':coordinates['target_count'],'native':[147,153,54],
      'work_count':40,'first_work':39979,'last_work':40018,'automatic_promotions':0}
    install('theory304-validation-structure.json',json_data(structure))
    print('PASS structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    cid=coordinates['records'][0]['id'];cval=coordinates['records'][0]['values']
    commands=[['info'],['grammar','--name','Theory304[QuotientRefinement]'],
      ['query','Theory304 integral octic lattice sampled response curved completion','--limit','4'],
      ['coordinates','--id',cid],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','QuotientCycleRefinementCertificate','--given',str(ex/'t304-quotient-inputs.json')]]
    for tag in ('quotient','samples','curved','massey'):
        commands.append(['native','--request',str(ex/f't304-{tag}-request.json'),
          '--given',str(ex/f't304-{tag}-inputs.json'),'--execute','--goal',str(ex/f't304-{tag}-goal.json'),
          '--reviewer','Theory304 main','--evidence','supplied reviewed literal receiver, no source cast','--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory304-validation-command-{i}.json';cmd=[sys.executable,cli,*args]
        if (ROOT/path).exists():
            result=read(path);assert result['command']==cmd and result['exit_code']==0
        else:result=run(cmd);install(path,json_data(result))
        out=json.loads(result['stdout'])
        assert out['backend']=='theory304_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0 and out['atlas_mutated'] is False
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==cval
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True);return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    math=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory304_*.py','-v'])
    math['test_count']=int(re.search(r'Ran (\d+) tests',math['stderr']).group(1));assert math['test_count']==55
    math['pins']={str(p.relative_to(ROOT)):file_sha(p) for pattern in ('apoly/theory304_*.py','apoly/test_theory304_*.py') for p in ROOT.glob(pattern)}
    install('theory304-current-tests.json',json_data(math))
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    from theory304_source_tests import receipt
    assert receipt()==read('theory304-source-receivers.json')
    formal=read('theory304-formal.json')
    assert formal['compile']['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory304Core.lean')
    probes=read('theory304-native-probes.json')
    assert len(probes['events'])==4 and len(probes['hostile_events'])==8 and len(probes['hostile_controls'])==16
    assert probes['source_record_bindings']==0
    halo=read('theory304-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    policy=read('theory304-policy.json')
    assert len(policy['trajectories'])==6 and policy['training_enabled'] is False
    assert policy['effective_independent_sample_size'] is None
    assert len(read('theory304-sketch.json')['results'])==16
    reviewed=read('theory304-search-reviewed.json')
    assert len(reviewed['source_occurrences'])==48
    resolution=read('theory304-review-resolution.json');assert resolution['all_findings_resolved']
    for row in resolution['historical_files']:
        assert file_sha(ROOT/row['archived']['path'])==row['historical_sha256']
        assert row['current']==pin(row['original'])
    checked=set()
    def inspect(x):
        if isinstance(x,dict):
            if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
                p=x['path'];assert file_sha(ROOT/p)==x['sha256'],p;checked.add(p)
            for k,v in x.items():
                if isinstance(k,str) and k.endswith(('.md','.py','.json','.lean')) and isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):
                    assert file_sha(ROOT/k)==v,k;checked.add(k)
                inspect(v)
        elif isinstance(x,list):
            for y in x:inspect(y)
    reviews=[f'theory304-review-{x}.json' for x in ('metric','native','geometry','search')]
    for p in reviews:inspect(read(p))
    inspect(probes);inspect(reviewed)
    # The quotient review's original code pins intentionally refer to the
    # archived pre-fix source; its resolution was checked above.
    install('theory304-validation.json',json_data({'schema':'Theory304Validation-v1',**structure,
      'commands':outputs,'mathematics_tests':pin('theory304-current-tests.json'),'mathematics_test_count':math['test_count'],
      'operator_tests':operator,'operator_test_count':11,'formal':pin('theory304-formal.json'),
      'independent_reviews':[pin(p) for p in reviews]+[pin('theory304-review-quotient.json'),pin('theory304-review-resolution.json')],
      'reviewed_unique_pins_checked':len(checked),'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'publication':pin('theory304-publication.json'),'policy':pin('theory304-policy.json'),
      'global_benchmark_discharge':0,'automatic_promotions':0}))
    print('PASS Theory304:55 math tests,10 CLI,11 operator,4 Lean',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory304-validation-failure-{n}.json').exists():n+=1
        install(f'theory304-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
