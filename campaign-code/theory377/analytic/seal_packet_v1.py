from pathlib import Path
import json,gzip,hashlib,datetime
P=Path(__file__).resolve().parent
REPO=P.parents[2]
def ref(path):
 p=Path(path);b=p.read_bytes();return dict(path=str(p.relative_to(REPO)) if p.is_absolute() else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(name,v):(P/name).write_text(json.dumps(v,indent=2,ensure_ascii=False))
records=json.load(open(P/'candidate-records-v1.json'));coverage=json.load(open(P/'coverage-check-v1.json'))
source=json.load(open(P/'primary-exposure-v1.json'));inputs=json.loads(gzip.decompress((P/'full-input-v1.json.gz').read_bytes()));bindings=json.loads(gzip.decompress((P/'binding-passes-v1.json.gz').read_bytes()))
assert len(bindings)==953 and len({r['facet_id'] for r in bindings})==258
assert {(r['commitment_id'],r['facet_id']) for r in bindings}=={(r['commitment_id'],r['facet_id']) for r in inputs['incidences']}
for i,(a,b) in enumerate(zip(bindings,inputs['incidences'])):
 assert a['literal_original_operative_row']==b['original_operative_row']
 assert a['all_context_refs']==b['all_context_refs']
 assert a['complete_context_count']==len(b['complete_context_occurrences'])
assert len({r['new_receiver_local_investigation']['facet_specific_prospective_test'] for r in bindings})==258
feedback=[]
for p in sorted(P.glob('search-afterfeedback-*-v1.json')):
 j=json.load(open(p))['result']['reviewed_frontier'];assert j['library_records']==506
 feedback.append(dict(query=j['query'],raw=ref(p),complete_records_read=True,matched_ids=[r['id'] for r in j['matches']],retained_guard_feedback={
'critical':'Retrieved fixedu4 law explicitly excludes criticalu3 uniformity. The new proof supplies the strictly-above3jointregime while retaining exactu3 trace divergence and fixedHilbert escape.',
'selected':'Lexical selectedquery also returns unrelatedtheta and normalization records; only the original fractionalfeature with fullshiftedlegs is used. New selectorc>0 is explicit.',
'comparison':'Retrieved changedcusp law retains original-versus-changedTV, finitebit and native debt. The new result supplies a fractionaltransportcost and roundedTVcontract, leaving continuousTV pending.',
'entropy':'Retrieved sharpCPreset explicitly excludes optimalentropy and fixedB/E81. The new alpha_R interval preserves those exclusions.'}[p.name.split('-')[2]],automatic_promotions=0))
dump('afterfeedback-adjudication-v1.json',feedback)
qpp=[]
for r in records:
 qpp.append(dict(id=r['id'],questions=[q['question'] for q in inputs['questions'] if q['commitment_id'] in r['parents']],proposal=r['statement'],proposal_status='advisory-receiver-local',probe=dict(full_derivation=r['evidence'][0],checks=ref(P/'exact-checks-v1.json'),guard_tests=r['guards']),feedback=dict(actual_current_queries=ref(P/'afterfeedback-adjudication-v1.json'),root_complete_current_exposure=ref(P/'root-later-feedback-v1.json'),remaining_operand=r['remaining_operand']),all_records_frozen_at_assessment=True,no_claim_of_preconstructor_file_freeze=True,automatic_promotions=0))
dump('question-proposal-probe-feedback-v1.json',qpp)
trajectories=[]
for i,r in enumerate(records):
 trajectories.append(dict(trajectory_id='t377-analytic-'+str(i),family='one-reviewed-derivation-'+r['evidence'][0]['sha256'],baseline='33ead6a',atlas_config=ref(REPO/'theory376-search-current-v1.json'),question=r['parents'],proposal=r['id'],guarded_action=r['statement'],exact_guards=r['guards'],probe_evidence=r['evidence'],feedback=r['remaining_operand'],native_execution=False,manual_root_promotion_only=True,automatic_promotions=0))
dump('trajectory-advisory-v1.json',dict(trajectories=trajectories,training_performed=False,effective_training_sample_size=0,readiness_gate=False,holdouts_unscored=True,duplicate_binding_receipts_not_independent_samples=True,weights_written=False,root_deterministic_evaluation_required=True))
roles=dict(exact_source=dict(primary_spans=len(source),distinct_primary_paths=len({r['primary']['path'] for r in source}),receipt=ref(P/'primary-exposure-v1.json'),depth='Bounded pinned source spans; guards and local applications only; external dependencies not independently certified'),atlas_adapter=dict(parents=17,facets=258,bindings=953,exact_literal_tests=ref(P/'literal-facet-investigations-v1.txt'),coverage=ref(P/'coverage-check-v1.json'),prospective_tests_not_executed_constructions=True),orthogonal_surprise=dict(results=['criticaltime/geometryjointlimit invalidates uniformfixedu massloss','finitebinaryoutputTV1 forces roundedlawreceiver','infinitefixedalgebra rejects injective originalsystem transport','samephysicalGamma law has different retainedcount/metric charts'],proofs=[ref(p) for p in sorted(P.glob('*proof-v1.md'))]),roles_combined_in_one_fresh_constructor_due_to_four_slot_campaign=True,independent_skeptical_review='root to assign fresh reviewer after this seal',blind_packet_verified=dict(path='campaign-code/theory377/blind/seal-v1.json',sha256='98544ae10bc72ab79cd107c582020aa524824a2593968128f84f0f593e55aa21'),corpus_mirror_read_only=True,source_theorems_auto_promoted=0)
dump('recurrent-lanes-v1.json',roles)
advisory=dict(schema='Theory377AnalyticAdvisory-v1',baseline_commit='33ead6a',campaign_opening_commit='aff68f735e040f39f21fd203e32b996c1812c921',scope_sha256='909f95fdf015704dd3591d9cf644fbf1b62972e4116e6f5d99f5f4a39d379cd3',scope_counts=coverage,mathematical_candidates=ref(P/'candidate-records-v1.json'),proofs=[ref(p) for p in sorted(P.glob('*proof-v1.md'))],checks=ref(P/'exact-checks-v1.json'),parents=ref(P/'parent-passes-v1.json'),facets=ref(P/'facet-passes-v1.json'),bindings=ref(P/'binding-passes-v1.json.gz'),completed_inputs=ref(P/'completed-input-passes-v1.json'),source_actions=ref(P/'source-action-passes-v1.json'),local_completion_recommendations=ref(P/'local-completion-recommendations-v1.json'),question_proposal_probe_feedback=ref(P/'question-proposal-probe-feedback-v1.json'),later_current_feedback=ref(P/'afterfeedback-adjudication-v1.json'),trajectory_lane=ref(P/'trajectory-advisory-v1.json'),roles=ref(P/'recurrent-lanes-v1.json'),limitations=['No practical outward density/score implementation or native random port is claimed. Finitebit cost is an explicitCDForacle contract.','Fractionaltransportcost bound can be loose; numericalexample is not outwardcertified.','WholeLevy reset gives a lowerentropy rate and an actualtangent upperbound; optimality remainsopen.','Every parent remains pending; prospective tests are literal mathematical tests, not completed executions.','Newpendingcompanions=0 because existingfacets retain residuals.','All15hardbenchmarkgates remainOPEN; mainroot alone integrates atlas/grammar.'],automatic_promotions=0,root_adjudicated=False)
dump('advisory-v1.json',advisory)
# Self-consistent evidence seal excludes itself only, after all files are final.
files=[ref(p) for p in sorted(P.iterdir()) if p.is_file() and p.name!='seal-v1.json']
dump('seal-v1.json',dict(schema='Theory377AnalyticSeal-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files,coverage=coverage,automatic_promotions=0,authoritative_atlas_mutations=0,commits_created=0,root_adjudication_required=True))
print(json.dumps(dict(seal=ref(P/'seal-v1.json'),files=len(files),bindings=len(bindings),facets=258,candidates=len(records)),indent=2))
