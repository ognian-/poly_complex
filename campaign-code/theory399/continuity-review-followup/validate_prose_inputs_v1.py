"""Read-only claim/authority consistency for advisory prose; no mathematics replay."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
B='campaign-code/theory399/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
 p=O/name;b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
sel=read(B+'root/selected-records-input-v4.json');dec=read(B+'root/publication-decisions-v1.json');eff=read(B+'root/paper-execution-effort-v1.json');cont=read(B+'continuity-review/validation-v2.json');traj=read(B+'review-runtime/trajectory/evaluation-v1.json');model=read(B+'review-runtime/trajectory/model-card-v1.json');runtime=read(B+'review-runtime/review-v1.json');halo=read(B+'root/conditioned-halo-v1.json')
assert len(sel['records'])==dec['record_count']==75
assert {r['authority_class']for r in sel['records']}=={'reviewed-scoped-written-result-with-selective-exact-reconstruction'}
assert len(dec['work_groups'])==14 and dec['family_count']==23
assert [g['number']for g in dec['work_groups']]==list(range(42175,42189))
assert eff['protected_fraction']=='149/417'and Fraction(eff['protected_fraction'])>=Fraction(1,4)
assert (eff['protected_implementation_units'],eff['total_substantive_units'])==('149','417')
assert (cont['parents'],cont['facets'],cont['bindings'],cont['active_contexts'],cont['completed_inputs'],cont['historical_contexts'],cont['tests'])==(63,555,2288,5211,96,5307,75)
assert (cont['literal_sources'],cont['supplemental_sources'],cont['new_discovery_questions'],cont['current_discovery_consumer_pairs'],cont['inherited_discovery_consumer_pairs'])==(46,27,158,755,548)
source=read(B+'continuity-review/source-consumer-probes-v1.json');assert len(source['rows'])==204
assert runtime['new_services']==5 and runtime['total_services']==205 and runtime['new_native_rules']==runtime['new_native_interfaces']==0
assert runtime['case_status_counts']=={'checked':10,'guard-rejected':15,'preflight-rejected':5}
assert (traj['canonical_cases'],model['raw_records'],traj['actual_checker_calls'],traj['executed_mathematical_families'])==(39,78,40,4)
assert model['training_effective_sample_size']==0 and not model['training_performed']and not model['learned_model_used']
assert model['symbolic_policy_metrics']['typed-forward']==model['symbolic_policy_metrics']['typed-reverse']
assert halo['hard_gates']==15 and halo['hard_gates_closed']==0 and len(halo['clients'])==4
assert all(dec[k]==0 for k in ['new_whole_binding_closures','new_exact_local_discharges','new_native_rules','new_native_interfaces','automatic_promotions'])
req=read(B+'continuity-review-followup/closure-prose-requirements-v1.json')
engine=(R/B/'publication-engineering/finish_campaign_v7.py').read_text()
for name in ['theory399-synthesis-v1.md','next-campaign-after-theory399-v1.md']:assert name in engine
inputs=[B+'root/selected-records-input-v4.json',B+'root/mathematical-adjudication-v4.md',B+'root/continuity-authority-v1.md',B+'root/publication-decisions-v1.json',B+'root/paper-execution-effort-v1.json',B+'root/conditioned-halo-v1.json',B+'root/blind-adjudication-v1.json',B+'root/successor-primary-frontier-v1.txt',B+'root/successor-test-portfolio-v1.json',B+'root/manual-input-v1.md',B+'continuity-review/advisory-packet-v1.json',B+'continuity-review/current-role-map-v1.json',B+'continuity-review/validation-v2.json',B+'continuity-review/new-discovery-handoff-v1.json',B+'continuity-review/source-consumer-probes-v1.json',B+'review-runtime/review-v1.json',B+'review-runtime/trajectory/evaluation-v1.json',B+'review-runtime/trajectory/model-card-v1.json',B+'publication-engineering/finish_campaign_v7.py']
vp=save('prose-input-validation-v1.json',dict(schema='Theory399AdvisoryProseInputValidation-v1',status='PASS-ADVISORY-INPUT-CONSISTENCY',inputs=[pin(p)for p in inputs],prose=[pin(O/'theory399-synthesis-draft-v1.md'),pin(O/'next-campaign-after-theory399-draft-v1.md')],closure_prose_requirements=pin(O/'closure-prose-requirements-v1.json'),counts=dict(records=75,work_records=14,root_grouped_families=23,pending_parents=63,facets=555,active_bindings=2288,completed_inputs=96,active_contexts=5211,historical_contexts=5307,tests=75,source_records=73,source_consumer_pairs=204,discovery_groups=158,discovery_consumer_pairs=755),protected_fraction='149/417',fresh_mathematical_tests_run=0,proof_or_service_authority_added=False,root_adoption_required=True,theory400_opened=False,automatic_promotions=0))
mp=save('advisory-v1.json',dict(schema='Theory399SynthesisSuccessorProseAdvisory-v1',status='READY-FOR-ROOT-PROSE-REVIEW',intended_publication_paths={'theory399-synthesis-v1.md':pin(O/'theory399-synthesis-draft-v1.md'),'next-campaign-after-theory399-v1.md':pin(O/'next-campaign-after-theory399-draft-v1.md')},validation=vp,closure_engine_review=pin(O/'closure-prose-requirements-v1.json'),root_adoption_required=True,authoritative_files_written=False,sealed_continuity_modified=False,fresh_mathematical_tests_run=0,whole_binding_closures=0,theory400_opened=False,automatic_promotions=0))
save('seal-v1.json',dict(schema='Theory399ProseAdvisorySeal-v1',packet=mp,files=[pin(p)for p in sorted(O.iterdir())if p.is_file()and p.name!='seal-v1.json'],automatic_promotions=0))
print(json.dumps(mp))
