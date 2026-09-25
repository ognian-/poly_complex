"""Proportional checks of new mathematics, source wrapper and current publication."""
import os, subprocess, sys, json
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())
def run(args):
    p=subprocess.run(args,cwd=ROOT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},text=True,capture_output=True)
    record={'command':args,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(json.dumps(record))
    return record

def validate():
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory272_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory270_search import engine
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory272-search-manual-snapshot.md').read_bytes()
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory272-search-config.json').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    assert len(grammar)==44479 and read(CURRENT['coordinates'])['target_count']==574
    native=engine(catalogue());assert(len(native._rules),len(native._interfaces),len(catalogue()))==(79,85,54)
    tests=[run([sys.executable,'-m','unittest','discover','-s','apoly','-p','test_theory272_*.py','-v']),
        run([sys.executable,'-m','unittest','discover','-s','tests','-p','test_search_manual.py','-v'])]
    print('PASS new campaign and maintained operator tests',flush=True)
    formal=run(['./lean-env.sh','lake','env','lean','EnvLean/Theory272Core.lean'])
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory272[SolidDivisibilityCoreflector]'],
        ['query','Which support is lost under proper contraction?','--limit','4'],
        ['query','solid completion defect versus closed outer exchange and native detection',
         '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
        ['coordinates','--id','coord-t272-endpoint'],
        ['chart','--request',str(ex/'manual-chart.json')],
        ['interfaces','--output-sort','TripleMellinCertificate','--given',str(ex/'t270-Mellin-family-inputs.json')],
        ['native','--request',str(ex/'t270-Mellin-family-request.json'),'--given',str(ex/'t270-Mellin-family-inputs.json'),
         '--execute','--goal',str(ex/'t270-Mellin-family-goal.json'),'--reviewer','Theory272 main validation',
         '--evidence','same supplied real-branch receiver; source aliases are not operands','--checker-budget','1']]
    outputs=[]
    for args in commands:
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        assert d['backend']=='theory272_live_search_current' and d['data']==CURRENT and d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[8,16,16,9]
        if args[0]=='interfaces':assert len(d['result']['requests'])==1 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            p=d['result'];assert len(p['portfolio'])<=8 and p['bindings_verified']==0
            assert p['library_cards']==75 and p['reviewed_aliases']==30
            assert all(not c['executable'] for c in p['portfolio'])
        outputs.append({'command':args,'output':d,'stderr':r['stderr']})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory272-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    reviews=[pin(p) for p in ('theory272-hodge-independent-review.json','theory272-solid-independent-review.json',
        'theory272-mellin-independent-review.json','theory272-ac-alignment-validation.json',
        'theory272-retrieval-adjudication.json','theory272-search-independent-review.json','theory272-formal.json')]
    paths=['search-manual.md','search-current.json','theory272-main-integration.md','theory272-publication.json',
        'theory272-reading-library-v1.json','theory272-retrieval-freeze.json','theory272-policy.json']+list(CURRENT.values())
    install('theory272-validation.json',json_data({
        'schema':'Theory272Validation-v1','pins':[pin(p) for p in paths],'tests':tests,'formal_compilation':formal,
        'independent_reviews':reviews,'current_seven_surfaces_eight_recipes':outputs,'atlas_roundtrip':True,
        'grammar_count':len(grammar),'coordinate_count':574,'native_rules':79,'native_interfaces':85,'literal_objects':54,
        'global_benchmark_discharge':0,'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
        'additional_main_test_ledger':'One aggregate invocation rechecks the new AC unit suite in addition to its original instrumented run; no full240-search experiment replay.',
        'earlier_main_smoke':'One extra solid12-test and geometry11-test invocation, both passed before mathematical phase commit.',
        'automatic_promotions':0,'scope':'new kernels and changed operator; no blanket replay of historical mathematics'}))
    print('Theory272 validation complete',flush=True)

if __name__=='__main__':validate()
