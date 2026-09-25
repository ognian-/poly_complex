"""Validate current published receivers and documentation, not historical replay."""
import os,subprocess,sys,json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},text=True,capture_output=True)
    r={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(r))
    return r
def validate():
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory271_live_search import CURRENT
    from theory269_live_search import catalogue
    from theory270_search import engine
    def read(p):return json.loads((ROOT/p).read_text())
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory271-search-manual-snapshot.md').read_bytes()
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory271-search-config.json').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);g=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    assert len(g)==44472
    e=engine(catalogue());assert (len(e._rules),len(e._interfaces),len(catalogue()))==(79,85,54)
    assert read(CURRENT['coordinates'])['target_count']==570
    for p,h in read('theory271-retrieval-freeze.json')['pins'].items():assert file_sha(ROOT/p)==h,p
    tests=[run([sys.executable,'-m','unittest','discover','-s','apoly','-p','test_theory271_*.py','-v']),
      run([sys.executable,'-m','unittest','discover','-s','tests','-p','test_search_manual.py','-v'])]
    print('PASS campaign and maintained operator tests',flush=True)
    reviews=[pin(p)for p in('theory271-geometry-independent-review.json','theory271-solid-independent-review.json',
      'theory271-ac-independent-review.json','theory271-search-independent-review.json','theory271-retrieval-independent-review.json','theory271-lean.json')]
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory271[UniformCompactDepthAB6Exchange]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','ordinary solid tensor product depth and inverse limit','--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t271-solid'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','TripleMellinCertificate','--given',str(ex/'t270-Mellin-family-inputs.json')],
      ['native','--request',str(ex/'t270-Mellin-family-request.json'),'--given',str(ex/'t270-Mellin-family-inputs.json'),
       '--execute','--goal',str(ex/'t270-Mellin-family-goal.json'),'--reviewer','Theory271 main integrator',
       '--evidence','same supplied real branch and exact coefficient receiver; new reading layer supplies no operands','--checker-budget','1']]
    outputs=[]
    for args in commands:
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        assert d['backend']=='theory271_live_search_current' and d['data']==CURRENT and d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[2]
        if args[0]=='interfaces':assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope'in args:
            assert len(d['result']['portfolio'])<=8 and d['result']['bindings_verified']==0
            assert all(not x['executable']for x in d['result']['portfolio'])
        outputs.append({'command':args,'output':d,'stderr':r['stderr']});print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory271-conditioned-halo.json');assert sum(len(c['obligations'])for c in halo['clients'])==15
    assert all(o['status']=='open'for c in halo['clients']for o in c['obligations'])
    paths=['apoly/atlas_search.py','search-manual.md','search-current.json','theory271-main-integration.md',
      'theory271-search-config.json','theory271-search-manual-snapshot.md','theory271-publication.json',
      'theory271-reading-contracts.json','theory271-policy.json']+list(CURRENT.values())
    install('theory271-validation.json',json_data({'schema':'Theory271Validation-v1','pins':[pin(p)for p in paths],
      'tests':tests,'independent_reviews':reviews,'current_seven_surfaces_eight_recipes':outputs,
      'atlas_roundtrip':True,'grammar_count':len(g),'coordinate_count':570,'native_rules':79,'native_interfaces':85,'literal_objects':54,
      'scoped_native_exchange_discharge':1,'global_benchmark_discharge':0,'manual_snapshot_matches':True,
      'configuration_snapshot_matches':True,'automatic_promotions':0,
      'scope':'new kernels and changed operator, not replay of historical mathematical claims'}))
    print('Theory271 validation complete',flush=True)
if __name__=='__main__':validate()
