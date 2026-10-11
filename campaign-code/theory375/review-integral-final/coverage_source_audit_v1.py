"""Independent integrity/authority audit of the complete integral lane.

Literal conservation and authentic source spans are checked here. Receiver
pertinence and general proofs are assessed in review-v1.md, not inferred from
counts or hashes.
"""
from pathlib import Path
import datetime, gzip, hashlib, json
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
A=ROOT/'campaign-code/theory375/integral-history'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def actual(p):return Path(p) if Path(p).is_absolute() else ROOT/p
pin_cache={};doc_cache={};verified_refs=0
def verify_pin(r):
 p=actual(r['path'])
 if str(p) not in pin_cache:
  b=p.read_bytes();pin_cache[str(p)]=(len(b),sha(b))
 assert pin_cache[str(p)]==(r['bytes'],r['sha256']),(str(p),'pin')
 return p
def doc(r):
 p=verify_pin(r)
 if str(p) not in doc_cache:doc_cache[str(p)]=load(p)
 return doc_cache[str(p)]
def ptr(x,p):
 for key in p.strip('/').split('/') if p else []:
  key=key.replace('~1','/').replace('~0','~')
  x=x[int(key)] if isinstance(x,list) else x[key]
 return x
def refcheck(r,pin):
 global verified_refs
 v=ptr(doc(pin),r['json_pointer']);b=canonical(v)
 assert sha(b)==r['canonical_sha256'],(pin['path'],r['json_pointer'],'canonical digest')
 if 'canonical_bytes' in r:assert len(b)==r['canonical_bytes']
 assert r.get('full_record_preserved') is True
 verified_refs+=1

seal=load(A/'seal-v1.json')
verify_pin(seal['advisory'])
for r in seal['all_lane_artifact_pins']:verify_pin(r)
payload=load(A/'literal-input-payload-v1.json')
bindings=load(A/'all716-literal-binding-investigations-v1.json.gz')['rows']
facets=load(A/'all245-authored-facet-investigations-v1.json')
parents=load(A/'all30-original-parent-investigations-v1.json')
actions=load(A/'all22-literal-action-investigations-v1.json.gz')
findex={x['facet_id']:x for x in facets};pindex={x['commitment_id']:x for x in parents}
assert len(findex)==245 and len(pindex)==30 and len(bindings)==716 and len(actions)==22
assert len({(x['commitment_id'],x['facet_id']) for x in bindings})==716
contexts=0;hop_refs=0
for original,row in zip(payload['incidences'],bindings):
 for k,v in original.items():assert row[k]==v,(row['commitment_id'],row['facet_id'],k)
 assert row['authored_new375_facet_test']==findex[row['facet_id']]['authored_new375_receiver_test']
 assert row['authored_new375_original_parent_test']==pindex[row['commitment_id']]['authored_new375_original_receiver_test']
 assert row['automatic_promotions']==row['native_ports']==0
 assert row['original_completion_test_closed'] is False
 assert row['mathematical_disposition']
 for c in row['all_context_occurrences_with_individual_document_pins']:
  refcheck(c,c['document_pin']);contexts+=1
 for h in row['original_operative_reconstruction_chain']:
  key='full_row_ref' if 'full_row_ref' in h else 'full_registered_context_ref'
  refcheck(h[key],h['document_pin']);hop_refs+=1
assert contexts==1862
for a,b in zip(payload['questions'],parents):
 for k,v in a.items():assert b[k]==v
 assert b['original_parent_closed'] is False
 assert b['authored_new375_original_receiver_test']
assert [b['inventory_ordinal'] for b in actions]==[8,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,30,32,33,34,43,44]
for a,b in zip(payload['source_actions'],actions):
 # action_index is parent-local; inventory_ordinal is campaign-global.
 assert a['action_index']==0
 assert a['commitment_id']==b['commitment_id']
 assert a['literal_action']['full_root_retained_source_action']['action']==b['literal_native_source_action']
 assert b['actual_native_execution'] is False
 assert b['authored_new375_literal_role_test']

# Read the actual original source bytes and compare every literal-action
# selected span, including indirect references resolved by the second reader.
literal_reads=load(A/'all22-resolved-original-source-primary-spans-v1.json.gz')
span_checks=0;times=[]
for row in literal_reads:
 for s in row['actual_primary_spans']:
  p=verify_pin(s['actual_pin']);a=s['anchor']
  assert a['sha256']==s['actual_pin']['sha256']
  text=p.read_text(errors='replace').splitlines()
  captured='\n'.join(text[a['start_line']-1:a['end_line']])
  assert captured==s['span'],(str(p),a['start_line'],a['end_line'],'source span')
  assert sha(captured.encode())==s['span_sha256']
  assert p.suffix.lower() in {'.tex','.md','.txt'}
  times.append(s['actual_read_utc']);span_checks+=1
assert span_checks==44
portfolio=load(A/'primary-portfolio-freeze-v1.json')
for s in portfolio['initial_primary_sources']:
 p=actual(s['path']);b=p.read_bytes();assert sha(b)==s['source_sha256']
 captured='\n'.join(b.decode(errors='replace').splitlines()[s['start_line']-1:s['end_line']])
 assert captured==s['span'] and sha(captured.encode())==s['span_sha256']
source_first=load(A/'source-first-receipt-v1.json')
power=load(A/'native-signed-semilinear-power-receipt-v1.json.gz')
assert max(times)<source_first['utc']<portfolio['utc']<power['utc']
late=load(A/'after-feedback-search-receipt-v1.json')
assert late['utc']>power['utc']
changed=load(A/'postchanged-producer-literal-binding-review-v1.json.gz')
assert len(changed['literal_binding_rows'])==72 and len(changed['original_parent_reviews'])==10
for row in changed['literal_binding_rows']:
 base=next(x for x in bindings if (x['commitment_id'],x['facet_id'])==(row['commitment_id'],row['facet_id']))
 assert row['original_parent_closed'] is False
 assert row['new_after_changed_producer_receiver_test']
 assert row['literal_original_guard_payload']['original_operative_row']==base['original_operative_row']
 assert row['literal_original_guard_payload']['all_context_occurrences_with_individual_document_pins']==base['all_context_occurrences_with_individual_document_pins']
trajectory=load(A/'trajectory-evaluation-v1.json')
assert trajectory['training_ESS']==0 and trajectory['prototype_ESS']==1
assert trajectory['automatic_promotions']==trajectory['native_atlas_mutations']==0
assert trajectory['learned_policy_actual_evaluated'] is False
assert trajectory['RL'] is False and trajectory['return_conditioned_training'] is False
out=dict(schema='Theory375FreshIntegralLiteralSourceAuthorityAudit-v1',status='PASS',
 utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),actual_document_pins=len(pin_cache),
 reconstructed_paired_refs=verified_refs,own_document_chain_hops=hop_refs,
 literal_counts=dict(parents=30,facets=245,bindings=716,contexts=contexts,actions=22),
 primary_literal_spans=span_checks,source_before_constructor=True,
 chronology=dict(last_literal_primary_read=max(times),initial_source_exposure=source_first['utc'],
 portfolio=portfolio['utc'],power_constructor=power['utc'],after_feedback=late['utc']),
 changed_producer_binding_passes=72,changed_parent_passes=10,
 authority='Conservation and source authenticity only; receiver mathematics and test pertinence separately reviewed; all broader parents pending',
 training_ESS=0,prototype_ESS=1,readiness=False,automatic_promotions=0,native_ports=0)
(OUT/'coverage-source-authority-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(out))
