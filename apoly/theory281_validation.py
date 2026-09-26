"""Validate changed current endpoint and append-only publication, not old proofs."""
import json,os,subprocess,sys,traceback
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    r={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(r))
    return r

def validate():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    from theory280_live_search_current import CURRENT as PARENT
    from theory281_live_search_current import CURRENT
    from theory281_native import engine
    from theory269_live_search import catalogue
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory281-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory281-search-manual-snapshot.md').read_bytes()
    old=fast_materialize(PARENT['atlas']);new=fast_materialize(CURRENT['atlas'])
    cols=['nodes','edges','higher_cells','proof_routes','residual_signatures']
    counts={c:len(new[c]) for c in cols}
    assert all(new[c][:len(old[c])]==old[c] for c in cols)
    assert counts==dict(nodes=27532,edges=29454,higher_cells=5782,proof_routes=169394,residual_signatures=5342)
    assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
    og=reconstruct_grammar(PARENT['grammar']);ng=reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)]==og and len(ng)==44562
    assert sum(r['semantic_executable'] for r in ng[len(og):])==1
    assert read(CURRENT['coordinates'])['target_count']==636
    cat=catalogue();e=engine(cat);assert (len(e._rules),len(e._interfaces),len(cat))==(84,90,54)
    install('theory281-validation-structure.json',json_data({'parent_prefixes_preserved':True,'atlas_roundtrip':True,
      'atlas_counts':counts,'grammar':44562,'coordinates':636,'native':[84,90,54],'automatic_promotions':0}))
    print('PASS append-only structure',flush=True)
    del old,new,og,ng
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory281[DihedralHeatMellin]'],
      ['query','Which support is lost under proper contraction?','--limit','4'],
      ['query','solid completion defect versus native finite cell factorization','--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
      ['coordinates','--id','coord-t281-native-dihedral'],['chart','--request',str(ex/'manual-chart.json')],
      ['interfaces','--output-sort','DihedralTraceCertificate','--given',str(ex/'t281-dihedral-inputs.json')],
      ['native','--request',str(ex/'t280-lattice-request.json'),'--given',str(ex/'t280-lattice-inputs.json'),
       '--execute','--goal',str(ex/'t280-lattice-goal.json'),'--reviewer','Theory281 endpoint validation',
       '--evidence','changed backend inherited supplied lattice only','--checker-budget','1'],
      ['native','--request',str(ex/'t281-dihedral-request.json'),'--given',str(ex/'t281-dihedral-inputs.json'),
       '--execute','--goal',str(ex/'t281-dihedral-goal.json'),'--reviewer','Theory281 endpoint validation',
       '--evidence','literal supplied finite dihedral quotient and boundary','--checker-budget','1']]
    def check(task):
        i,args=task;p=f'theory281-validation-command-{i}.json'
        if (ROOT/p).exists():
            r=read(p);assert r['command']==[sys.executable,cli,*args]
        else:
            r=run([sys.executable,cli,*args]);install(p,json_data(r))
        d=json.loads(r['stdout']);assert d['backend']=='theory281_live_search_current' and d['data']==CURRENT
        assert d['automatic_promotions']==0
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[6,560,9834496]
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if args[0]=='interfaces':assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
        print('PASS CLI',args[0],flush=True)
        return pin(p)
    with ThreadPoolExecutor(max_workers=2) as pool:outputs=list(pool.map(check,enumerate(commands,1)))
    tests=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_search_manual.py','-v'])
    halo=read('theory281-conditioned-halo.json');assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    formal=read('theory281-formal.json');assert formal['returncode']==0 and formal['general_variable_theorems']==4
    assert formal['source']==pin('env-lean/EnvLean/Theory281Core.lean')
    assert len(read('theory281-search-probes.json')['events'])==5
    reviews=[pin('theory281-'+slug+'-review.json') for slug in ['hodge','solid','spectral','ac','mellin','native','search']]
    install('theory281-validation.json',json_data({'schema':'Theory281Validation-v1',
      'parent_prefixes_preserved':True,'atlas_roundtrip':True,'atlas_counts':counts,'grammar_count':44562,
      'coordinate_count':636,'native_rules':84,'native_interfaces':90,'literal_objects':54,
      'commands':outputs,'operator_tests':tests,'independent_reviews':reviews,'formal':pin('theory281-formal.json'),
      'configuration_snapshot_matches':True,'manual_snapshot_matches':True,'automatic_promotions':0,
      'global_benchmark_discharge':0,'publication':pin('theory281-publication.json')}))
    print('Theory281 validation complete',flush=True)

if __name__=='__main__':
    try:validate()
    except Exception:
        n=1
        while (ROOT/f'theory281-validation-failure-{n}.json').exists():n+=1
        install(f'theory281-validation-failure-{n}.json',json_data({'error':traceback.format_exc(),'automatic_promotions':0}))
        raise
