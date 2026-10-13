from pathlib import Path
import json,gzip,hashlib
from fractions import Fraction as Q
D=Path(__file__).parent;R=D.parents[2]
def read(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def checkpin(p):
 b=(R/p['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
 if 'bytes' in p:assert len(b)==p['bytes'],p['path']
A=read(R/'campaign-code/theory401/root/assignment-analytic-v1.json');B=read(D/'binding-handoff-v1.json.gz');C=read(R/A['inputs']['current_coverage']['path'])
assert len(B['rows'])==950
for b,idx,pair in zip(B['rows'],A['binding_row_indices'],A['binding_pairs']):
 c=C['rows'][idx];assert[b['commitment_id'],b['facet_id']]==pair
 for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','literal_question_and_guard_input','all_context_indices','current_precise_scoped_residuals','current_completed_clause_inputs']:assert b[k]==c.get(k),(idx,k)
 assert not b['facet_closed'] and not b['broader_parent_closed']
tests=read(D/'per-test-results-v1.json')['records'];assert {t['ordinal']for t in tests}=={t['ordinal']for t in A['tests']}
for t in tests:
 assert t['actual_receiver']==t['actual_changed_receiver'];assert t['actual_receiver']!=t['original_test']['actual_receiver']
 assert all(t[k] for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test'])
 assert type(t['native_ports']) is int and t['native_ports']==0
 for p in t['evidence']:checkpin(p)
assert len(read(D/'facet-results-v1.json')['facets'])==257
assert len(read(D/'parent-results-v1.json')['parents'])==17
discs=read(D/'discovery-consumer-results-v1.json')['rows'];assert len(discs)==265
assert {(x['discovery_id'],x['consumer_test_ordinal'])for x in discs}=={(x['discovery_id'],x['consumer_test_ordinal'])for x in A['additional_accepted_scope']['mandatory_current_discovery_pairs']}
s=read(D/'source-actions-v1.json');assert len(s['literal'])==12 and len(s['supplemental'])==8 and len(s['new_primary_sources'])==1
assert {x['source_action_ordinal']for x in s['literal']}==set(A['literal_source_action_ordinals'])
assert {x['source_id']for x in s['supplemental']}==set(A['supplemental_source_ids'])
for p in read(D/'source-read-pins-v1.json'):
 checkpin(p);b=(R/p['current_excerpt_path']).read_bytes();assert hashlib.sha256(b).hexdigest()==p['excerpt_sha256']==p['current_excerpt_sha256']
for p in read(D/'external-source-read-pins-v1.json'):checkpin(p)
for p in read(D/'producer-revisit-output-v1.json')['rows']:checkpin(p['immutable_snapshot'])
for p in read(D/'advisory-packet-v1.json')['files'].values():checkpin(p)
# Check exact numerical qualifications from the saved changed experiments, not new proof replay.
for row in read(D/'coupled-npt-output-v1.json')['changed_valid']:
 assert Q(row['changed_ratio'][1])<Q(row['base_ratio'][0])
 assert Q(row['positive_eigenvalue_floor'][0])>0
 assert all(Q(a[1])<0 for a in row['partial_transpose_minima'])
 assert row['strict_improvement_with_positive_NPT_state']
for row in read(D/'transported-domain-output-v1.json')['rows']:
 assert row['constants_killed'] and row['both_reversible_forms']
 assert Q(row['row_remainder_bound'][1])<Q(row['uniform_infinite_remainder_bound'])
 assert Q(row['weighted_column_remainder_bound'][1])<Q(row['uniform_infinite_remainder_bound'])
star=read(D/'star-spectrum-output-v1.json')['changed_exact_coincident_family']
assert len(star['poles'])==8 and len(star['radial_nonpole_roots'])==7
assert star['poles'][-1]['radial_pole_dimension']==2 and star['poles'][-1]['full_pole_dimension']==17
assert all(r['negative_left'] and r['positive_right'] and r['unique_by_positive_derivative'] for r in star['radial_nonpole_roots'])
for row in read(D/'metric-gamma-output-v1.json')['rows']:
 j=Q(row['Jacobian_determinant']);c=Q(row['rank8_action_determinant']);assert c==j**8
 assert Q(row['dual_coefficient_action_determinant'])==1/c
 assert Q(row['induced_metric_determinant'])==c*c
 assert Q(row['dual_metric_determinant_ratio'])==1/(c*c)
cli=read(D/'perpetuity-cli-output-v1.json');alllaw=read(D/'perpetuity-output-v1.json')
assert cli==alllaw['changed_valid'][1]
assert len(alllaw['hostiles'])==4 and all('rejected'in x for x in alllaw['hostiles'])
eff=read(D/'effort-v1.json');assert eff['substantive_units']==75 and eff['paper_implementation_units']==43
assert eff['paper_implementation_units']*4>=eff['substantive_units'] and eff['reading_admin_replay_credit']==0 and eff['other_lane_primary_credit']==0
for p in D.iterdir():
 if p.is_file():assert p.stat().st_size<100_000_000
out={'schema':'Theory401AnalyticValidation-v1','passed':True,'tests':21,'bindings':950,'literal_fields_exactly_preserved':True,'facets':257,'parents':17,'sources':[12,8,1],'discovery_consumers':265,'current_receiver_statement_guards_residual_next_updated_together':True,'exact_changed_output_consistency':True,'all_artifacts_below100MB':True,'native_ports':0,'automatic_promotions':0,'mathematical_authority':'Structural and exact receipt consistency. Infinite written proofs, source arguments and cross-lane producers still require root and fresh skeptical adjudication.'}
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory401AnalyticSeal-v1','files':files,'root_adoption_required':True,'automatic_promotions':0},indent=2)+'\n');print(json.dumps(out))
