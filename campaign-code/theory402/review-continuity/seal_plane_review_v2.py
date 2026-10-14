from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import argparse,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
p=argparse.ArgumentParser();p.add_argument('--selected',required=True);p.add_argument('--version',type=int,required=True);a=p.parse_args();assert a.version>=2
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
cp=pin(a.selected);sel=json.loads((R/a.selected).read_bytes());r=next(r for r in sel['records']if r['ordinal']==19);assert r['root_adjudicated']and not r['full_parent_closed'];assert '402' in r['id']
prefix=str(O.relative_to(R))+'/';j=json.loads((O/'exact-plane-closure-candidates-v1.json').read_bytes());rows=[]
for row in j['rows']:
 row=deepcopy(row);row.pop('proposed_producer_ordinal');row['record_ids']=[r['id']];row['proof_evidence'].append(pin(prefix+'semantic-review-v1.md'));rows.append(row)
x=dict(schema='Theory402IndependentExactBindingReview-v1',status='PASS-ADVISORY',independent_of_primary=True,reviewer='/root/t402_continuity',recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',selected_records=cp,opening_operative_view=j['opening_operative_view'],literal_questions=j['literal_questions'],accepted_bindings=rows,broad_parent_closures=0,new_whole_binding_closures=3,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,decision=j['decision'],original_literal_candidate_inventory=pin(prefix+'exact-plane-closure-candidates-v1.json'),independent_geometric_proof_review=pin('campaign-code/theory402/review-geometry/review-packet-v1.json'),automatic_promotions=0)
x['previous_revision']=pin(prefix+'exact-plane-binding-review-v1.json');x['revision_reason']='Bind the same independently reviewed literal plane completion to the explicit root selected revision; mathematics and original predicate unchanged.'
out=O/('exact-plane-binding-review-v'+str(a.version)+'.json');b=(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not out.exists()or out.read_bytes()==b;out.write_bytes(b);print(json.dumps(pin(str(out.relative_to(R))),indent=2))
