from pathlib import Path
from fractions import Fraction
import json,gzip,hashlib,ast
D=Path(__file__).parent

def read(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
A=read('campaign-code/theory394/root/assignment-integral-history-v1.json');R=read(D/'per-test-results-v1.json')['tests'];P=read(D/'facet-producer-guard-passes-v1.json')['profiles'];B=read(D/'complete-binding-handoff-v1.json.gz')['rows'];S=read(D/'literal-source-coverage-v1.json')['source_actions'];U=read(D/'supplemental-source-coverage-v1.json')['sources']
assert len(R)==24 and{r['ordinal']for r in R}=={r['ordinal']for r in A['tests']}
assert len(P)==259 and len({r['facet_id']for r in P})==259
assert len(B)==750 and sorted((r['commitment_id'],r['facet_id'])for r in B)==sorted(map(tuple,A['binding_pairs']))
assert len(S)==22 and {r['source_action_ordinal']for r in S}==set(A['literal_source_action_ordinals'])
assert len(U)==3 and{r['id']for r in U}==set(A['supplemental_source_ids'])
assert all(r['actual_receiver']and r['evidence']and r['guards']and r['remaining_operand']and r['next_exact_test']and not r['original_parent_closed']for r in R)
assert all(p['new_producer_assessments']and not p['original_predicate_closed']for p in P)
assert all(not b['original_parent_closed']and not b['original_predicate_satisfied']and b['literal_original_predicates_unchanged']for b in B)
old={r['facet_id']:r for r in read('campaign-code/theory393/integral-history/facet-producer-guard-passes-v1.json')['profiles']}
for p in P:
 for key in['literal_facet_question','literal_completion_test','original_active_guards']:assert p[key]==old[p['facet_id']][key]
 assert [x['changed_mathematical_argument']for x in p['new_producer_assessments']]!=[x['changed_mathematical_argument']for x in old[p['facet_id']]['new_producer_assessments']]
checked={}
for x in R+S+U+[g for p in P for g in p['new_producer_assessments']]:
 for q in x['evidence']:
  if q['path']not in checked:checked[q['path']]=pin(q['path']);assert checked[q['path']]==q
for w in read(D/'fresh-source-read-windows-v1.json'):
 assert pin(w['source']['path'])==w['source'];lo,hi=w['lines'];assert '\n'.join(Path(w['source']['path']).read_text().splitlines()[lo-1:hi])==w['text']
for p in D.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
# Mathematical receipt consistency: these supplement the exact constructor assertions, not independent full reconstructions.
x=read(D/'work2-primary-1170-v1.json.gz');assert x['all_sectors_exhausted']and len(x['solved_sectors'])==243 and x['feasible_radius']=='6273/114625'and not x['oracle_errors']
x=read(D/'work2-winner-event-v1.json.gz');assert x['global_interval']==['1157','209200/179']and not x['next_face_valid'];assert len(x['all80_energy_certificates'])==80 and len(x['all162_primary_exclusions'])==162;assert all(Fraction(r['winner_gap_endpoint_min'])>0 for r in x['all80_energy_certificates'])
x=read(D/'two-independent-wall-fibres-v1.json');assert len(x['rows'])==9
for r in x['rows']:
 z=r['exact_stabilizer_counts'];assert z['full']+sum(z['order3'].values())+z['trivial']==r['fixed_counts']['all']
c=next(r for r in x['rows']if r['parameters']==['1/2','1/2']);assert c['fixed_counts']['all']==71319424
x=read(D/'sl2-actual-module-v1.json');assert x['N_abelianization_rank']==11 and x['induced_torsion_map']==[[14]];assert [r['H1_torsion']for r in x['homology']]==[[10],[20]]and all(r['H1_free']==0 for r in x['homology']);assert(14*10)%20==0 and len({14*i%20 for i in range(10)})==10
x=read(D/'marked-cochain-refinement-v1.json');assert len(x['all85_periods'])==85 and x['periods_exactly_preserved']and Fraction(x['fine_flat_norm_squared'])==2*Fraction(x['coarse_flat_norm_squared'])
x=read(D/'source23-corrected-receiver-comparison-v1.json');assert x['training_effective_sample_size']==0;assert all(v['exact_receiver_probes']==16 and v['native_calls']==0 for v in x['metrics'].values())
assert read(D/'source23-stage-diagnosis-v1.json')['stop_is_no_path_theorem']is False
assert read(D/'effort-accounting-v1.json')['paper_to_execution_units']==54
validation=dict(schema='Theory394IntegralValidation-v1',automatic_promotions=0,passed=True,test_count=24,facet_count=259,binding_count=750,literal_source_count=22,supplemental_source_count=3,current_evidence_digests_verified=len(checked),source_windows_verified=len(read(D/'fresh-source-read-windows-v1.json')),programs_syntax_checked=len(list(D.glob('*.py'))),literal_questions_completion_guards_preserved=True,all259_changed_arguments=True,original_parents_closed=0,mathematical_receipt_checks=['all243 primary sectors1170','80 strict winner-energy gaps and162 primary exclusions','two-wall exact stabilizer partition','actualSL2 torsion map order andcokernel','all85 refinement periods and cochain Gram2','source23 equal16 probes, native0,training0,no no-path inference'],authority='Packet coverage/digest/syntax and mathematical receipt consistency. Individual constructor exact assertions and written derivations establish local computations; not independent verification of every proof and not formal kernel certification.',command='python3 campaign-code/theory394/integral-history/validate_and_seal_v1.py')
write('validation-v1.json',validation)
packet=dict(schema='Theory394IntegralAdvisoryPacket-v1',lane='integral-history',automatic_promotions=0,root_adopted=False,root_adoption_required=True,baseline_commit='1de56b21e6de4e137d03a96f2298ccbffeb529f3',assignment=pin('campaign-code/theory394/root/assignment-integral-history-v1.json'),blind_seal=pin('campaign-code/theory394/blind-strict/seal-v1.json'),tests=pin(D/'per-test-results-v1.json'),proposed_records=pin(D/'proposed-records-v1.json'),current_receivers=pin(D/'receiver-descriptions-v1.json'),literal_bindings=pin(D/'complete-binding-handoff-v1.json.gz'),facet_guard_passes=pin(D/'facet-producer-guard-passes-v1.json'),literal_sources=pin(D/'literal-source-coverage-v1.json'),supplemental_sources=pin(D/'supplemental-source-coverage-v1.json'),derivations=pin(D/'integral-derivations-v1.md'),qualifications=pin(D/'qualification-register-v1.json'),question_proposal_probe_feedback=pin(D/'question-proposal-probe-feedback-v1.json'),effort=pin(D/'effort-accounting-v1.json'),source_reads=pin(D/'fresh-source-read-windows-v1.json'),validation=pin(D/'validation-v1.json'),source23_runtime_handoff=[pin(D/f)for f in ['source23-stage-diagnosis-v1.json','source23-unseen-questions-v1.json','source23-corrected-receiver-comparison-v1.json','source23-post-stop-view-verification-v1.json']],review_priority=['OriginalSL2 right-module/Fox/Smith map14 and the still missingincomingH3/d2.','Strict Work2 interval exclusion, winner proof, degenerate-certificate qualification and failednextface.','Actual Galoisunit recurrence and full-product section obstruction.','OriginalT4projection versus H3zero CW, actual RAAG kernel and changedtorus cone.','Allpiece local prism orientation versus3042 ungluedconnector differences.','Positive-density baker versus originalsmoothforce; source23 context-informed equalbudget semantics.'],strongest_successor=['Global Work2 primary/secondary pivot after209200/179 withall85periods andoriginal95geometry.','Original source section-to-decay/solid comparison and fullW3 differential presentation.','IncomingSL2H3/d2 and actualcokernel comparison.','Originalsmoothforce/native one-tape attachment to supplied baker/concurrent/nilmanifold receivers.','Global connector seam attachment and next actualproducthighercoherence.'],recurrent_lanes=dict(blind_halo='Root frozen strict packet before owned research.',corpus='22owned literals and3supplements with fresh windows and source-specific execution/guards.',orthogonal_reopening='ActualGamma5module map, nonspherical history graph, adjacent syzygy quotient and positive-volume cylinder.',trajectory='Source23 actual corrected393 semantic service probes and read-only bounded stage diagnosis; untrained, noRL, nativeports0.',formal='No new formal theorem; retained observer kernel used as input.',closure='Root must independently review and run campaign-wide commitment closure checker; no parent closed by this advisory packet.'))
write('advisory-packet-v1.json',packet)
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory394IntegralHistorySeal-v1',automatic_promotions=0,root_adopted=False,packet=pin(D/'advisory-packet-v1.json'),files=files,count=len(files),validation=pin(D/'validation-v1.json'),authority='Frozen advisory evidence and complete literal coverage; root admission required.'))
print(json.dumps(dict(passed=True,files=len(files),current_evidence=len(checked),tests=24,facets=259,bindings=750,paper_execution='54/100')))
