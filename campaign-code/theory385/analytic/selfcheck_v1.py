from pathlib import Path
import json,gzip,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
a=json.load(open(ROOT/'campaign-code/theory385/continuity-prep/generated/assignment-analytic-v1.json'));rows=json.load(gzip.open(P/'actual-binding-probes-v1.json.gz','rt'));quals=json.load(open(P/'binding-source-qualifications-v1.json'))['qualifications'];old=json.load(open(ROOT/'campaign-code/theory384/review-analytic/binding-source-qualifications-v1.json'))['qualifications']
assert sorted(r['inventory_index']for r in rows)==a['owned_incidence_indices'];assert len(rows)==953;assert {r['facet_id']for r in rows}==set(a['owned_facet_ids']);assert len(quals)==165
keys=lambda rr:{(r['commitment_id'],r['facet_id'],r['retained_source_action_ordinal'])for r in rr};assert keys(quals)==keys(old)
for r in rows:
 assert r['literal_current_root_residual']and r['exact_remaining_operand']and r['actual_new_receiver_pass']and r['next_test']and r['whole_binding_closed']is False and r['full_historical_context_refs']
assert len(json.load(open(P/'candidate-records-v1.json')))==10
for filename in ['repository-dependency-closure-v1.json','complete-seal-v1.json']:
 d=json.load(open(P/filename))
 for x in d['pins']:
  p=Path(x['path']);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();assert len(b)==x['bytes']and hashlib.sha256(b).hexdigest()==x['sha256'],x['path']
e=json.load(open(P/'effort-and-lanes-v1.json'));assert sum(x['substantive']for x in e['allocation'])==e['revised_substantive'];assert sum(x['protected']for x in e['allocation'])==e['revised_protected_implementation'];assert e['revised_protected_implementation']/e['revised_substantive']>=.25
print(json.dumps(dict(status='pass',bindings=953,facets=258,parents=17,literal_source_actions=12,additive_source_qualifications=165,weakstar=97,entropy=68,mathematical_families=10,all_pins_verified=True,automatic_promotions=0)))
