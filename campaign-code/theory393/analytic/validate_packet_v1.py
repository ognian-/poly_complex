"""Validate identities/provenance; mathematical checks live in the exact scripts."""
from pathlib import Path
import json,gzip,hashlib,ast
D=Path(__file__).parent;R=D.parents[2]
def load(n):return json.loads((D/n).read_text())
A=json.loads((R/'campaign-code/theory393/root/assignment-analytic-v1.json').read_text()); B=load('binding-handoff-v1.json')['rows'];T=load('test-results-v1.json')['records'];L=json.load(gzip.open(R/'campaign-code/theory392/continuity-review/literal-producer-questions-v1.json.gz'))['rows']
assert len(B)==950 and len(T)==21
assert {t['ordinal']for t in T}=={t['ordinal']for t in A['tests']}
assert {b['binding_index']for b in B}==set(A['binding_row_indices'])
assert set((b['commitment_id'],b['facet_id'])for b in B)==set(map(tuple,A['binding_pairs']))
for b in B:
 l=L[b['binding_index']]
 assert b['literal_guards']==l['guards'] and b['original_completion_test']==l['literal_completion_test'] and b['original_question']==l['literal_facet_question']
 assert b['original_parent_question']==l['original_parent_question']
 assert not b['whole_binding_closed'] and b['automatic_promotions']==0
 assert len(b['producer_guard_pass']['precise_remaining_operand'])>100
for t in T:
 assert t['original_test']==next(x for x in A['tests']if x['ordinal']==t['ordinal'])
 assert not t['native_composition'] and t['automatic_promotions']==0
 assert t['statement'] and t['next_exact_test'] and t['remaining_operand']
assert len(load('parent-results-v1.json')['parents'])==17
assert len(load('facet-results-v1.json')['facets'])==257
assert {r['source_action_ordinal']for r in load('source-action-results-v1.json')['rows']}==set(A['literal_source_action_ordinals'])
assert {r['id']for r in load('supplemental-source-results-v1.json')['rows']}==set(A['supplemental_source_ids'])
E=load('effort-v1.json');assert E['paper_fraction']>=.4 and E['source13_and_crossline_primary_work_double_counted']==0
checks=[];seen=set()
def walk(v):
 if isinstance(v,dict):
  if set(['path','sha256']).issubset(v) and isinstance(v['path'],str):
   p=R/v['path']
   # Full historical manifests are intentionally retained. Check any existing
   # local/current source bytes, including the exact frozen historical inputs.
   if p.is_file():
    key=(str(p),v['sha256'])
    if key not in seen:
     actual=hashlib.sha256(p.read_bytes()).hexdigest();assert actual==v['sha256'],str(p)
     seen.add(key);checks.append(str(p.relative_to(R)))
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for n in ['advisory-packet-v1.json','test-results-v1.json','source-action-results-v1.json','supplemental-source-results-v1.json','crossline-consumed-v1.json','source-read-pins-v1.json','input-dependencies-v1.json']:
 walk(load(n))
for p in D.glob('*.py'):ast.parse(p.read_text())
assert load('sector-output-v1.json')['complete_sector_bound']==10**15
assert load('af-m81-output-v1.json')['basis_product_checks']>10**6
assert load('entangled-output-v1.json')['improves_previous_witness']is False
assert load('lean-receipt-v1.json')['exit_code']==0
out=dict(schema='Theory393AnalyticValidation-v1',passed=True,tests=21,bindings=950,parents=17,facets=257,literal_sources=12,supplements=7,all_original_questions_completion_predicates_and_guards_exact=True,pins_verified=len(seen),paper_fraction=E['paper_fraction'],python_syntax=True,automatic_promotions=0,native_composition=False,mathematical_authority='Exact/interval script receipts and written proofs remain separately stated; this validator does not prove analytic theorems.')
(D/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
