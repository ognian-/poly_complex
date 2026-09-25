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
    from theory273_live_search_current import CURRENT
    from theory269_live_search import catalogue
    from theory270_search import engine
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory273-search-manual-snapshot.md').read_bytes()
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory273-search-config.json').read_bytes()
    atlas=fast_materialize(CURRENT['atlas']);grammar=reconstruct_grammar(CURRENT['grammar'])
    assert digest_value(atlas)==read(CURRENT['atlas'])['target_semantic_digest']
    assert len(grammar)==44488 and read(CURRENT['coordinates'])['target_count']==580
    native=engine(catalogue());assert(len(native._rules),len(native._interfaces),len(catalogue()))==(79,85,54)
    tests=[run([sys.executable,'-m','unittest','discover','-s','apoly','-p','test_theory273_*.py','-v']),
        run([sys.executable,'-m','unittest','discover','-s','tests','-p','test_search_manual.py','-v']),
        run([sys.executable,str(ROOT/'apoly/theory273_auxiliary.py'),'--check'])]
    probes=read('theory273-probe-feedback.json')['probes']
    assert [r['result']['certificate']['result']['value']['homology_ranks'] for r in probes[:2]]==[[2,0],[1,0]]
    assert probes[2]['result']['events'][0]['result']['value']['reason']=='coefficient mismatch: expected Q'
    assert sum(r['result']['checker_calls'] for r in probes)==3
    assert not any(r['source_index_materialized'] for r in probes)
    print('PASS new campaign and maintained operator tests',flush=True)
    formal=run(['./lean-env.sh','lake','env','lean','EnvLean/Theory273Core.lean'])
    cli=str(ROOT/'apoly/atlas_search.py');ex=ROOT/'search-examples'
    commands=[['info'],['grammar','--name','Theory273[LocalizedInvisibleCompletion]'],
        ['query','Which support is lost under proper contraction?','--limit','4'],
        ['query','solid completion defect versus closed outer exchange and native detection',
         '--receiver-scope','solid-module-comparison','--polarity','condition','--limit','8'],
        ['coordinates','--id','coord-t273-hodge'],
        ['chart','--request',str(ex/'manual-chart.json')],
        ['interfaces','--output-sort','RationalHomology','--given',str(ex/'t273-relations-inputs.json')],
        ['native','--request',str(ex/'t273-relations-request.json'),'--given',str(ex/'t273-relations-inputs.json'),
         '--execute','--goal',str(ex/'t273-relations-goal.json'),'--reviewer','Theory273 main validation',
         '--evidence','explicit finite rational relations; not octic Chow data','--checker-budget','1']]
    outputs=[]
    for command_number,args in enumerate(commands,1):
        r=run([sys.executable,cli,*args]);d=json.loads(r['stdout'])
        install(f'theory273-validation-command-{command_number}.json',json_data(r))
        assert d['backend']=='theory273_live_search_current' and d['data']==CURRENT and d['automatic_promotions']==0
        if args[0]=='grammar':assert d['result']['matches'][0]['declaration']['semantic_executable'] is False
        if args[0]=='coordinates':assert d['result']['matches'][0]['declaration']['values']==[4]
        if args[0]=='interfaces':
            assert {r['request']['interface'] for r in d['result']['requests']}=={'primitive:rational-chain-contraction','rational-homology'}
            assert all(r['request']['inputs']==['relations'] for r in d['result']['requests'])
            assert len(d['result']['requests'])==2 and d['result']['checker_calls']==0
        if args[0]=='native':assert d['result']['result']['status']=='constructed'
        if '--receiver-scope' in args:
            p=d['result'];assert len(p['portfolio'])<=8 and p['bindings_verified']==0
            assert p['library_cards']==87 and p['reviewed_aliases']==72
            assert all(not c['executable'] for c in p['portfolio'])
        outputs.append({'command':args,'output':d,'stderr':r['stderr']})
        print('PASS CLI '+' '.join(args[:2]),flush=True)
    halo=read('theory273-conditioned-halo.json')
    assert sum(len(c['obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    reviews=[pin(p) for p in ('theory273-hodge-independent-review.json','theory273-solid-independent-review.json',
        'theory273-mellin-independent-review.json','theory273-ac-independent-review.json',
        'theory273-retrieval-adjudication.json','theory273-search-independent-review.json',
        'theory273-integration-review.json','theory273-formal.json')]
    paths=['search-manual.md','search-current.json','theory273-main-integration.md','theory273-publication.json',
        'theory273-reading-library-v1.json','theory273-retrieval-freeze.json','theory273-policy.json']+list(CURRENT.values())
    install('theory273-validation.json',json_data({
        'schema':'Theory273Validation-v1','pins':[pin(p) for p in paths],'tests':tests,'formal_compilation':formal,
        'independent_reviews':reviews,'current_seven_surfaces_eight_recipes':outputs,'atlas_roundtrip':True,
        'grammar_count':len(grammar),'coordinate_count':580,'native_rules':79,'native_interfaces':85,'literal_objects':54,
        'global_benchmark_discharge':0,'manual_snapshot_matches':True,'configuration_snapshot_matches':True,
        'prior_failed_validation':pin('theory273-validation-attempt1.json'),
        'additional_main_test_ledger':'Two aggregate invocations recheck the new AC unit suite after its original instrumented run: the first stopped at an interface-count harness assertion; this corrected run repeats validation. No full paid-alignment experiment replay. Independent AC review adds10 native moves separately.',
        'AC_accounting_after_final_unit_repeat':{'original_recorded_calls':499728,
            'separate_review_calls':10,'aggregate_unit_repeat_count':2,'each_unit_repeat_author_calls':953,
            'each_unit_repeat_independent_calls':8206,'total_including_review_and_both_unit_repeats':518056,
            'comparison_denominators_unchanged':True},
        'earlier_main_smoke':'One four-test finite-detection and one four-test lazy-wrapper invocation passed before publication. Lean had development, auxiliary-receipt and first-validation compilations before this corrected final compile. Independent review separately ran four wrapper tests. Read-only auxiliary check also ran before validation.',
        'actual_probe_checker_calls':3,'probe_direct_analysis_contractions':2,
        'validation_native_positive_checker_calls':1,
        'automatic_promotions':0,'scope':'new kernels and changed operator; no blanket replay of historical mathematics'}))
    print('Theory273 validation complete',flush=True)

if __name__=='__main__':validate()
