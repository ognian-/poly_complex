"""Exact mathematical, append-only publication and live CLI checks."""
import json,os,subprocess,sys,time,unittest,io,hashlib
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def mathematics():
    names=['hodge','residual','prym','metric','interfaces']
    out=io.StringIO();start=time.monotonic()
    result=unittest.TextTestRunner(stream=out,verbosity=2).run(unittest.TestLoader().loadTestsFromNames(['test_theory311_'+n for n in names]))
    assert result.wasSuccessful(),out.getvalue()
    install('theory311-tests-v2.json',json_data({'tests':result.testsRun,'skipped':len(result.skipped),'passed':result.testsRun-len(result.skipped),'elapsed_seconds':time.monotonic()-start,
      'output':out.getvalue(),'test_sources':[pin('apoly/test_theory311_'+n+'.py') for n in names],'automatic_promotions':0}))
    print('PASS mathematics',result.testsRun,flush=True)
def cli_checks():
    cli=str(ROOT/'apoly/atlas_search.py')
    cmds=[('info',['info']),('query',['query','diagonal Fermat variable elliptic dual lattice gluing Prym','--limit','2']),
      ('coordinates',['coordinates','--id','coord-t311-diagonal-growth']),('grammar',['grammar','--output-sort','NativeRank128CycleRecipe','--limit','2'])]
    for tag in ('diagonal','minimum','ports','boundary','hostile-odd-elliptic-channel'):
        base=str(ROOT/f'search-examples/t311v2-{tag}')
        cmds.append((tag,['native','--request',base+'-request.json','--given',base+'-inputs.json','--execute','--goal',base+'-goal.json','--reviewer','Theory311 main','--evidence','independent reviewed exact receiver','--checker-budget','1']))
    def run(item):
        tag,args=item;command=[sys.executable,cli,*args]
        r=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,timeout=300)
        assert r.returncode==0,(tag,r.stdout,r.stderr)
        data=json.loads(r.stdout)
        if tag in ('diagonal','minimum','ports','boundary'):assert 'constructed' in r.stdout,(tag,data)
        if tag.startswith('hostile'):assert 'no-certificate' in r.stdout,(tag,data)
        path=f'theory311-cli-{tag}.json';install(path,json_data({'command':command,'exit_code':r.returncode,'result':data,'stderr':r.stderr}))
        print('PASS CLI',tag,flush=True);return pin(path)
    with ThreadPoolExecutor(max_workers=2) as pool:return list(pool.map(run,cmds))
def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory311_live_search_current import CURRENT
    from theory310_live_search_current import CURRENT as PARENT
    pub=read('theory311-publication.json');old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    for col in ('nodes','edges','higher_cells','proof_routes','residual_signatures'):
        assert new[col][:len(old[col])]==old[col] and len(new[col])==pub['global_counts'][col]
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar']);assert ng[:len(og)]==og
    assert len(ng)==pub['grammar_total']
    edgeids={e['id'] for e in new['edges']}
    for c in new['higher_cells'][len(old['higher_cells']):]:assert all(x in edgeids for x in c['incidence'])
    for live,frozen in [('search-current.json','theory311-current-config.json'),('search-manual.md','theory311-search-manual-snapshot-v2.md')]:
        assert (ROOT/live).read_bytes()==(ROOT/frozen).read_bytes()
    halo=read('theory311-conditioned-halo.json');assert len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open']
    for row in halo['clients']:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
        assert row['obligations']==spec['hard_obligations'] and row['standing_residual_after']==spec['normalized_residuals']
    assert read('theory311-policy.json')['training_enabled'] is False
    blind=read('theory311-blind-agent.json')
    for path,sha in blind['source_pins'].items():
        content=subprocess.check_output(['git','show',blind['baseline_commit']+':'+path],cwd=ROOT)
        assert hashlib.sha256(content).hexdigest()==sha
    reviews=['hodge','residual','metric','prym','services','publication']
    for r in reviews:assert (ROOT/f'theory311-review-{r}.md').is_file()
    commands=cli_checks()
    install('theory311-validation.json',json_data({'schema':'Theory311Validation-v1','publication':pin('theory311-publication.json'),
      'mathematics_tests':pin('theory311-tests-v2.json'),'sage_tests':pin('theory311-metric-validation.json'),'formal':pin('theory311-formal.json'),
      'policy':pin('theory311-policy.json'),'commands':commands,'independent_reviews':[pin(f'theory311-review-{r}.md') for r in reviews],
      'atlas_counts':pub['global_counts'],'grammar_count':len(ng),'coordinate_count':pub['coordinate_total'],
      'old_atlas_and_grammar_prefixes_preserved':True,'new_higher_incidence_resolves':True,'manual_snapshot_matches':True,
      'configuration_snapshot_matches':True,'blind_receipt':pin('theory311-blind-agent.json'),'blind_inputs_checked_at_baseline':len(blind['source_pins']),
      'standing_benchmark_discharge':0,'automatic_promotions':0}))
    print('PASS Theory311 publication and live recipes',flush=True)
if __name__=='__main__':
    if sys.argv[1:]==['mathematics']:mathematics()
    else:validate()
