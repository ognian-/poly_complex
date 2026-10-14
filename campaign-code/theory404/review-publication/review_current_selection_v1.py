#!/usr/bin/env python3
"""Verify the explicit root correction without rewriting frozen selection v1."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3];D='campaign-code/theory404/'
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 return json.loads((ROOT/p).read_bytes())
def main():
 path=D+'root/selected-records-input-v2.json';new=read(path);old=read(new['previous_revision']);q=read(new['root_current_receiver_corrections']);changes={r['ordinal']:r for r in q['records']};counts={}
 assert len(new['records'])==89 and new['root_adjudicated']and new['automatic_promotions']==0
 for a,b in zip(old['records'],new['records']):
  assert a['ordinal']==b['ordinal'];c=changes.get(b['ordinal'],{})
  for k,v in c.get('current_fields',{}).items():
   assert b[k]==v and a[k]==c['previous_fields'][k];counts[k]=counts.get(k,0)+1
  diffs={k for k in set(a)|set(b)if a.get(k)!=b.get(k)}
  assert diffs<=set(c.get('current_fields',{}))|{'previous_root_selected_record','evidence'}
  for k in ('statement','original_candidate','inherited_receiver_description','full_original_record_refs','guards','authority_class','full_parent_closed','native_composable','native_ports'):
   assert a[k]==b[k],(b['ordinal'],k)
  assert not b['full_parent_closed']and b['original_completion_tests_pending']
 by={r['ordinal']:r for r in new['records']}
 for n in (23,29,76,78,88):
  assert 'domain40' in by[n]['actual_receiver']and '16 anti-divisor-product equations remain absent'not in by[n]['actual_receiver']
 for n in (6,36,53):assert 't404-shared-signed-rational-machine'not in by[n]['callable_services']
 for n in (40,44,49,56,63,75):assert 't404-shared-signed-rational-machine'in by[n]['callable_services']
 assert all('integral history'not in r['title']for r in new['records']if r['lane']=='integral-history')
 out=dict(schema='Theory404IndependentCurrentSelectionReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,selected_records=pin(path),previous_selection=new['previous_revision'],explicit_root_corrections=new['root_current_receiver_corrections'],records=89,declared_field_amendments=counts,all_amendments_exactly_declared=True,old_candidate_bytes_and_inherited_receiver_descriptions_preserved=True,mathematical_statements_and_authority_unchanged=True,
  independently_detected_issue='Initial current receiver fields for geometry76/78 repeated the historical24-output domain and missing16 products; current selectedv2 now states the completed40-domain construction and retains original Pham and integral comparison debt.',
  reviewed_scope=['All changed fields compared to explicit root old/new values; only evidence and previous-version pointers additionally change.','All29 geometry and25 analytic current receiver descriptions were inspected; exact original receiver variants remain reachable.','Correct service association separates shared rational-machine consumers from vertical-force and slant-cycle receivers.','Integral mathematical titles replace generic lane names; no ranking or authority behavior is inferred.'],
  retained_guards=['Named positive or inverse Poincare marking is supplied, not an original Pham adapter.','Original-period enclosure does not reconstruct rational4x16 marking or certify numeric rationality.','Callable service pointers are association under exact contract, not native composition.','Current remaining operands79/84/85 have explicitly recorded wording qualifications; broad literal predicates remain.'],
  limitation='Selection review precedes public installation and complete continuity review. Root alone makes mathematical admission.')
 target=ROOT/D/'review-publication/current-selection-review-v1.json';payload=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode()
 if target.exists():assert target.read_bytes()==payload
 else:target.write_bytes(payload)
 print(json.dumps(dict(status='PASS-ADVISORY',records=89,amended_fields=counts)))
if __name__=='__main__':main()
