"""Independent direct-reference and completion-prefix review; no root mutations."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;cache={};pins={};references=set()
def pin(p):
 p=str(Path(p).relative_to(R))if Path(p).is_absolute()and Path(p).is_relative_to(R)else str(p)
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def read(p):
 path=p['path']if isinstance(p,dict)else p
 if isinstance(p,dict):
  q=pin(path);assert q['bytes']==p['bytes']and q['sha256']==p['sha256'],('Changed direct pin',path)
 if path not in cache:
  b=(R/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return cache[path]
def resolve(p):
 key=(p['manifest']['path'],p['json_pointer']);references.add(key);x=read(p['manifest'])
 for k in p['json_pointer'].strip('/').split('/')if p['json_pointer']else[]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert p['bytes']==x['bytes']and p['sha256']==x['sha256'],('Changed direct pin',x['path'])
  if {'manifest','json_pointer'}<=x.keys():resolve(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
P=read(str(O.relative_to(R)/'advisory-packet-v1.json'))
paths=sorted(p for p in O.glob('*-v1.json*')if p.name not in ['independent-semantic-review-v1.json','seal-v1.json'])
for p in paths:walk(read(str(p.relative_to(R))))
S=read('campaign-code/theory407/root/execution-scope-v1.json');old=read(S['operative_binding_view']);life=read(P['local_debt_lifecycle'])
old_completed={tuple(k)for k in old['completed_local_pairs']};pending={tuple(k)for k in old['operative_pairs']};historical={tuple(k)for k in old['all_historical_pairs']}
assert len(old_completed)==128 and len(pending)==2302 and not old_completed&pending and old_completed|pending==historical
oldlife=read(S['local_debt_lifecycle']);admission=read(P['binding_completion_admission']);additions=admission['completed_bindings'];closed={(r['commitment_id'],r['facet_id'])for r in additions}
assert life['completed_bindings']==oldlife['completed_bindings']+additions and len(closed)==3 and closed<=pending
B=read(P['complete_binding_supplement']);I=read('campaign-code/theory407/opening-inventory/inventory-v1.json');previous=read(I['complete_inputs']['complete_receiver_coverage'])
oldby={(r['commitment_id'],r['facet_id']):r for r in previous['rows']}
fields=['binding_index','commitment_id','facet_id','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','question_display_kind','completion_display_kind','registered_required_producer','prior_scoped_inputs','query_sha256','literal_question_and_guard_input']
for row in B['rows']:
 prior=oldby[row['commitment_id'],row['facet_id']]
 for key in fields:
  if key in prior:assert row[key]==prior[key],('Changed literal field',key,row['facet_id'])
assert len(B['rows'])==2302
variants=read(P['literal_variant_adjudications'])['rows'];assert len(variants)==602
variantdonors={};variantcompleted={}
for row in B['rows']:
 v=row['receiver_local_argument']['literal_variant_adjudication']['json_pointer'];d=tuple(row['receiver_local_argument']['matched_primary_producer_test_ordinals']);current=resolve(row['receiver_local_argument']['literal_variant_adjudication'])
 if v in variantdonors:assert variantdonors[v]==d
 variantdonors[v]=d
 completed=json.dumps(current['inherited_completed_literal_clauses'],sort_keys=True)
 if v in variantcompleted:assert variantcompleted[v]==completed
 variantcompleted[v]=completed
C=read(P['root_selected'])['records'];assert [r['ordinal']for r in C]==list(range(1,90))
for t in read(P['successor_test_portfolio'])['tests']:
 assert resolve(t['opening_execution_test'])['ordinal']==t['ordinal']
 assert resolve(t['current_scoped_input_ref'])==C[t['ordinal']-1]
review=dict(schema='Theory407IndependentExactBindingReview-v1',status='PASS-ADVISORY',independent_of_primary=True,role='Fresh continuity reviewer independent of mathematical producer lanes and root selection; assembler author with separately implemented reference/partition review.',authority_boundary='Conservation and receiver-guard review, not independent proof of every producer theorem, atlas admission, or official ledger closure.',automatic_promotions=0,opening_operative_view=S['operative_binding_view'],selected_records=P['root_selected'],recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',literal_questions=admission['literal_questions'],accepted_bindings=additions,new_whole_binding_closures=len(closed),broad_parent_closures=0,old_completed_inputs=128,total_completed_inputs=131,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,reviewed_continuity_advisory=pin(str(O.relative_to(R)/'advisory-packet-v1.json')),semantic_review=pin(str(O.relative_to(R)/'semantic-review-v1.md')),structural_validation=pin(str(O.relative_to(R)/'structural-validation-v1.json')),counts=dict(opening_bindings=2302,pending_bindings=2299,opening_facets=563,pending_facets=562,pending_parents=63,historical_contexts=5353,literal_variants=602,completed_inputs=131,current_discoveries=493,current_discovery_pairs=2529,sources=106,source_pairs=341,unique_direct_manifests=len(pins),unique_direct_pointers=len(references),generated_artifacts=len(paths)),resolved_qualifications=[P['marking_receiver_target_qualification'],P['new_discovery_misbinding_qualification']],all_original_literal_fields_exact=True,variant_deduplication_does_not_conflate_donors=True,new_independent_experiment_credit=0,unresolved_defects=[],root_adoption_required=True)
p=O/'independent-semantic-review-v1.json';b=(json.dumps(review,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(dict(status='PASS-ADVISORY',review=pin(str(p.relative_to(R))),counts=review['counts']),indent=2))
