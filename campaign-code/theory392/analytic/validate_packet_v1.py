from pathlib import Path
import json,hashlib,functools,ast
P=Path(__file__).parent
load=lambda n:json.load(open(P/n))
@functools.lru_cache(None)
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
a=json.load(open('campaign-code/theory392/root/assignment-analytic-v1.json'));records=load('proposed-records-v1.json')['records'];tests=load('test-results-v1.json')['tests'];bindings=load('binding-handoff-v1.json')['rows']
assert {r['ordinal']for r in records}=={r['ordinal']for r in a['tests']}
assert len(records)==len(tests)==21 and len(bindings)==950
assert len(load('source-action-results-v1.json')['rows'])==12 and len(load('supplemental-source-results-v1.json')['rows'])==5
assert {r['binding_row_index']for r in bindings}==set(a['binding_row_indices'])
co=json.load(open(a['inputs']['current_coverage']['path']))['rows']
for r in bindings:
 x=co[r['binding_row_index']]
 for k in ['commitment_id','facet_id','original_question','original_completion_test']:assert r[k]==x[k]
 assert r['all_historical_context_indices']==x['all_context_indices']
 assert not r['whole_binding_closed'] and not r['new_original_literal_predicate_executed']
for r in records:
 assert r['full_test_ref']['json_pointer']=='/tests/'+str(r['ordinal']-1)
 assert r['full_test_ref']['manifest']==a['inputs']['portfolio']
 assert not r['full_parent_closed'] and not r['native_composable']
 for e in r['evidence']:assert digest(e['path'])==e['sha256']
 assert r['remaining_operand'] and r['next_exact_test']
for p in P.glob('*.py'):ast.parse(p.read_text())
s=load('stein-routes-output-v1.json');assert s['checker_calls']==12 and s['actual_distinct_actions']==2 and s['mathematical_family_count']==1 and not s['learned_advantage']
assert s['frozen_question_sha256']==digest(str(P/'trajectory-question-frozen-v1.json'))
b=load('pb-summary-v1.json');assert all(x['status']=='rejected'for x in b['cases'][2:]) and len(b['cases'])==6
assert load('pb-bulk-output-v1.json')['eigenbasis_rank']==8
assert load('pb-endpoint-output-v1.json')['eigenbasis_rank']==16
assert not load('pb-endpoint-output-v1.json')['stationary']
e=load('effort-v1.json');assert e['paper_to_execution_fraction']>=.4 and e['source13_credit']==0
checks=dict(schema='Theory392AnalyticValidation-v1',status='passed',scope='new packet integrity, predicate conservation, output contracts and Python syntax; no old mathematical replay',tests=21,literal_sources=12,supplements=5,new_external_dependencies=2,bindings=950,stein_calls=12,independent_stein_families=1,source13_credit=0,automatic_promotions=0)
(P/'validation-v1.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks))
