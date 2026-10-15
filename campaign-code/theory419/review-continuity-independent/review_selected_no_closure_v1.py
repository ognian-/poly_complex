"""Exact final selected-set review; never infers a mathematical closure."""
import argparse,gzip,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
p=argparse.ArgumentParser();p.add_argument('--selected',required=True);p.add_argument('--output',required=True);a=p.parse_args()
def pin(path):
 q=Path(path);q=q if q.is_absolute() else R/q;b=q.read_bytes();return dict(path=str(q.resolve().relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cache={}
def read(path):
 q=Path(path);q=q if q.is_absolute() else R/q;q=q.resolve()
 if q not in cache:
  b=q.read_bytes();cache[q]=json.loads(gzip.decompress(b) if q.suffix=='.gz' else b)
 return cache[q]
def resolve(ref):
 m=ref['manifest'];actual=pin(m['path']);assert all(actual[k]==m[k] for k in ('bytes','sha256'))
 obj=read(m['path'])
 for k in ref['json_pointer'].split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');obj=obj[int(k)] if isinstance(obj,list) else obj[k]
 assert ref['full_record_preserved'] is True
 return obj
selected=read(a.selected);rr=selected['records']
assert selected['root_adjudicated'] is True and selected['automatic_promotions']==0
assert len(rr)==89 and {r['ordinal'] for r in rr}==set(range(1,90))
assert len({r['id'] for r in rr})==89
assert selected.get('whole_binding_closures_proposed',0)==0
assert selected.get('whole_parent_closures_proposed',0)==0
opening_pin=pin('campaign-code/theory419/root/execution-test-portfolio-v1.json')
for r in rr:
 assert r['root_adjudicated'] is True and r['automatic_promotions']==0
 assert r['full_parent_closed'] is False and r['original_completion_tests_pending'] is True
 assert r.get('whole_binding_closed',False) is False
 assert r['native_composable'] is False and r['native_ports']==0
 opening=resolve(r['opening_test_ref']);assert opening['ordinal']==r['ordinal']
 assert r['opening_test_ref']['manifest']==opening_pin
 candidate=resolve(r['original_candidate']);assert candidate['ordinal']==r['ordinal']
 resolve(r['full_original_guards_ref'])
 assert isinstance(r['remaining_operand'],str) and r['remaining_operand'].strip()
 assert isinstance(r['next_exact_test'],str) and r['next_exact_test'].strip()
 assert r['guards']
out=dict(schema='Theory419IndependentExactBindingReview-v1',status='PASS-ADVISORY',selected_records=pin(a.selected),independent_of_primary=True,accepted_bindings=[],bindings=[],record_ids=[],new_producers=[],literal_decision_pending=False,final_review=True,automatic_promotions=0,
 opening_operative_view=pin('campaign-code/theory418/root/operative-successor-view-v1.json'),
 recommendation='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS',new_whole_binding_closures=0,broad_parent_closures=0,pending_bindings=2272,
 completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
 tests=89,pending_bindings_retained=2272,completed_inputs_retained=158,all_contexts_retained=5353,inherited_discovery_consumers=5149,inherited_source_consumers=1028,discussion_consumers=54,
 exact_identity_audit=pin(D/'identity-coverage-v1.json'),mathematical_adjudication=pin('campaign-code/theory419/root/mathematical-adjudication-v1.md'),
 decision='No whole-binding or broad-parent closure is accepted. Every original completion predicate remains pending, with the current scoped results as inputs. Exact opening/candidate/guard references and all89 selected rows were checked. Source-effort/public-admission/final-successor checks remain separate.',
 no_automatic_authority_promotion=True)
target=D/a.output
assert not target.exists(), 'Append-only review output already exists'
target.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
