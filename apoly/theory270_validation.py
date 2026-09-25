"""Current publication and seven live surfaces; no blanket historical replay."""
import os,subprocess,sys,json
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},text=True,capture_output=True)
    result={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(result))
    return result

def validate():
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory270_live_search import CURRENT,catalogue
    from theory270_search import engine
    def read(p):return json.loads((ROOT/p).read_text())
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory270-search-manual-snapshot.md').read_bytes()
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory270-search-config.json').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    assert len(grammar)==44467
    e=engine(catalogue());assert (len(e._rules),len(e._interfaces),len(catalogue()))==(79,85,54)
    coordinates=read(CURRENT['coordinates']);assert coordinates['target_count']==565
    for path in ('theory270-native-freeze.json','theory270-search.json'):
        for source,h in read(path)['implementation_pins'].items():assert file_sha(ROOT/source)==h,(path,source)
    tests=[run([sys.executable,'-m','unittest','discover','-s','apoly','-p','test_theory270_*.py','-v']),
      run([sys.executable,'-m','unittest','discover','-s','tests','-p','test_search_manual.py','-v'])]
    print('PASS new kernels and maintained operator tests',flush=True)
    # Independent live-native suite already ran and pins the identical implementation.
    reviews=[pin(p)for p in ('theory270-ac-independent-review.json','theory270-hodge-independent-review.json',
      'theory270-solid-independent-review.json','theory270-search-independent-review.json','theory270-retrieval-independent-review.json','theory270-lean.json')]
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory270[supplied-triple-Mellin]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['coordinates','--id','coord-t270-coarse'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','TripleMellinCertificate','--given',str(ex/'t270-Mellin-family-inputs.json')],
      ['native','--request',str(ex/'t270-Mellin-family-request.json'),'--given',str(ex/'t270-Mellin-family-inputs.json'),
       '--execute','--goal',str(ex/'t270-Mellin-family-goal.json'),'--reviewer','Theory270 main integrator',
       '--evidence','independently inspected common gamma family, chamber, contours, real branch and exact coefficient goal','--checker-budget','1']]
    def check_command(args):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        assert d['backend']=='theory270_live_search' and d['data']==CURRENT and d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['name']=='Theory270[supplied-triple-Mellin]'
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[16,32,0,64]
        if args[0]=='interfaces':
            assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
            assert not d['result']['requests'][0]['payload_guards_checked']
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        print('PASS current CLI '+args[0],flush=True)
        return {'command':args,'stderr':r['stderr'],'output':d}
    # Sequential source-index processes avoid concurrent multi-GiB replicas.
    outputs=[check_command(args)for args in commands]
    # Main algebraic check of the source-selected Mellin coinput illustration.
    import sympy as S
    h,L,g0,g1,g2,u=S.symbols('h L g0 g1 g2 u')
    residue=S.expand((g0+g1*h+g2*h*h/2)*(1-L*h+L*L*h*h/2)).coeff(h,2)
    assert S.expand(residue-(g2/2-L*g1+L*L*g0/2))==0
    assert S.expand(residue.subs({g0:1+u,g1:0,g2:0})-residue.subs({g0:1,g1:0,g2:0}))==u*L*L/2
    halo=read('theory270-conditioned-halo.json');assert sum(len(c['obligations'])for c in halo['clients'])==15
    assert all(o['status']=='open'for c in halo['clients']for o in c['obligations'])
    artifacts=['apoly/atlas_search.py','search-manual.md','search-current.json','theory270-search-manual-snapshot.md',
      'theory270-search-config.json','theory270-search.json','theory270-publication.json',
      'theory270-main-integration.md','theory270-retrieval-review.md','theory270-policy.json']+list(CURRENT.values())
    install('theory270-validation.json',json_data({'schema':'Theory270Validation-v1','pins':[pin(p)for p in artifacts],
      'tests':tests,'independent_reviews':reviews,'current_seven_commands':outputs,'atlas_roundtrip':True,
      'grammar_count':len(grammar),'coordinate_count':565,'native_rules':79,'native_interfaces':85,'literal_objects':54,
      'Mellin_residue_polynomial_identity':str(residue),'genuine_pole_hostile_difference':str(u*L*L/2),
      'hard_obligations_discharged':0,'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
      'automatic_promotions':0,'scope':'new kernels and current routing, not blanket historical mathematical verification'}))
    print('Theory270 current-data validation complete',flush=True)

if __name__=='__main__':validate()
