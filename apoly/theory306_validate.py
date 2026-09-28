"""Campaign checks against actual receipts and live maintained launcher."""
import json,os,subprocess,sys,time,unittest,io,hashlib
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def mathematics():
    names=['deformation','module','construction','eml','family','metric','refinement','native','ordered','prym','interfaces']
    suite=unittest.TestLoader().loadTestsFromNames(['test_theory306_'+n for n in names]);out=io.StringIO();start=time.monotonic()
    result=unittest.TextTestRunner(stream=out,verbosity=2).run(suite)
    assert result.wasSuccessful(),out.getvalue()
    install('theory306-tests.json',json_data({'schema':'Theory306Tests-v1','tests':result.testsRun,'elapsed_seconds':time.monotonic()-start,
      'output':out.getvalue(),'test_sources':[pin('apoly/test_theory306_'+n+'.py') for n in names],
      'automatic_promotions':0,'geometric_theorems_kernel_checked':False}))
    print('PASS audited Python',result.testsRun,flush=True)
    print('Run the separate host Sage command; do not nest its namespace wrapper inside glibc-local-run.',flush=True)

def cli_checks():
    cli=str(ROOT/'apoly/atlas_search.py');cmds=[('info',['info']),('query',['query','native marked ruler second order obstruction finite module trace','--limit','2']),
      ('coordinates',['coordinates','--id','coord-t306-module']),('grammar',['grammar','--output-sort','TraceDimensionalDeformationComplex','--limit','3'])]
    for tag in ('deformation','module','construction','rational','ordered','witness','pencil','hostile-module-receiver'):
        base=str(ROOT/f'search-examples/t306-{tag}')
        cmds.append((tag,['native','--request',base+'-request.json','--given',base+'-inputs.json','--execute','--goal',base+'-goal.json','--reviewer','Theory306 main','--evidence','independent reviewed literal native receiver','--checker-budget','1']))
    rows=[]
    for tag,args in cmds:
        command=[sys.executable,cli,*args];r=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,timeout=240)
        assert r.returncode==0,(tag,r.stdout,r.stderr)
        data=json.loads(r.stdout)
        if tag in ('deformation','module','construction','rational','ordered','witness','pencil'):
            assert 'constructed' in r.stdout,(tag,data)
        if tag.startswith('hostile'):assert 'no-certificate' in r.stdout,(tag,data)
        path=f'theory306-cli-{tag}.json';install(path,json_data({'command':command,'exit_code':r.returncode,'result':data,'stderr':r.stderr}))
        rows.append(pin(path));print('PASS CLI',tag,flush=True)
    return rows

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory306_live_search_current import CURRENT
    from theory305_live_search_current import CURRENT as PARENT
    from atlas_delta_adapter import digest_value
    pub=read('theory306-publication.json');old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    for col in ('nodes','edges','higher_cells','proof_routes','residual_signatures'):
        assert new[col][:len(old[col])]==old[col]
        assert len(new[col])==pub['global_counts'][col]
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar']);assert ng[:len(og)]==og
    assert len(ng)==pub['grammar_total']
    edgeids={e['id'] for e in new['edges']}
    for c in new['higher_cells'][len(old['higher_cells']):]:assert all(x in edgeids for x in c['incidence'])
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory306-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory306-search-manual-snapshot.md').read_bytes()
    coords=read(CURRENT['coordinates']);assert coords['target_count']==pub['coordinate_total']
    assert len({r['id'] for r in coords['records']})==12
    halo=read('theory306-conditioned-halo.json')
    assert len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open']
    for row in halo['clients']:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json');assert row['obligations']==spec['hard_obligations']
        assert row['standing_residual_after']==spec['normalized_residuals']
    assert read('theory306-policy.json')['training_enabled'] is False
    blind=read('theory306-blind-agent.json')
    for p in blind['inputs']:
        original=subprocess.check_output(['git','show',blind['baseline_commit']+':'+p['path']],cwd=ROOT)
        assert hashlib.sha256(original).hexdigest()==p['sha256'],p['path']
    reviews=['metric','family','prym','native-clients','native-ordered','interfaces','publication']
    for r in reviews:assert (ROOT/f'theory306-review-{r}.md').is_file()
    commands=cli_checks()
    install('theory306-validation.json',json_data({'schema':'Theory306Validation-v1','publication':pin('theory306-publication.json'),
      'mathematics_tests':pin('theory306-tests.json'),'sage_tests':pin('theory306-sage-tests.json'),'formal':pin('theory306-formal.json'),
      'policy':pin('theory306-policy.json'),'commands':commands,'independent_reviews':[pin(f'theory306-review-{r}.md') for r in reviews],
      'atlas_counts':pub['global_counts'],'grammar_count':len(ng),'coordinate_count':coords['target_count'],
      'old_atlas_and_grammar_prefixes_preserved':True,'new_higher_incidence_resolves':True,'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'blind_receipt':pin('theory306-blind-agent.json'),'blind_inputs_checked_at_baseline':len(blind['inputs']),
      'standing_benchmark_discharge':0,'automatic_promotions':0}))
    print('PASS publication, sources, authority and live recipes',flush=True)
if __name__=='__main__':
    if sys.argv[1:]==['mathematics']:mathematics()
    else:validate()
