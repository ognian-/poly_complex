"""Validate the new campaign's evidence and publications, not all old theorems."""
import gzip,json,re,subprocess,time
from collections import Counter
from theory257_adjudication import ROOT,file_sha,install,json_data,digest
from theory257_role_kernels import SnapshotSources
from theory258_bulk_selection import selected
from theory258_merge import read_rows
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(d):return {**d,'digest':digest_value(d)}

def close():
    began=time.time();checks={};sample=selected();old=read_rows('adjudication/theory257/operational-records-v1.jsonl.gz')
    new=read_rows('adjudication/theory258/new-reviewed-records-v1.jsonl.gz')
    registry='adjudication/theory258/operational-records-v1.jsonl.gz';union=read_rows(registry)
    checks['disjoint_complete_registry']=len(new)==27987 and len(old)==27987 and len(union)==55974 and len({r['id'] for r in union})==55974
    checks['old_records_byte_semantics_preserved']=union[:len(old)]==old
    checks['new_payload_identity']={r['id']:r['payload_sha256'] for r in new}=={r['record_id']:r['payload_sha256'] for r in sample}
    checks['new_source_roles_not_proof_or_execution']=all(r['semantic_review_complete'] is True and r['mathematical_claim_verified'] is False and r['executable'] is False and r['automatic_promotions']==0 for r in new)
    s=SnapshotSources()
    for r in sample:s.selected_occurrence(r)
    config=load('theory258-reviewed-inputs.json');sources={}
    for p in config['inputs']:
        assert file_sha(ROOT/p['path'])==p['sha256']
        assert file_sha(ROOT/p['main_review_argument'])==p['argument_sha256']
        for r in read_rows(p['path']):
            for ref in r.get('support_sources',[]):
                if isinstance(ref,dict) and ref.get('path') and ref.get('sha256'):
                    s.raw(ref['path'],ref['sha256'])
    checks['all_selected_source_occurrences_and_support_pins']=all(s.verify_unchanged().values())
    strict=load(config['strict_native_memory_audit']['path'])
    checks['strict_native_memory_audit']=strict['selected']==2104 and strict['all_payloads_and_loop_operands_identical']
    freeze=load('adjudication/theory258/lowering-freeze-v1.json')
    checks['heldout_implementation_unchanged']=all(file_sha(ROOT/p)==h for p,h in freeze['files'].items())
    run=load('adjudication/theory258/heldout-search-v1.json')
    checks['heldout_questions_and_main_answers_unchanged']=(run['question_sha256']==file_sha(ROOT/'theory258-blind-questions.json') and run['main_answers_pre_key_sha256']==file_sha(ROOT/'theory258-heldout-main-answers.md'))
    checks['full_review_registry_used_in_heldout']=all(q['result']['review_registry']['count']==55974 and q['result']['review_registry']['sha256']==file_sha(ROOT/registry) for q in run['questions'])
    checks['equal_four_card_caps']=len(run['questions'])==12 and all(len(q['result'][arm]['portfolio'])<=4 for q in run['questions'] for arm in ('metadata','reviewed_roles','interpretations'))
    native=load('adjudication/theory258/constructor-native-v1.json')
    checks['five_families_seven_native_cases']=native['constructor_families']==5 and len(native['cases'])==7 and native['code_sha256']==file_sha(ROOT/'apoly/theory258_constructors.py')
    acceptance=load('adjudication/theory258/constructor-feedback-v1.json');hp=load('adjudication/theory258/heldout-probes-v1.json')
    events=acceptance['cases']+hp['probes']
    checks['ten_actual_events_no_feedback_checker_replay']=len(events)==10 and all(e['feedback']['original_question_discharged'] is False and e['feedback']['checker_accounting']=={'construction_calls':1,'additional_feedback_constructor_calls':0} for e in events)
    checks['three_fresh_heldout_receivers']=len(hp['probes'])==hp['actual_constructor_calls']==3 and hp['max_per_question']==1
    review_path='adjudication/theory258/heldout-review-v1.json'
    review=load(review_path)
    reviewed_cards={(c['question_id'],c['arm'],c['rank']):c for c in review['cards']}
    expected_cards={}
    for q in run['questions']:
        for arm in ('metadata','reviewed_roles','interpretations'):
            for rank,c in enumerate(q['result'][arm]['portfolio'],1):
                expected_cards[(q['id'],arm,rank)]=c
    checks['independent_review_covers_every_returned_card']=(len(review['cards'])==len(reviewed_cards)==len(expected_cards)==143
      and reviewed_cards.keys()==expected_cards.keys()
      and all(reviewed_cards[k]['card_id']==c['id'] and reviewed_cards[k]['source']['path']==c['source']['path']
        and reviewed_cards[k]['source']['sha256']==c['source']['sha256'] for k,c in expected_cards.items()))
    checks['independent_review_pins_and_blindness']=(all(file_sha(ROOT/p)==h for p,h in review['frozen_inputs'].items())
      and all(file_sha(ROOT/p)==h for p,h in review['source_validation']['pins'].items())
      and review['blindness']['card_grades_frozen_before_key'] is True
      and review['blindness']['implementation_or_search_tuning'] is False
      and review['automatic_promotions']==0)
    grades_valid=True
    for arm,aggregate in review['aggregate'].items():
        rows=[c for c in review['cards'] if c['arm']==arm]
        counts=Counter(c['grade'] for c in rows)
        grades_valid &= len(rows)==aggregate['cards'] and all(counts[g]==aggregate[g] for g in ('mechanism','partial','false'))
        grades_valid &= len({c['question_id'] for c in rows if c['grade']=='mechanism'})==aggregate['mechanism_question_coverage']
        grades_valid &= len({c['question_id'] for c in rows if c['grade'] in ('mechanism','partial')})==aggregate['useful_question_coverage']
    checks['review_metrics_reconstructed_from_individual_judgments']=bool(grades_valid)
    ap='atlas-deltas/theory258/atlas/manifest-v2.json';am=load(ap);atlas=fast_materialize(ap)
    checks['atlas_reconstructs']=digest_value(atlas)==am['target_semantic_digest']
    gp='atlas-deltas/theory258/grammar-manifest-v2.json';gm=load(gp);grammar=reconstruct_grammar(gp)
    checks['grammar_reconstructs']=digest_value(grammar)==gm['target_digest'] and gm['delta_length']==13
    checks['atlas_default_uses_new_registry']=atlas['review_registry']['sha256']==file_sha(ROOT/registry) and atlas['review_registry']['count']==55974
    from theory258_publication import contract_metadata
    from theory258_lowering import NATIVE_FORMS
    new_grammar=grammar[-13:]
    checks['publication_receiver_guards_and_request_authority']=all(
      set(NATIVE_FORMS[r['manual_native_api']['kind']]['guards'])<=set(r['guards'])
      if r['manual_native_api'] and r['manual_native_api']['kind'] in NATIVE_FORMS
      else (r['manual_native_api'] is not None or ('request' in r['status'] and 'no supplied native API' in r['residual']))
      for r in new_grammar)
    live=load('adjudication/theory258/live-search-smoke-v2.json');cm=load('theory258-coordinate-delta-v2.json')
    checks['coordinate_support_provenance_and_floating_meaning']=(all(
      r['source_review_ledger']['sha256']==file_sha(ROOT/r['source_review_ledger']['path'])
      and all(file_sha(ROOT/ref['path'])==ref['sha256'] for ref in r['support_sources']) for r in cm['records'])
      and all('floating' in r['observer'] and 'floating' in r['normalization']
        for r in cm['records'] if r['authority'].startswith('floating')))
    checks['published_search_uses_new_atlas_and_coordinates']=live['global_coverage']['typed_coordinates']==cm['target_count'] and live['source_versions'].get(ap)==file_sha(ROOT/ap) and live['review_registry']['count']==55974
    checks['five_append_only_coordinate_refinements']=cm['new_count']==5 and all(r.get('clarifies_prior_coordinate') for r in cm['records'])
    checks['benchmark_hard_state_unchanged']=file_sha(ROOT/'benchmark-clients/manifest-v31.json')==load('theory258-blind-questions.json')['baseline']['benchmark_manifest_sha256']
    policy=load('adjudication/theory258/policy-readiness-v1.json')
    checks['policy_families_not_inflated']=policy['trajectories']==10 and policy['families_upper_bound']==5 and policy['trained'] is False and policy['reinforcement_enabled'] is False
    tests=subprocess.run(['python','-m','unittest','discover','-s','apoly','-p','test_theory258*.py'],cwd=ROOT,text=True,capture_output=True)
    checks['campaign_tests_pass']=tests.returncode==0
    lean=subprocess.run(['./lean-env.sh','lake','env','lean','EnvLean/Theory258SectionCorrection.lean'],cwd=ROOT,text=True,capture_output=True)
    axioms=re.findall(r'depends on axioms:\s*\[([^\]]*)\]',lean.stdout)
    checks['selective_Lean_algebra_checked']=lean.returncode==0 and len(axioms)==2 and all({v.strip() for v in a.split(',') if v.strip()}<={'propext'} for a in axioms)
    works=seal({'schema':'Theory258WorkManifest-v1','parent_last_work':38400,'work_range':[38401,38414],
      'records':[{'work':w,**pin(f'work-{w}.md')} for w in range(38401,38415)],'automatic_promotions':0})
    install('theory258-work-manifest-v2.json',json_data(works))
    halo_paths=['theory258-halo-blind.md','theory258-blind-questions.json','theory258-heldout-main-answers.md',
      'theory258-heldout-independent-review.md','theory258-corpus-review.md','theory258-corpus-2026-addendum.md',
      'theory258-corpus-integration.md','theory258-policy.md','theory258-search-findings.md','theory258.md']
    halo=seal({'schema':'Theory258HaloManifest-v1','parent_manifest':'halo-deltas/theory257/manifest.json',
      'parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory257/manifest.json'),
      'blind_input_manifest':'benchmark-clients/manifest-v31.json','published_registry_manifest':'benchmark-clients/manifest-v31.json',
      'fresh_blind_subagent':True,'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'packets':[pin(p) for p in halo_paths],'automatic_promotions':0})
    install('halo-deltas/theory258/manifest-v2.json',json_data(halo))
    panel=seal({'schema':'Theory258Closure-v1','checks':checks,'passed':sum(checks.values()),'failures':sum(not v for v in checks.values()),
      'baseline_commit':'dc82908204e6f6958f482cb10d36b84745a2721a','started_epoch':began,'ended_epoch':time.time(),
      'source_snapshot_files_checked':len(s.pins),'source_registry_count':55974,'new_source_roles':27987,
      'atlas_semantic_digest':am['target_semantic_digest'],'grammar_semantic_digest':gm['target_digest'],
      'tests':{'returncode':tests.returncode,'stdout':tests.stdout,'stderr':tests.stderr},
      'Lean':{'returncode':lean.returncode,'stdout':lean.stdout,'stderr':lean.stderr,'scope':'two single-ring section-correction identities only'},
      'automatic_promotions':0,'all_benchmark_hard_gates_remain_open':True})
    if not all(checks.values()):print(json.dumps(panel,indent=2));raise ValueError('closure incomplete')
    install('theory258-closure-panel-v2.json',json_data(panel))
    paths=sorted({str(p.relative_to(ROOT)) for pattern in ('theory258*','adjudication/theory258/**/*','atlas-deltas/theory258/**/*','apoly/*theory258*.py') for p in ROOT.glob(pattern) if p.is_file() and p.name not in ('theory258-artifact-manifest.json','theory258-artifact-manifest-v2.json')})
    paths+=['halo-deltas/theory258/manifest-v2.json','env-lean/EnvLean/Theory258SectionCorrection.lean','global-relation-complex-roadmap.md']
    manifest=seal({'schema':'Theory258ArtifactManifest-v1','artifacts':[pin(p) for p in sorted(set(paths))],
      'automatic_promotions':0,'scope':'includes disclosed pre-freeze failures and superseded intermediate source packets'})
    install('theory258-artifact-manifest-v2.json',json_data(manifest))
    print(json.dumps({'checks':checks,'artifacts':len(manifest['artifacts']),'source_files':len(s.pins)}))

if __name__=='__main__':close()
