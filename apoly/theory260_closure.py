"""Validate this campaign's new dependencies and publish scoped closure receipts."""
from collections import Counter
import gzip,json,os,re,subprocess,time
from pathlib import Path
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory260_publication import verify,PARENT,CURRENT,specs,seal,pin
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value

def load(p):return json.loads((ROOT/p).read_text())
def rows(p):return [json.loads(x) for x in gzip.decompress((ROOT/p).read_bytes()).splitlines()]
def pinmap(m):return all(file_sha(ROOT/p)==h for p,h in m.items())

def close():
    start=time.time();verify();checks={}
    old=rows(PARENT['registry']);new=rows('adjudication/theory260/new-reviewed-records-v1.jsonl.gz');union=rows(CURRENT['registry'])
    checks['fourth_disjoint_tranche']=len(old)==83961 and len(new)==27987 and len(union)==111948 and not ({r['id'] for r in old}&{r['id'] for r in new})
    checks['old_roles_preserved']=union[:len(old)]==old and len({r['id'] for r in union})==len(union)
    checks['new_roles_not_theorem_reproof_or_execution']=all(r['semantic_review_complete'] and not r['mathematical_claim_verified'] and not r['executable'] and r['automatic_promotions']==0 for r in new)
    frozen=load('adjudication/theory260/implementation-freeze-v2.json')
    checks['frozen_constructor_engine_unchanged']=pinmap(frozen['pins'])
    run=load('adjudication/theory260/heldout-executions-v1.json')
    checks['twenty_saved_questions_before_key']=len(run['rows'])==20 and run['answer_key_read'] is False
    checks['saved_execution_inputs_unchanged']=all(file_sha(ROOT/run[k]['path'])==run[k]['sha256'] for k in ('questions','implementation_freeze','evaluation_protocol'))
    grade=load('theory260-search-adjudication.json');stats={}
    for arm in run['rows'][0]['arms']:
        stats[arm]={'outcomes':dict(Counter(d['arms'][arm]['grade'] for d in grade['decisions'])),
                    'calls':sum(r['arms'][arm]['checker_calls'] for r in run['rows'])}
    checks['four_eight_sixteen_answers']= [stats[a]['outcomes'].get('requested-mathematical-answer',0) for a in ('parent-single-step-router','structured-one-step','structured-composed-up-to-four')]==[4,8,16]
    checks['seven_eleven_thirtynine_calls']=[stats[a]['calls'] for a in ('parent-single-step-router','structured-one-step','structured-composed-up-to-four')]==[7,11,39]
    checks['four_primitive_call_caps']=all(a['checker_calls']<=4 for r in run['rows'] for a in r['arms'].values())
    checks['manual_saved_output_references']=all(file_sha(ROOT/d[k]['path'])==d[k]['sha256'] for d in grade['decisions'] for k in ('answer_key_reference','execution_reference','question_reference'))
    corpus=load('theory260-corpus-review.json')
    checks['mirrored_primary_sources_unchanged']=pinmap(corpus['mirror_pins']) and pinmap(corpus['local_context_pins'])
    halo=load('theory260-conditioned-halo.json')
    checks['conditioned_sources_and_benchmarks_unchanged']=pinmap(halo['source_sha256']) and pinmap(halo['executed_dependency_sha256'])
    checks['four_clients_fifteen_open_hard_gates']=len(halo['clients'])==4 and sum(len(c['open_obligations']) for c in halo['clients'])==15 and halo['hard_obligations_discharged']==0
    policy=load('theory260-policy-readiness.json');tr=[json.loads(x) for x in (ROOT/policy['trajectories']['path']).read_text().splitlines()]
    checks['forty_pinned_trajectories_fiftyseven_actions']=len(tr)==40 and sum(len(r['actions']) for r in tr)==57 and file_sha(ROOT/policy['trajectories']['path'])==policy['trajectories']['sha256'] and pinmap(policy['source_pins'])
    checks['policy_no_unauthorized_training']=not policy['model_training_run'] and not policy['reinforcement_readiness_gate'] and not policy['weights_written'] and policy['automatic_promotions']==0
    atlas=fast_materialize(CURRENT['atlas']);parent=fast_materialize(PARENT['atlas']);am=load(CURRENT['atlas'])
    cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
    checks['append_only_atlas_reconstructed']=digest_value(atlas)==am['target_semantic_digest'] and all(atlas[c][:len(parent[c])]==parent[c] for c in cols)
    checks['published_work_records_reachable']=all('t260-work-'+str(w) in {r['id'] for r in atlas['nodes']} for w in range(38431,38455))
    gr=reconstruct_grammar(CURRENT['grammar']);pg=reconstruct_grammar(PARENT['grammar']);gm=load(CURRENT['grammar'])
    checks['thirtytwo_guarded_grammar_declarations']=gr[:len(pg)]==pg and len(gr)-len(pg)==32 and digest_value(gr)==gm['target_digest']
    checks['no_generic_executable_atlas_bindings']=all(r['semantic_executable'] is False and r['executor'] is None for r in gr[len(pg):])
    cm=load(CURRENT['coordinates']);ledger=rows('adjudication/theory260/bulk-coordinate-review-v1.jsonl.gz');byid={r['selected_payload']['id']:r for r in ledger}
    checks['seven_value_authority_preserving_coordinates']=cm['new_count']==7 and cm['target_count']==492 and all(r['values']==byid[r['clarifies_prior_coordinate']]['selected_payload']['values'] and r['authority']==byid[r['clarifies_prior_coordinate']]['selected_payload']['authority'] for r in cm['records'])
    checks['all_new_spec_evidence_exists']=all((ROOT/s['evidence']).is_file() for s in specs())
    smoke=load('adjudication/theory260/live-search-smoke-v1.json')
    checks['live_index_registry_and_guard_smoke']=smoke['checks_passed'] and smoke['reviewed_records']==111948 and smoke['typed_coordinates']==492 and smoke['automatic_promotions']==0 and pinmap(smoke['source_pins'])
    checks['coverage_ablation_kept_separate']=load('adjudication/theory260/coverage-diagnostic-v1.json')['causal_discovery_claim'] is False
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':'apoly'}
    test=subprocess.run(['python','-m','unittest','discover','-s','apoly','-p','test_theory260*.py'],cwd=ROOT,env=env,text=True,capture_output=True)
    checks['new_campaign_tests_pass']=test.returncode==0
    lean=subprocess.run(['./lean-env.sh','lake','env','lean','EnvLean/Theory260TransferComposition.lean'],cwd=ROOT,text=True,capture_output=True)
    checks['two_lean_identities_kernel_checked']=lean.returncode==0 and lean.stdout.count('depends on axioms: [propext]')==2
    formal=seal({'schema':'Theory260FormalReceipt-v1','source':pin('env-lean/EnvLean/Theory260TransferComposition.lean'),
      'command':'./lean-env.sh lake env lean EnvLean/Theory260TransferComposition.lean','returncode':lean.returncode,
      'stdout':lean.stdout,'stderr':lean.stderr,'scope':'two conditional identities in an arbitrary noncommutative unital ring',
      'nonclaims':['does not construct graph contractions','does not formalize typed rectangular cochain-map composition','does not formalize tower, derived category, or benchmark geometry'],
      'setup_pins':[pin('lean-env.sh'),pin('env-lean/lean-toolchain'),pin('env-lean/lake-manifest.json')], 'automatic_promotions':0})
    if not all(checks.values()):print(json.dumps(checks,indent=2));raise ValueError('Theory260 closure has failed checks')
    install('theory260-formal-receipt.json',json_data(formal))
    hm=seal({'schema':'Theory260HaloManifest-v1','parent_manifest':'halo-deltas/theory259/manifest.json',
      'parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory259/manifest.json'),
      'blind_input_manifest':'benchmark-clients/manifest-v31.json','published_registry_manifest':'benchmark-clients/manifest-v31.json',
      'fresh_worker_instances':2,'sentinel_context':'fresh baseline-only blind instance, then separate fresh conditioned role',
      'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'packets':[pin(p) for p in ('theory260-blind-halo.md','theory260-blind-halo.json','theory260-conditioned-halo.md','theory260-conditioned-halo.json','theory260-corpus-review.md','theory260-corpus-review.json','theory260-policy.md','theory260-policy-readiness.json')],
      'automatic_promotions':0})
    install('halo-deltas/theory260/manifest.json',json_data(hm))
    panel=seal({'schema':'Theory260Closure-v1','baseline_commit':'b1482742c050345b808b917e468e8c1e28f91646',
      'started_epoch':start,'ended_epoch':time.time(),'checks':checks,'passed':sum(checks.values()),'failures':0,
      'tests':{'command':"PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python -m unittest discover -s apoly -p 'test_theory260*.py'",'returncode':test.returncode,'stdout':test.stdout,'stderr':test.stderr},
      'formal_receipt':pin('theory260-formal-receipt.json'),'heldout_outcomes':stats,
      'atlas_counts':{c:len(atlas[c]) for c in cols},'grammar_count':len(gr),'coordinate_count':492,'source_role_count':111948,
      'automatic_promotions':0,'all_benchmark_hard_gates_remain_open':True,
      'lanes':{'blind_halo':'fresh four-client pass','conditioned_halo':'fresh four-client pass, no hard discharge',
        'corpus':'three primary sources; mirror read-only','orthogonal':'branching-family representability and adjunction/finality separators',
        'trajectory_policy':'exact exports and readiness evaluated; training intentionally withheld','Lean':'two selected conditional ring identities checked'}})
    install('theory260-closure-panel.json',json_data(panel))
    works=[]
    for w in range(38431,38455):
        p=f'work-{w}.md';refs=re.findall(r'\]\(([^)]+)\)',(ROOT/p).read_text())
        assert refs and all((ROOT/r).is_file() for r in refs),(w,refs)
        ep=f'evidence/Theory260-work-{w}-v1.json'
        install(ep,json_data(seal({'schema':'Theory260WorkEvidence-v1','work':w,'record':pin(p),'references':[pin(r) for r in refs],
          'authority':'work/provenance index; individual claims retain their linked scope','automatic_promotions':0})))
        works.append({'work':w,**pin(p),'evidence':pin(ep)})
    install('theory260-work-manifest.json',json_data(seal({'schema':'Theory260WorkManifest-v1','work_range':[38431,38454],'records':works,'automatic_promotions':0})))
    paths={str(p.relative_to(ROOT)) for pat in ('theory260*','adjudication/theory260/**/*','atlas-deltas/theory260/**/*','apoly/*theory260*.py','evidence/Theory260-work-*-v1.json') for p in ROOT.glob(pat) if p.is_file() and p.name!='theory260-artifact-manifest.json'}
    paths.update(['halo-deltas/theory260/manifest.json','env-lean/EnvLean/Theory260TransferComposition.lean','typed-complex.md','global-relation-complex-roadmap.md'])
    paths.update(f'work-{w}.md' for w in range(38431,38455))
    install('theory260-artifact-manifest.json',json_data(seal({'schema':'Theory260ArtifactManifest-v1','artifacts':[pin(p) for p in sorted(paths)],
      'frozen_core_preserved':True,'live_hardening_is_postheldout':True,'automatic_promotions':0})))
    print(json.dumps({'passed':len(checks),'tests':test.stderr[-300:],'artifacts':len(paths),'atlas_counts':panel['atlas_counts'],'grammar':len(gr)}))

if __name__=='__main__':close()
