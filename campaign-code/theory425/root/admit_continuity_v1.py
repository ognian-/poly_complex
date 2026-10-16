from pathlib import Path
from hashlib import sha256
import json,gzip
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory425/root';S=ROOT/'campaign-code/theory425/review-continuity-semantic'
def pin(p):
 p=ROOT/p if isinstance(p,str)else p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(p):
 b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def write(p,x):
 p=ROOT/p if isinstance(p,str)else p;assert not p.exists();p.write_text(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n');return pin(p)
adv=json.loads((S/'advisory-review-v3.json').read_text());overlay=json.loads((S/'all2272-literal-applicability-overlay-v3.json').read_text());assembly=load('campaign-code/theory425/publication-engineering/assembled-v4/assembly-report.json')
assert adv['recommendation']['all_2272_receiver_passes_substantive'] is True
assert len(overlay['rows'])==2272 and len({r['facet_id']for r in overlay['rows']})==557
assert {r['current_array_index']for r in overlay['rows']}==set(range(2272))
cache={}
for r in overlay['rows']:
 ref=r['literal_receiver'];p=ref['manifest']['path']
 if p not in cache:
  assert pin(p)==ref['manifest'];cache[p]=load(p)
 v=cache[p]
 for seg in ref['json_pointer'].split('/')[1:]:v=v[int(seg)]if isinstance(v,list)else v[seg]
 # Original records retain their complete predicates, including parent-specific variants.
 assert r['exact_original_question']==v['original_question']
 assert r['exact_original_completion_test']==v['original_completion_test']
 assert not r['original_full_predicate_closed'] and not r['full_parent_closed']
 assert r['registered_missing_producer_obligation']
new=load('campaign-code/theory425/root/search-receiver-field-policy-v1.json')['new_pending_question']
late=write(D/'mandatory-successor-addendum-v1.json',dict(schema='Theory425MandatorySuccessorAddendum-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,applies_to='Complete unopenedTheory426 scope and everylaterunfinishedsuccessor',precedence='Consume this together with the compact89-test portfolio; it adds current semantic qualifications and one search question, never removes an old question.',completed_scoped_operands=pin(S/'completed-scoped-operands-v2.json'),family_next_test_qualifications=pin(S/'family-next-test-qualifications-v2.json'),all_literal_applicability=pin(S/'all2272-literal-applicability-overlay-v3.json'),current_qualified_records=pin(D/'reviewed-record-receiver-qualifications-v4.json'),source_adapters=pin('theory425-source-adapter-addendum-v1.json'),original46_source_actions=pin(D/'original46-source-action-applicability-v1.json'),new_discovery_questions=[dict(new,consumer_test_ordinals=[87],status='pending',full_parent_closed=False)],source_adapter_followups=[dict(parent='t356-affine-native-chain',consumer_test_ordinals=[4,5,7,87],source_action='I7',remaining='Use the supplied signed22 cochain correction to pursue certified lifting primitives/volume on original affine or further integral receivers; no automatic membership or original comparison yet.'),dict(parent='hermitian-integral-saturation',consumer_test_ordinals=[83,88,89],source_action='G9',remaining='Use retained radical coordinates and actual Prym periods to constrain the original marking; the Hermitian algebraic-cycle-basis premise remains absent.')],completed_native_selector_precedence=pin('campaign-code/theory425/review-native-selector/advisory-v1.json'),base_discovery_questions=1260,additional_new_questions=1,total_discovery_questions_with_addendum=1261,base_discovery_consumers=7323,additional_new_question_consumers=1,total_discovery_consumers_with_addendum=7324,all_other_original_counts_unchanged=True))
a=write(D/'continuity-admission-v1.json',dict(schema='Theory425RootSubstantiveContinuityAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,assembly=pin('campaign-code/theory425/publication-engineering/assembled-v4/assembly-report.json'),semantic_review=pin(S/'advisory-review-v3.json'),all_2272_receiver_passes_substantive=True,all_original_predicates_preserved=True,substantive_definition='Every carried literal question receives an explicit changed-producer/source-hypothesis investigation identifying its registered obligation and exact missing input, or a scoped current construction. Shared family reasoning is counted once. This meets the protocol source-mechanism/blocked-probe alternative; it does not mean2272independently executed original constructions.',all_2272_original_predicates_executed=False,independent_constructions_claimed_from_row_count=0,new_whole_binding_closures=0,all63_original_parents_pending=True,exact_pending_bindings=2272,facet_ids=557,distinct_literal_question_completion_variants=596,manually_investigated_interface_families=38,exact_original_source_actions=46,completed_scoped_operands=pin(S/'completed-scoped-operands-v2.json'),retained_completed_binding_count=158,mandatory_successor_addenda=[late],evidence=adv['evidence']+[pin('campaign-code/theory425/review-source-corrections/advisory-v1.json'),pin('theory425-source-adapter-addendum-v1.json')],root_reason='Root read all38 concrete donor/hypothesis comparisons, variant and completed-operand qualifications, all46 source actions and independent native/source corrections. Exact original predicates remain referenced and unchanged. Generic propagation, duplicate consumers and row counts provide no mathematical execution credit. Original parent completion remains pending.',search_current_configuration=pin('theory425-search-current-v3.json'),search_current_manual=pin('theory425-search-manual-v3.md')))
print(json.dumps({'root_continuity_admission':a,'mandatory_successor_addendum':late}))
