"""Check complete owned continuity and freeze a reviewable advisory packet."""
from pathlib import Path
from hashlib import sha256
import json,gzip,ast,datetime
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
def read(n):
 p=D/n;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def check_pin(p):
 f=Path(p['path']);f=f if f.is_absolute()else ROOT/f
 assert f.exists()and sha256(f.read_bytes()).hexdigest()==p['sha256'],p['path']
original=read('full-input-v1.json.gz')
bindings=read('all753-binding-passes-v1.json.gz')['rows']
facets=read('all260-facet-passes-v1.json.gz')['rows']
parents=read('all30-parent-passes-v1.json.gz')['rows']
actions=read('all22-source-action-probes-v1.json.gz')['rows']
candidates=read('candidate-records-v1.json')
pairs=lambda rs:{(r['commitment_id'],r['facet_id'])for r in rs}
assert len(bindings)==753 and pairs(bindings)==pairs(original['incidences'])
assert len(facets)==260 and {r['facet_id']for r in facets}=={r['facet_id']for r in bindings}
assert len(parents)==30 and {r['commitment_id']for r in parents}=={r['commitment_id']for r in original['questions']}
assert len(actions)==22 and {(r['ordinal'],r['commitment_id'])for r in actions}=={(r['inventory_ordinal'],r['commitment_id'])for r in original['source_actions']}
for b,o in zip(bindings,original['incidences']):
 assert b['all_historical_context_refs']==o['all_context_refs']
 assert b['literal_latest_receiver']==o['latest_receiver']['latest_coverage_ref']
 assert b['literal_precise_residual_decisions']==o['latest_receiver']['latest_precise_residual_decisions']
 assert b['full_parent_closed']is False and b['automatic_promotions']==0
for rows in (bindings,facets,actions):
 for r in rows:
  assert r['remaining_operand'] and r['missing_producer']['exact_input']
  for p in r['evidence']:check_pin(p)
assert len(candidates)==10 and len({r['id']for r in candidates})==10
for r in candidates:
 assert r['full_parent_closed']is False and r['automatic_promotions']==r['native_ports']==0
 for p in r['evidence']+[r['proof'],r['search_provenance'],r['actual_searches']]:check_pin(p)
building=next(r for r in candidates if 'SL3-seven' in r['id'])
contact=next(r for r in candidates if 'actual-graph-contact' in r['id'])
assert building['remaining_operand']!=contact['remaining_operand']
assert 'right-module/left-chain variance' in building['remaining_operand']
assert all(r['exit']==0 for r in read('prospective-actual-searches-v1.json'))
assert read('building-sign-reopening-search-v1.json')['exit']==0
tests=read('public-service-tests-v1.json');assert tests['all_passed'] and tests['checks']==25
services=read('public-services-v1.json');assert len(services['services'])==5
for s in services['services']:
 assert not s['native_composable'] and not s['registered']
 for p in s['dependencies']:check_pin(p)
for r in read('building-chains-tests-v1.json'):
 assert r['boundary_commutes'] and r['original_sign_rank7']['signed_composition_checked']
parsed=0
for p in D.iterdir():
 if p.suffix=='.py':ast.parse(p.read_text());parsed+=1
 elif p.name.endswith(('.json','.json.gz')) and p.name!='primary-seal-v1.json':read(p.name)
receipt=dict(schema='Theory383IntegralPrimaryValidation-v1',status='PASS',bindings=753,facets=260,parents=30,literal_source_actions=22,completed_whole_binding_inputs=19,completed_local_clause_inputs=13,candidates=10,public_services=5,public_fixture_invocations=25,building_signed_changed_cases=9,all_literal_contexts_and_latest_residuals_retained=True,all_new_evidence_pins_checked=True,python_sources_parsed=parsed,automatic_promotions=0,native_ports=0,whole_facets_closed=0,root_adjudicated=False)
(D/'primary-validation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
seal=dict(schema='Theory383IntegralPrimarySeal-v1',sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='sealed-for-fresh-independent-review',baseline=read('before-construction-question-freeze-v1.json')['baseline'],owner='integral-history',authority='Advisory candidate packet; root adjudication and independent review pending.',validation=pin(D/'primary-validation-v1.json'),coverage=pin(D/'coverage-receipt-v1.json'),candidate_records=pin(D/'candidate-records-v1.json'),proof=pin(D/'primary-proofs-v1.md'),services=pin(D/'public-services-v1.json'),automatic_promotions=0,native_ports=0,whole_facets_closed=0,artifacts=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='primary-seal-v1.json'])
(D/'primary-seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print(json.dumps(receipt,sort_keys=True))
