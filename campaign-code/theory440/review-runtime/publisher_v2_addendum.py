"""Bounded review of explicit inherited parent IDs; no historical math replay."""
from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;P=ROOT/'campaign-code/theory440/runtime/publication'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
a=(P/'publish_admitted_v1.py').read_text();b=(P/'publish_admitted_v2.py').read_text()
assert b==a.replace('from atlas_delta_v1 import','from atlas_delta_v2 import').replace("'campaign-code/theory440/runtime/publication/atlas_delta_v1.py'","'campaign-code/theory440/runtime/publication/atlas_delta_v2.py'")
t1=ast.parse((P/'atlas_delta_v1.py').read_text());t2=ast.parse((P/'atlas_delta_v2.py').read_text())
f1=next(n for n in t1.body if isinstance(n,ast.FunctionDef)and n.name=='build');f2=next(n for n in t2.body if isinstance(n,ast.FunctionDef)and n.name=='build')
i=next(i for i,n in enumerate(f2.body)if isinstance(n,ast.For)and ast.unparse(n.target)=='cid')
loop=f2.body[i];f2.body[i]=f1.body[i];assert ast.dump(t1,include_attributes=False)==ast.dump(t2,include_attributes=False)
code=compile(ast.Module(body=[loop],type_ignores=[]),'atlas_delta_v2-parent-selection','exec')
expected={'compiler-definable-algebraization':'t359-question-compiler-definable-algebraization','hodge-kuga-satake-tensor':'t359-question-hodge-kuga-satake-tensor'}
edges=ROOT/'atlas-deltas/theory439/atlas/edges.jsonl';rows=[json.loads(x)['payload']for x in edges.read_text().splitlines()]
for c,target in expected.items():assert {e['target']for e in rows if e.get('parent_commitment_id')==c}=={target}
def need(v,m):
 if not v:raise ValueError(m)
cases=[]
def test(name,parents,nodes,valid):
 e=dict(records=[{'parents':parents}],target={'nodes':[{'id':x}for x in nodes]},parent_ids={},need=need)
 try:exec(code,e)
 except (ValueError,TypeError,KeyError)as x:
  assert not valid;cases.append(dict(case=name,status='REJECTED',reason=str(x)));return
 assert valid and e['parent_ids']==expected;cases.append(dict(case=name,status='PASS'))
ids=list(expected.values());parents=list(expected)
test('exact-inherited-map',parents,ids,True)
test('historical-suffix-duplicates-do-not-retarget',parents,ids+['t438-question-'+c for c in parents],True)
test('unknown-parent',parents+['unreviewed'],ids,False)
test('missing-exact-parent',parents,ids[1:]+['t438-question-'+parents[0]],False)
test('duplicate-exact-parent',parents,ids+[ids[0]],False)
out=dict(schema='Theory440PublisherV2IndependentAddendum-v1',status='PASS-BOUNDED-PUBLISHER-V2',prior_runtime_review=pin(HERE/'initial-review-receipt-v1.json'),implementation=pin(P/'publish_admitted_v2.py'),dependency=pin(P/'atlas_delta_v2.py'),inherited_edge_evidence=pin(edges),cases=cases,exact_mapping=expected,only_changes='Exact inherited parent IDs replace ambiguous suffix search; publisher imports/pins version2 helper. All other AST/source behavior retained.',original_failed_stage='v1 rejected before staged outputs because historical atlas contains multiple question-node suffixes; failed root admission remains evidence.',mathematical_or_native_changes=0,automatic_promotions=0)
(HERE/'publisher-v2-addendum-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(pin(HERE/'publisher-v2-addendum-v1.json')))
