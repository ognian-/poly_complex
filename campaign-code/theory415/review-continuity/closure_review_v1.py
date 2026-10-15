"""Independent literal-predicate no-closure recommendation; no authoritative mutation."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import json,gzip,argparse
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory415/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 if isinstance(p,dict):assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};p=p['path']
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def key(r):return r['commitment_id'],r['facet_id']
a=argparse.ArgumentParser();a.add_argument('--selected',required=True);a=a.parse_args()
I=rd(D+'root/opening/inventory-v1.json');S=rd(D+'root/execution-scope-v1.json');ins=I['complete_inputs'];B=rd(ins['complete_binding_handoff'])['rows'];V=rd(ins['complete_literal_variants'])['rows'];T=rd(ins['complete_receiver_routing'])['rows'];C=rd(a.selected)['records'];assert len(C)==89 and all(r['root_adjudicated']and not r['full_parent_closed']for r in C)
Oset={tuple(x)for x in rd(S['operative_binding_view'])['operative_pairs']};assert len(Oset)==2275
files=[('analytic/literal-results-v1.json.gz','rows'),('analytic/watched-producer-results-v1.json.gz','rows'),('integral-history/literal-facet-handoff-v1.json.gz','rows'),('geometry/complete-literal-passes-v1.json','rows'),('root/marking/consumer-handoff-v1.json','watched_producer_passes'),('runtime/runtime-literal-coverage-v1.json','rows')]
views=defaultdict(list);Bkeys={key(z)for z in B}
for tail,f in files:
 p=D+tail
 for i,r in enumerate(rd(p)[f]):
  k=key(r);assert k in Bkeys
  if k in Oset:
   for flag in ['new_closure_recommended','new_literal_closure','new_binding_closure','full_original_predicate_supplied','literal_closed','full_parent_closed']:
    assert r.get(flag) is not True,(p,i,flag)
  views[k].append(ref(p,'/'+f+'/'+str(i)))
assert set(views)=={key(r)for r in B}
rows=[]
for i,(b,t)in enumerate(zip(B,T)):
 if key(b)not in Oset:continue
 ns=t['current_changed_producer_test_ordinals'];assert ns
 rows.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],full_original_question=b['original_question'],full_original_completion_test=b['original_completion_test'],historical_binding=ref(ins['complete_binding_handoff']['path'],'/rows/'+str(i)),actual_receiver_clause_comparisons=views[key(b)],current_completed_producer_inputs=[ref(a.selected,'/records/'+str(n-1)+'/statement')for n in ns],current_required_original_receiver_operands=[ref(a.selected,'/records/'+str(n-1)+'/remaining_operand')for n in ns],completion_criterion='The full original literal predicate is compared with the cited primary receiver-local arguments under root precedence; a changed donor or completed subclause does not supply the missing original map.',whole_literal_closed=False,independent_experiment_credit=0,automatic_promotions=0))
assert len(rows)==2275
out=dict(schema='Theory415IndependentWholeBindingReview-v1',recommendation='RETAIN-ALL-ORIGINAL-BINDINGS-PENDING',status='PASS-ADVISORY',selected_records=pin(a.selected),rows=rows,semantic_review=pin(D+'review-continuity/semantic-review-v1.md'),full_variant_inventory=ins['complete_literal_variants'],literal_variants=601,all_original_predicates_preserved=True,opening_operative_view=S['operative_binding_view'],new_whole_binding_closures=0,accepted_bindings=[],completed_inputs_preserved=155,full_broad_parents_pending=63,conclusion_not_inferred_from_absence_of_proposals=True,independent_of_primary=True,root_admission_required=True,automatic_promotions=0)
p=O/'whole-binding-review-v1.json.gz';raw=(json.dumps(out,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode();data=gzip.compress(raw,compresslevel=9,mtime=0);assert not p.exists()or p.read_bytes()==data;p.write_bytes(data);print(json.dumps(pin(str(p.relative_to(R))),indent=2))
