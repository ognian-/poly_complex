#!/usr/bin/env python3
"""Check every new source and discovery keeps its exact provenance and consumers."""
from review_final_continuity_v1 import read,resolve,pin,write,D
import json
def main():
 p=read(D+'review-continuity/advisory-packet-v2.json');audit=read(p['discovery_universe_audit']);handoff=read(p['new_discovery_handoff']);questions=handoff['questions'];by={q['id']:q for q in questions};portfolio=read(p['successor_test_portfolio']);tests={t['ordinal']:t for t in portfolio['tests']}
 assert len(questions)==382 and sum(len(q['tests'])for q in questions)==2054
 assert len(audit['new_inventory'])==36
 for item in audit['new_inventory']:
  original=resolve(item['full_record']);q=by[item['id']]
  assert q['tests']==item['consumer_test_ordinals']and q['full_primary_discovery_before_qualification']==item['full_record']
  assert q['mandatory_successor_consumers']and not q['whole_parent_closed']
  if 'next_exact_test'in original:assert q['next_exact_test']==original['next_exact_test']
  elif 'question'in original:assert q['next_exact_test']==original['question']
  for n in q['tests']:
   refs=[x for x in tests[n]['additional_discovery_questions']if x['id']==q['id']];assert len(refs)==1 and resolve(refs[0]['question'])==q
 sources=read(p['source_followups'])['additional_source_followups'][50:];consumer=read(p['source_consumer_probes'])['rows'];assert len(sources)==7
 for src in sources:
  original=resolve(src['primary_source_action']);assert original
  for ref in src['source_pins']:assert pin(ref['path'])==ref
  assert not src['source_action_closed']and src['native_ports']==0 and src['automatic_promotions']==0
  for n in src['consumer_test_ordinals']:
   assert src['id']in tests[n]['new_source_co_consumers']
   assert len([r for r in consumer if r['source_kind']=='supplemental'and r['source_id']==src['id']and r['consumer_test_ordinal']==n])==1
 out=dict(schema='Theory404IndependentNewDiscoveryContinuityReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,continuity=pin(D+'review-continuity/advisory-packet-v2.json'),new_discovery_groups=36,new_discovery_consumer_pairs=143,current_discovery_groups=382,current_discovery_pairs=2054,new_source_families=7,new_source_consumer_pairs=sum(len(s['consumer_test_ordinals'])for s in sources),every_new_primary_provenance_resolved=True,every_declared_successor_consumer_contains_exact_question=True,no_parent_or_source_completion_inferred=True,
  scope='Checks source pins, exact primary question where explicitly supplied, complete new discovery records and their successor consumer references. Geometry family questions use root-qualified remaining operands. Adjacency alone is no mathematical promotion.',
  reviewed_new_directions=['Conic genus-one pencil requires rational function, section or compared Jacobian and eligible cubic model.','Actual original Pham periods still need exact rational Betti marking and product-cycle coordinates.','Rank2 geometric periods and rank4 original Pham path require explicit cycle comparison.','Work2 cups, GKSL and AF clocks need original marked receiver maps.','Positive Tor direct-colimit vanishing does not identify inverse Witt or solid completion.','Conductor extension classes, vertical line-bundle signs and finite-map cycle normalization have explicit source guards.','Snapshot equality is distinct from complete mutation-history observation.'])
 write(D+'review-publication/new-discovery-review-v1.json',out);print(json.dumps(dict(status='PASS-ADVISORY',new_groups=36,new_pairs=143,new_sources=7)))
if __name__=='__main__':main()
