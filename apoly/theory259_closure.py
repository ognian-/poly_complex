"""Validate new dependencies and publish closure, not replay historical mathematics."""
import gzip,json,re,subprocess,time
from collections import Counter
from theory257_adjudication import ROOT,file_sha,install,json_data,digest
from theory257_role_kernels import SnapshotSources,sha
from theory258_merge import read_rows
from theory259_bulk_selection import selected
from theory259_evaluate import verify_freeze
from theory259_publication import PA,PG,PC,REG,OUT_ATLAS,OUT_GRAMMAR,OUT_COORD,verify_main_inputs,specs
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(d):return {**d,'digest':digest_value(d)}
def lines(p):return [json.loads(x) for x in (ROOT/p).read_text().splitlines()]

def close():
    started=time.time();checks={};verify_main_inputs();freeze=verify_freeze()
    sample=selected();old=read_rows('adjudication/theory258/operational-records-v1.jsonl.gz')
    fresh=read_rows('adjudication/theory259/new-reviewed-records-v1.jsonl.gz');union=read_rows(REG)
    checks['disjoint_complete_third_tranche']=(len(sample)==len(fresh)==27987 and len(old)==55974
      and len(union)==len({r['id'] for r in union})==83961 and not({r['id'] for r in old}&{r['id'] for r in fresh}))
    checks['older_registry_preserved']=union[:len(old)]==old
    checks['actual_selected_payloads_preserved']={r['id']:r['payload_sha256'] for r in fresh}=={r['record_id']:r['payload_sha256'] for r in sample}
    checks['roles_are_not_proofs_or_executable_bindings']=all(r['semantic_review_complete'] is True and
      r['mathematical_claim_verified'] is False and r['executable'] is False and r['automatic_promotions']==0 for r in fresh)
    config=load('theory259-reviewed-inputs.json');source_reader=SnapshotSources()
    for r in sample:source_reader.selected_occurrence(r)
    support_pins={}
    for spec in config['inputs']:
        for row in read_rows(spec['path']):
            for ref in row.get('support_sources',[]):
                if isinstance(ref,dict) and ref.get('path') and ref.get('sha256'):
                    p,h=ref['path'],ref['sha256'];assert p not in support_pins or support_pins[p]==h
                    support_pins[p]=h
    checks['all_role_support_pins']=all(sha(source_reader._read(p))==h for p,h in support_pins.items())
    checks['all_selected_occurrences_resolve']=all(source_reader.verify_unchanged().values())
    audit=load(config['strict_native_memory_audit']['path'])
    checks['strict_projection_keeps_2177_payloads_and_operands']=audit['selected']==2177 and all(audit[k] for k in
      ('all_selected_payloads_preserved','all_native_operand_contexts_preserved','strict_emitter_used_from_outset','all_source_pins_unchanged'))
    corrections=load('adjudication/theory259/bulk-address-corrections-v1.json')['records']
    checks['four_identity_rejections_not_theorem_refutations']=len(corrections)==4 and all(
      r['retained_claim']['receipt_identity_compatible'] is False and r['retained_claim']['underlying_mathematical_theorem_disproved'] is False for r in corrections)
    cal=load('adjudication/theory259/bulk-calibration-v1.json')
    checks['208_nested_calibration_roles']=cal['source_roles_complete']==208 and cal['pending_coordinate_roles']==0
    checks['frozen_engine_and_deck_unchanged']=freeze['descriptor_count']==55 and freeze['reviewed_records']==55974
    run=json.loads(gzip.decompress((ROOT/'adjudication/theory259/heldout-retrieval-v1.json.gz').read_bytes()))
    checks['hand_answers_pre_key_unchanged']=run['main_hand_answers_sha256']==file_sha(ROOT/'theory259-hand-answers.md')
    checks['all_arms_used_same_parent_registry']=len(run['questions'])==16 and all(
      q['run']['review_registry']['count']==55974 and q['run']['global_coverage']['all_records_discoverable']==280031 for q in run['questions'])
    cards=lines('adjudication/theory259/heldout-cards-v2.jsonl');grades=lines('adjudication/theory259/heldout-source-grades-v1.jsonl')
    key=lambda r:(r['question_id'],r['arm'],r['rank']);gby={key(r):r for r in grades}
    checks['246_actual_cards_independently_source_graded']=len(cards)==len(grades)==len(gby)==246 and all(
      gby[key(r)]['id']==r['card']['id'] and gby[key(r)]['key_read'] is False and gby[key(r)]['root_handanswers_read'] is False for r in cards)
    checks['four_card_caps']=all(v<=4 for v in Counter((r['question_id'],r['arm']) for r in cards).values())
    # Decode the earlier concatenated pretty objects without changing any rankings.
    text=(ROOT/'adjudication/theory259/heldout-cards-v1.jsonl').read_text();dec=json.JSONDecoder();decoded=[]
    while text.strip():
        text=text.lstrip();obj,n=dec.raw_decode(text);decoded.append(obj);text=text[n:]
    checks['lossless_card_serialization_repair']=decoded==cards
    gradepins={}
    for row in grades:
        for ref in row['source_checks']:
            p,h=ref['path'],ref['actual_sha256'];assert p not in gradepins or gradepins[p]==h;gradepins[p]=h
    checks['all_heldout_source_grade_pins']=all(file_sha(ROOT/p)==h for p,h in gradepins.items())
    evaluation=load('adjudication/theory259/search-evaluation-v1.json')
    for arm,a in evaluation['aggregates'].items():
        rows=[r for r in grades if r['arm']==arm];ct=Counter(r['grade'] for r in rows)
        assert all(ct[k]==a[k] for k in ('M','P','F')) and len(rows)==a['cards']
        assert len({r['question_id'] for r in rows if r['grade']=='M'})==a['mechanism_questions']
    checks['source_grade_metrics_reconstructed']=True
    probes=load('adjudication/theory259/heldout-probes-v1.json');executed=[r for r in probes['decisions'] if r['constructor_calls']]
    checks['eight_actual_probes_with_correct_outcomes']=len(executed)==8 and Counter(r['receipt']['adjudication']['result']['status'] for r in executed)=={'constructed':6,'obstructed':2}
    checks['no_probe_claims_benchmark_discharge']=all(r['original_benchmark_discharged'] is False and
      r['receipt']['actual_constructor_calls']==1 and r['receipt']['manual_card_cap']==4 and
      r['receipt']['feedback']['original_question_discharged'] is False for r in executed)
    dev=load('adjudication/theory259/development-v2.json')
    checks['ten_distinct_development_receivers']=len(dev['cases'])==len({r['kind'] for r in dev['cases']})==10
    native=load('adjudication/theory259/receivers-native-v1.json')
    checks['eleven_native_adapted_algebraic_cases']=len(native['cases'])==11 and native['automatic_promotions']==0
    policy=load('adjudication/theory259/policy-readiness-v1.json');events=lines('adjudication/theory259/trajectories-v1.jsonl')
    checks['policy_data_and_honest_readiness']=(len(events)==policy['trajectories']==18 and
      len({e['kind'] for e in events})==policy['api_kind_family_upper_bound']==12 and not policy['trained'] and not policy['reinforcement_enabled'] and not policy['whole_lineage_holdout'])
    corpus=load('adjudication/theory259/corpus-pilots-v1.json')
    checks['mirrored_primary_source_pins']=all(file_sha(ROOT/p)==h for p,h in corpus['sources'].items())
    checks['finite_corpus_pilot_scope']=corpus['admissible_cut']['admissible'] and not corpus['separation_hostile']['admissible'] and not corpus['compatibility_hostile']['admissible'] and len(corpus['arrow_reflector_Hom_counts'])==5
    am=load(OUT_ATLAS);atlas=fast_materialize(OUT_ATLAS);gm=load(OUT_GRAMMAR);grammar=reconstruct_grammar(OUT_GRAMMAR);cm=load(OUT_COORD)
    checks['append_only_atlas_reconstructs']=digest_value(atlas)==am['target_semantic_digest'] and am['parent_manifest']==PA
    checks['fourteen_guarded_grammar_interfaces']=digest_value(grammar)==gm['target_digest'] and gm['delta_length']==14 and gm['parent_manifest']==PG
    ng=grammar[-14:]
    checks['ten_manual_apis_no_automatic_binding']=sum(r['manual_native_api'] is not None for r in ng)==10 and all(r['semantic_executable'] is False and r['executor'] is None for r in ng)
    checks['api_failure_statuses_preserved']=all('rejected' in r['manual_native_api']['result_statuses'] and
      'do not prove mathematical nonexistence' in r['manual_native_api']['failure_semantics'] for r in ng if r['manual_native_api'])
    checks['current_publication_and_registry_pins']=load('theory259-publication.json')['grammar']['sha256']==file_sha(ROOT/OUT_GRAMMAR) and atlas['review_registry']['count']==83961 and atlas['review_registry']['sha256']==file_sha(ROOT/REG)
    reviews={r['record_id']:r for r in lines('adjudication/theory259/coordinate-review-v1.jsonl')}
    checks['seven_value_preserving_coordinate_refinements']=cm['new_count']==7 and cm['target_count']==485 and all(
      r['values']==reviews[r['clarifies_prior_coordinate']]['coordinate_contract']['values'] for r in cm['records'])
    byold={r['clarifies_prior_coordinate']:r for r in cm['records']}
    checks['float_and_axis_corrections']=(byold['coord-t200-cyclic-cdf-n8']['authority'].startswith('floating') and
      byold['coord-rdic-forman-d4']['axes'][1]['labels']==['curvature','multiplicity'] and
      byold['coord-t235-syndrome-entropy']['axes'][0]['labels'][2]=='hidden-increment-count')
    smoke=load('adjudication/theory259/live-search-smoke-v2.json')['run']
    checks['current_live_full_atlas_and_reviewed_registry']=smoke['global_coverage']['all_records_discoverable']==280119 and smoke['global_coverage']['typed_coordinates']==485 and smoke['review_registry']['count']==83961 and len(smoke['fused']['portfolio'])<=4
    checks['current_live_code_and_sources_pinned']=smoke['source_versions']['apoly/theory259_live_search.py']==file_sha(ROOT/'apoly/theory259_live_search.py') and smoke['source_versions'][OUT_ATLAS]==file_sha(ROOT/OUT_ATLAS)
    bp=next(p for p in load('theory259-blind-questions.json')['baseline']['pins'] if p['path']=='benchmark-clients/manifest-v31.json')
    checks['all_fifteen_hard_benchmark_gates_unchanged']=file_sha(ROOT/bp['path'])==bp['sha256']
    test=subprocess.run(['python','-m','unittest','discover','-s','apoly','-p','test_theory259*.py'],cwd=ROOT,text=True,capture_output=True)
    checks['all_campaign_tests_pass']=test.returncode==0
    halo=seal({'schema':'Theory259HaloManifest-v1','parent_manifest':'halo-deltas/theory258/manifest-v2.json',
      'parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory258/manifest-v2.json'),
      'blind_input_manifest':bp['path'],'published_registry_manifest':bp['path'],'hard_obligations_discharged':0,
      'all_fifteen_hard_gates_remain_open':True,'fresh_worker_instances':2,
      'sentinel_context':'new baseline-only evidence role on reused reviewer; prior context disclosed; not whole-lineage blind',
      'packets':[pin(p) for p in ('theory259-halo-blind.md','theory259-halo-conditioned.md','theory259-blind-questions.json',
        'theory259-heldout-source-review.md','theory259-corpus-integration.md','theory259-policy.md')],'automatic_promotions':0})
    install('halo-deltas/theory259/manifest.json',json_data(halo))
    works=[]
    for w in range(38415,38431):
        p=f'work-{w}.md';assert (ROOT/p).is_file()
        refs=re.findall(r'\]\(([^)]+)\)',(ROOT/p).read_text());local=[r for r in refs if (ROOT/r).is_file()]
        receipt=seal({'schema':'Theory259WorkEvidence-v1','work':w,'record':pin(p),'references':[pin(r) for r in local],
          'authority':'work/provenance index only; constituent claims retain individual scope','automatic_promotions':0})
        ep=f'evidence/Theory259-work-{w}-v1.json';install(ep,json_data(receipt));works.append({'work':w,**pin(p),'evidence':pin(ep)})
    install('theory259-work-manifest.json',json_data(seal({'schema':'Theory259WorkManifest-v1','work_range':[38415,38430],
      'records':works,'automatic_promotions':0})))
    panel=seal({'schema':'Theory259Closure-v1','baseline_commit':'c908a55c36be8fbb3a0c946af17f99a9159f9ae9',
      'started_epoch':started,'ended_epoch':time.time(),'goal_started_epoch':1790306780,
      'campaign_elapsed_seconds_at_validation':time.time()-1790306780,'checks':checks,
      'passed':sum(checks.values()),'failures':sum(not v for v in checks.values()),
      'selected_source_files':len(source_reader.pins),'role_support_files':len(support_pins),'heldout_source_files':len(gradepins),
      'tests':{'returncode':test.returncode,'stdout':test.stdout,'stderr':test.stderr},
      'Lean':'intentional selective no-op; no kernel-checked authority claimed for new proofs',
      'reviewed_registry_count':83961,'automatic_promotions':0,'all_benchmark_hard_gates_remain_open':True})
    if not all(checks.values()):print(json.dumps(panel,indent=2));raise ValueError('closure incomplete')
    install('theory259-closure-panel.json',json_data(panel))
    paths=sorted({str(p.relative_to(ROOT)) for pattern in ('theory259*','adjudication/theory259/**/*',
      'atlas-deltas/theory259/**/*','apoly/*theory259*.py','evidence/Theory259-work-*-v1.json')
      for p in ROOT.glob(pattern) if p.is_file() and p.name!='theory259-artifact-manifest.json'})
    paths+=['halo-deltas/theory259/manifest.json','global-relation-complex-roadmap.md']+[f'work-{w}.md' for w in range(38415,38431)]
    install('theory259-artifact-manifest.json',json_data(seal({'schema':'Theory259ArtifactManifest-v1',
      'artifacts':[pin(p) for p in sorted(set(paths))],'automatic_promotions':0,
      'scope':'includes preserved draft grammar, pre-fix development and serialization artifacts; final pointers authoritative'})))
    print(json.dumps({'checks':checks,'artifacts':len(set(paths)),'test_summary':test.stderr[-300:]}))

if __name__=='__main__':close()
