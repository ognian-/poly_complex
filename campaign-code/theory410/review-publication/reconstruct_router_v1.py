"""Independent pre-outcome oracle: literal caller contracts, no runtime imports."""
import hashlib,json
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
P=ROOT/'campaign-code/theory410/runtime/trajectory'
def load(p): return json.loads(p.read_text())
def pin(p):
 b=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
policy=load(P/'eight-contract-policy-v1.json'); frozen=load(P/'frozen-eight-contract-cases-v1.json')
fields=['receiver','operand','coefficient','requested_capability','missing_producer']
rows=[]
for case in frozen['cases']:
 hits=[i for i,c in enumerate(policy['contracts']) if all(c.get(k)==case['request'].get(k) for k in fields)]
 assert len(hits)<=1
 if case['visibility']!='all': decision='bounded-abstention'; reason='requested exact contract excluded by frozen temporal/whole-lineage visibility'; calls=0
 elif not hits: decision='bounded-abstention'; reason='at least one literal caller-contract field differs'; calls=0
 elif case['kind']=='zero-budget': decision='bounded-abstention'; reason='no exact-checker budget'; calls=0
 elif 'input' not in case: decision='useful-partial'; reason='matching literal contract without concrete checker request'; calls=0
 else:
  inp=load(ROOT/case['input']['path'])
  valid=(set(inp)=={'schema','receiver','left','right'} and inp['schema']=='Theory410CatalogChowEqualityRequest-v1' and inp['receiver']=='Theory409-fixed-K3-abelian-catalog352-v1' and all(type(inp[k]) is list and len(inp[k])==352 and all(type(x) is int and abs(x)<=100000 for x in inp[k]) for k in ['left','right']))
  decision='checked-result' if valid else 'exact-rejection'; reason='concrete input satisfies literal bounded coordinate contract' if valid else 'concrete input violates literal receiver/schema/integer bounds'; calls=1
 rows.append(dict(id=case['id'],matched_contract=hits[0] if hits else None,decision=decision,checker_calls=calls,reason=reason))
from collections import Counter
result=dict(schema='Theory410IndependentRouterOracle-v1',created_at=datetime.now(timezone.utc).isoformat(),frozen_before_runtime_implementation_or_outcome_read=True,source_pins=[pin(P/'eight-contract-policy-v1.json'),pin(P/'frozen-eight-contract-cases-v1.json'),pin(P/'question-before-probe-v1.json')],read_boundary='Read caller contracts, frozen cases, five pinned Chow inputs and proposed literal service contracts only. No router implementation, runtime evaluation, wrapper implementation or claimed case outcomes read before this freeze.',scope='Routing/guards only. Coordinate equality requires separate independent arithmetic; checked-result does not assert equal.',features=fields,case_count=len(rows),expected_per_order_counts=dict(Counter(r['decision'] for r in rows)),expected_per_order_checker_calls=sum(r['checker_calls'] for r in rows),cases=rows,automatic_promotions=0,authority='independent advisory reconstruction; root adjudication only')
(OUT/'router-oracle-before-outcomes-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:result[k] for k in ['case_count','expected_per_order_counts','expected_per_order_checker_calls']},indent=2))
