"""Append-only integration correction and final campaign closure.

Reuse the validated v1 mathematics; recheck only changed publication and live
integration dependencies, preserving the earlier snapshot and all receipts.
"""
import json,os,re,subprocess,time
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory260_publication import seal,pin
from theory260_live_search_v2 import CURRENT_V2
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from atlas_delta_adapter import digest_value
from theory260_receivers import construct

SNAPSHOT='4c1fc75b2'
def load(p):return json.loads((ROOT/p).read_text())
def pins(m):return all(file_sha(ROOT/p)==h for p,h in m.items())

def main():
    checks={};historical=[]
    old=load('theory260-closure-panel.json');checks['v1_twentyfive_checks_and_101_tests']=old['passed']==25 and old['failures']==0 and 'Ran 101 tests' in old['tests']['stderr']
    for p in load('theory260-artifact-manifest.json')['artifacts']:
        if file_sha(ROOT/p['path'])==p['sha256']:continue
        raw=subprocess.run(['git','show',SNAPSHOT+':'+p['path']],cwd=ROOT,capture_output=True,check=True).stdout
        from hashlib import sha256
        assert sha256(raw).hexdigest()==p['sha256'],p['path'];historical.append(p['path'])
    checks['original_evidence_preserved_in_recorded_snapshot']=True
    checks['heldout_frozen_engine_still_unchanged']=pins(load('adjudication/theory260/implementation-freeze-v2.json')['pins'])
    gm=load(CURRENT_V2['grammar']);grammar=reconstruct_grammar(CURRENT_V2['grammar']);oldg=reconstruct_grammar('atlas-deltas/theory260/grammar-manifest.json')
    checks['grammar_single_append_not_rewrite']=len(grammar)==44393 and grammar[:-1]==oldg and digest_value(grammar)==gm['target_digest']
    fixed=grammar[-1]
    checks['correct_jet_sort_and_no_automatic_execution']=fixed['id']=='P44393' and fixed['input_sorts']==['TruncatedFormalJet','ZeroConstantSeries'] and fixed['semantic_executable'] is False and fixed['executor'] is None
    payload={'coefficient':'Q','order':3,'coefficients':['2','1','0','0'],'parameter':['0','1','1','0']}
    positive=construct('formal_jet_reparameterization',payload)
    hostile=construct('formal_jet_reparameterization',{**payload,'parameter':['1','1','1','0']})
    checks['corrected_api_positive_and_hostile']=positive['status']=='constructed' and positive['coefficients']==['2','1','1','0'] and hostile['status']=='rejected'
    a=fast_materialize(CURRENT_V2['atlas']);am=load(CURRENT_V2['atlas']);prior=load('atlas-deltas/theory260/atlas/manifest.json')
    checks['atlas_correction_counts']=len(a['nodes'])==26924 and len(a['edges'])==28684 and len(a['higher_cells'])==5713 and len(a['proof_routes'])==169100 and len(a['residual_signatures'])==5034
    checks['atlas_target_digest']=digest_value(a)==am['target_semantic_digest']
    checks['aggregate_theorem_not_inherited']=a['aggregate_theorem']!=prior['top_level_overlay']['aggregate_theorem']
    checks['current_live_selection']=a['active_search']['entrypoint']=='apoly/theory260_live_search_v2.py'
    smoke=load('adjudication/theory260/live-search-smoke-v2.json')
    checks['current_smoke_and_pins']=smoke['checks_passed'] and smoke['reviewed_records']==111948 and smoke['global_coverage']['all_records_discoverable']==280340 and pins(smoke['source_pins'])
    checks['unchanged_benchmark_specs']=pins({p:h for p,h in load('theory260-conditioned-halo.json')['source_sha256'].items() if p.startswith('benchmark-clients/')})
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':'apoly'}
    tests=subprocess.run(['python','-m','unittest','discover','-s','apoly','-p','test_theory260*.py'],cwd=ROOT,env=env,text=True,capture_output=True)
    checks['all_tests_pass']=tests.returncode==0
    formal=load('theory260-formal-receipt.json');checks['formal_source_unchanged']=file_sha(ROOT/formal['source']['path'])==formal['source']['sha256'] and formal['returncode']==0
    if not all(checks.values()):print(json.dumps(checks,indent=2));raise ValueError('final integration failed')
    panel=seal({'schema':'Theory260Closure-v2','supersedes_for_current_publication':pin('theory260-closure-panel.json'),
      'v1_snapshot_commit':subprocess.run(['git','rev-parse',SNAPSHOT],cwd=ROOT,text=True,capture_output=True,check=True).stdout.strip(),
      'historical_docs_recovered_at_snapshot':historical,'checks':checks,'passed':sum(checks.values()),'failures':0,
      'tests':{'returncode':tests.returncode,'stdout':tests.stdout,'stderr':tests.stderr},
      'formal_receipt':pin('theory260-formal-receipt.json'),'publication':pin('theory260-publication-v2.json'),
      'corrected_native_checks':{'positive':positive,'hostile_nonzero_parameter':hostile},
      'live_smoke':pin('adjudication/theory260/live-search-smoke-v2.json'),'automatic_promotions':0,
      'scope':'declaration and live-selection correction, not a new heldout search-performance experiment',
      'all_fifteen_hard_benchmark_gates_remain_open':True,'completed_epoch':time.time()})
    install('theory260-closure-panel-v2.json',json_data(panel))
    records=[]
    for w in range(38431,38455):
        path=f'work-{w}.md';refs=re.findall(r'\]\(([^)]+)\)',(ROOT/path).read_text());assert all((ROOT/r).is_file() for r in refs)
        ep=f'evidence/Theory260-work-{w}-v2.json'
        install(ep,json_data(seal({'schema':'Theory260WorkEvidence-v2','work':w,'record':pin(path),'references':[pin(r) for r in refs],
          'prior_evidence':pin(f'evidence/Theory260-work-{w}-v1.json'),'automatic_promotions':0,
          'authority':'versioned evidence address; no new mathematical authority'})))
        records.append({'work':w,**pin(path),'evidence':pin(ep)})
    install('theory260-work-manifest-v2.json',json_data(seal({'schema':'Theory260WorkManifest-v2','work_range':[38431,38454],
      'parent':pin('theory260-work-manifest.json'),'records':records,'automatic_promotions':0})))
    paths={str(p.relative_to(ROOT)) for pat in ('theory260*','adjudication/theory260/**/*','atlas-deltas/theory260/**/*','apoly/*theory260*.py','evidence/Theory260-work-*.json') for p in ROOT.glob(pat) if p.is_file() and p.name!='theory260-artifact-manifest-v2.json'}
    paths.update(['halo-deltas/theory260/manifest.json','env-lean/EnvLean/Theory260TransferComposition.lean','typed-complex.md','global-relation-complex-roadmap.md'])
    paths.update(f'work-{w}.md' for w in range(38431,38455))
    install('theory260-artifact-manifest-v2.json',json_data(seal({'schema':'Theory260ArtifactManifest-v2',
      'parent':pin('theory260-artifact-manifest.json'),'artifacts':[pin(p) for p in sorted(paths)],
      'historical_snapshot':SNAPSHOT,'automatic_promotions':0})))
    print(json.dumps({'checks':len(checks),'artifacts':len(paths),'tests':tests.stderr[-250:]}))

if __name__=='__main__':main()
