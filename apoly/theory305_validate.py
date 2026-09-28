"""Current new mathematics and actual operational publication validation."""
import json,os,re,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(cmd):
    result=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,
        env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)})
    record={'command':cmd,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr}
    if result.returncode:raise RuntimeError(json.dumps(record))
    return record

def mathematics():
    # The actual integral-lattice test needs Sage. All other checks remain exact.
    expression="import unittest; suite=unittest.defaultTestLoader.discover('/home/ogi-agent/github/poly_complex/apoly',pattern='test_theory305_*.py'); result=unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not result.wasSuccessful())"
    result=run(['/home/ogi-agent/.local/bin/sage','-c',expression])
    result['test_count']=int(re.search(r'Ran (\d+) tests',result['stderr']).group(1))
    assert result['test_count']>=63
    result['pins']={str(p.relative_to(ROOT)):file_sha(p) for pattern in ('apoly/theory305_*.py','apoly/test_theory305_*.py') for p in ROOT.glob(pattern)}
    install('theory305-current-tests.json',json_data(result))
    return result

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory304_live_search_current import CURRENT as PARENT
    from theory305_live_search_current import CURRENT
    spec=read('theory305-publication-spec-v2.json');pub=read('theory305-publication.json')
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory305-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory305-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert {c:len(new[c]) for c in cols}==pub['global_counts']
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==len(og)+len(spec['schemas'])
    assert sum(r['semantic_executable'] for r in ng[len(og):])==4
    coordinates=read(CURRENT['coordinates'])
    assert coordinates['target_count']==read(PARENT['coordinates'])['target_count']+len(spec['coordinates'])
    for record in coordinates['records']:
        assert record['automatic_promotions']==0 and record['provenance']['adjudication']==pin('theory305-main-integration.md')
    structure={'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':pub['global_counts'],
      'grammar':len(ng),'coordinates':coordinates['target_count'],'native':[151,157,54],
      'work_count':len(spec['works']),'first_work':40019,'last_work':40018+len(spec['works']),'automatic_promotions':0}
    install('theory305-validation-structure.json',json_data(structure));print('PASS structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory305[K7Metric]'],
      ['query','Theory305 quadratic isotropy Prym noisy metric','--limit','4'],
      ['coordinates','--id','coord-t305-isotropic-count'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','NoisyTriangleEnclosureCertificate','--given',str(ex/'t305-noisy-inputs.json')]]
    for tag in ('noisy','laurent','k7','ordered'):
        commands.append(['native','--request',str(ex/f't305-{tag}-request.json'),
          '--given',str(ex/f't305-{tag}-inputs.json'),'--execute','--goal',str(ex/f't305-{tag}-goal.json'),
          '--reviewer','Theory305 main','--evidence','reviewed literal receiver only','--checker-budget','1'])
    def check(task):
        i,args=task;path=f'theory305-validation-command-{i}.json';cmd=[sys.executable,cli,*args]
        if (ROOT/path).exists():
            record=read(path);assert record['command']==cmd and record['exit_code']==0
        else:record=run(cmd);install(path,json_data(record))
        out=json.loads(record['stdout'])
        assert out['backend']=='theory305_live_search_current' and out['data']==CURRENT
        assert out['automatic_promotions']==0 and out['atlas_mutated'] is False
        if args[0]=='grammar':assert len(out['result']['matches'])==1
        if args[0]=='coordinates':assert out['result']['matches'][0]['declaration']['values']==[str(2**122+2**116-1)]
        if args[0]=='native':assert out['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(out['result']['requests'])==1 and out['result']['checker_calls']==0
        print('PASS CLI',i,args[0],flush=True);return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    math=read('theory305-current-tests.json') if (ROOT/'theory305-current-tests.json').exists() else mathematics()
    changed=[]
    for p,h in math['pins'].items():
        if file_sha(ROOT/p)==h:continue
        assert p=='apoly/theory305_validate.py',p
        archive='development-evidence/theory305-pre-baseline-pin-check/theory305_validate.py'
        assert file_sha(ROOT/archive)==h
        changed.append({'snapshot':pin(archive),'current':pin(p),
            'reason':'post-test validation harness baseline/current pin distinction; tested mathematical modules unchanged'})
    operator=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    operator_count=int(re.search(r'Ran (\d+) tests',operator['stderr']).group(1))
    formal=read('theory305-formal.json');assert formal['compile']['exit_code']==0 and len(formal['theorems'])==4
    assert formal['source']==pin('env-lean/EnvLean/Theory305Core.lean')
    probes=read('theory305-native-probes.json')
    assert [len(probes[k]) for k in ('events','hostile_events','hostile_controls')]==[4,8,16]
    assert probes['source_record_bindings']==0
    halo=read('theory305-conditioned-halo.json')
    assert len(halo['clients'])==4 and sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    policy=read('theory305-policy.json');assert len(policy['trajectories'])==8 and not policy['training_enabled']
    assert policy['effective_independent_sample_size'] is None
    assert len(read('theory305-sketch.json')['results'])==12
    reviewed=read('theory305-search-reviewed.json');assert len(reviewed['source_occurrences'])==36
    # Recursively verify explicit pins in fresh receipts, including read-only mirror paths.
    checked=set()
    def inspect(x):
        if isinstance(x,dict):
            if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
                assert file_sha(ROOT/x['path'])==x['sha256'],x['path'];checked.add(x['path'])
            if isinstance(x.get('source_path'),str) and isinstance(x.get('sha256'),str):
                assert file_sha(ROOT/x['source_path'])==x['sha256'];checked.add(x['source_path'])
            for k,v in x.items():
                if isinstance(k,str) and k.endswith(('.md','.py','.json','.lean')) and isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):
                    assert file_sha(ROOT/k)==v,k;checked.add(k)
                inspect(v)
        elif isinstance(x,list):
            for y in x:inspect(y)
    blind=read('theory305-blind-agent.json')
    # Blind inputs describe the OLD committed state, not current mutable defaults.
    for item in blind['inputs']:
        content=subprocess.check_output(['git','show',blind['baseline_commit']+':'+item['path']],cwd=ROOT)
        from hashlib import sha256
        assert sha256(content).hexdigest()==item['sha256'],item['path']
    for p in ('theory305-corpus-agent.json','theory305-native-probes.json',
              'theory305-search-reviewed.json','theory305-quadratic-quotient.json','theory305-policy.json'):
        inspect(read(p))
    reviews=[f'theory305-{k}-review.md' for k in ('integral','metric','interface','Prym','publication')]
    assert all((ROOT/p).is_file() for p in reviews)
    install('theory305-validation.json',json_data({'schema':'Theory305Validation-v1',**structure,
      'commands':outputs,'mathematics_tests':pin('theory305-current-tests.json'),'mathematics_test_count':math['test_count'],
      'operator_tests':operator,'operator_test_count':operator_count,'formal':pin('theory305-formal.json'),
      'independent_reviews':[pin(p) for p in reviews],'reviewed_unique_pins_checked':len(checked),
      'post_test_harness_change':changed,'blind_inputs_checked_at_baseline':len(blind['inputs']),
      'configuration_snapshot_matches':True,'manual_snapshot_matches':True,
      'publication':pin('theory305-publication.json'),'policy':pin('theory305-policy.json'),
      'global_benchmark_discharge':0,'automatic_promotions':0}))
    print('PASS Theory305 validation',math['test_count'],'math tests,10 CLI,',operator_count,'operator,4 Lean',flush=True)

if __name__=='__main__':
    try:
        if '--mathematics' in sys.argv:mathematics()
        else:validate()
    except Exception:
        n=1
        while (ROOT/f'theory305-validation-failure-{n}.json').exists():n+=1
        install(f'theory305-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
