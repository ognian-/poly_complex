"""Campaign validation; new kernels and current services, not old trust replay."""
from pathlib import Path
import os,subprocess,sys,json,hashlib
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args,cwd=ROOT):
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
    p=subprocess.run(args,cwd=cwd,env=env,text=True,capture_output=True)
    result={'command':args,'cwd':str(cwd),'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(result))
    return result
def lean():
    p='env-lean/EnvLean/Theory268Toric.lean'
    r=run([str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory268Toric.lean'])
    names=['consecutive_gap_nonneg','support_gap_identity','support_integrality_identity','character_height']
    assert all('Theory268.'+n in r['stdout'] for n in names)
    assert 'sorryAx' not in r['stdout']
    r.update(schema='Theory268LeanValidation-v1',source=pin(p),theorems=names,
      authority='four algebraic kernels, not formal geometry or Python verification',automatic_promotions=0)
    install('theory268-lean-validation.json',json_data(r));print('four Lean kernels checked',flush=True)

def validate():
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory268_live_search import CURRENT,catalogue
    from theory268_search import engine
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory268-search-manual-snapshot.md').read_bytes()
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory268-search-config.json').read_bytes()
    manifest=json.loads((ROOT/CURRENT['atlas']).read_text())
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==manifest['target_semantic_digest']
    assert len(grammar)==44461
    e=engine(catalogue());assert len(e._rules)==73 and len(e._interfaces)==79 and len(catalogue())==51
    tests=[]
    for directory,pattern in [('apoly','test_theory268*.py'),('tests','test_theory268_search_independent.py'),('tests','test_search_manual.py')]:
        r=run([sys.executable,'-m','unittest','discover','-s',directory,'-p',pattern,'-v'])
        tests.append(r);print('PASS '+directory+'/'+pattern,flush=True)
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory268[toric-interior-fan]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['coordinates','--id','coord-t268-fan4'],
      ['chart','--request',str(ex/'manual-chart.json')],
      ['native','--request',str(ex/'manual-chain-request.json'),'--given',str(ex/'manual-chain-inputs.json'),
       '--execute','--goal',str(ex/'manual-chain-goal.json'),'--reviewer','Theory268 main integrator',
       '--evidence','Read supplied rational degree-zero complex and separate expected contraction goal','--checker-budget','1']]
    outputs=[]
    for args in commands:
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        assert d['backend']=='theory268_live_search' and d['data']==CURRENT and d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['name']=='Theory268[toric-interior-fan]'
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[4,7,10,1]
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        outputs.append({'command':args,'returncode':r['returncode'],'stderr':r['stderr'],'output':d})
        print('PASS current CLI '+args[0],flush=True)
    artifacts=['apoly/atlas_search.py','search-manual.md','search-current.json','theory268-search-manual-snapshot.md',
      'theory268-search-config.json','theory268-search.json','theory268-publication.json','theory268-lean-validation.json',
      'theory268-search-independent-review.json','theory268-manual-independent-review.json']+list(CURRENT.values())
    install('theory268-validation.json',json_data({'schema':'Theory268Validation-v1','pins':[pin(p)for p in artifacts],
      'new_tests':tests,'current_six_commands':outputs,'atlas_roundtrip':True,'grammar_count':len(grammar),
      'native_rules':len(e._rules),'native_interfaces':len(e._interfaces),'literal_objects':len(catalogue()),
      'manual_snapshot_matches':True,'configuration_snapshot_matches':True,'automatic_promotions':0,
      'claim':'new scoped tests and current service routing; not full historical mathematical validation'}))
    print('Theory268 current-data validation complete',flush=True)

if __name__=='__main__':
    validate() if sys.argv[1:]==['all'] else lean()
