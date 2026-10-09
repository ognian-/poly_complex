"""Review the sole v4 isolation change and newly normalized source schema."""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
import sys

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
P='campaign-code/theory366/runtime-prep/'
checks=[]


def check(name, condition):
    if not condition:raise AssertionError(name)
    checks.append(dict(name=name,passed=True))


def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())


v3=(ROOT/(P+'backend-draft-v3.py')).read_text()
v4=(ROOT/(P+'backend-draft-v4.py')).read_text()
old='contracts = self.mechanisms.search(question, limit)'
new='contracts = deepcopy(self.mechanisms.search(question, limit))'
check('v4 is precisely one isolation expression beyond reviewed v3',
      v3.count(old)==1 and v4==v3.replace(old,new,1))
module=ast.parse(v4)
source=next(n for n in module.body if isinstance(n,ast.ClassDef)and n.name=='Source')
query=next(n for n in source.body if isinstance(n,ast.FunctionDef)and n.name=='query')
expression=next(n.value for n in ast.walk(query)if isinstance(n,ast.Assign)
    and any(isinstance(t,ast.Name)and t.id=='contracts'for t in n.targets))
sys.path.insert(0,str(ROOT/'apoly'))
from theory267_retrieval import DeterministicTextIndex
inventory=[dict(id='isolation-receiver',name='Written marked receiver',text='marked receiver guard',
                guards=['actual marked receiver'],evidence=dict(path='review-only',sha256='unchanged'),
                semantic_executable=False,automatic_promotions=0)]
index=DeterministicTextIndex(inventory,concepts=True)
namespace=dict(self=SimpleNamespace(mechanisms=index),deepcopy=deepcopy,
               question='marked receiver guard',limit=4)
call=compile(ast.fix_missing_locations(ast.Expression(body=expression)),'<exact-new-branch-expression>','eval')
first=eval(call,namespace)
check('exact branch expression returns the indexed nonexecuting mechanism',
      len(first['portfolio'])==1 and first['portfolio'][0]['executable'] is False
      and type(first['portfolio'][0]['automatic_promotions']) is int
      and first['portfolio'][0]['automatic_promotions']==0)
first['portfolio'][0]['guards'].append('caller forged guard')
first['portfolio'][0]['evidence']['sha256']='caller forged digest'
second=eval(call,namespace)
check('caller cannot mutate stored mechanism guards',inventory[0]['guards']==['actual marked receiver'])
check('caller cannot mutate stored mechanism evidence',inventory[0]['evidence']['sha256']=='unchanged')
check('subsequent new branch returns original nested metadata',
      second['portfolio'][0]['guards']==['actual marked receiver']
      and second['portfolio'][0]['evidence']['sha256']=='unchanged')
helper=(ROOT/(P+'freeze_dependencies_v2.py')).read_text();ast.parse(helper)
check('freeze helper requires an explicit actual facet count',
      "parser.add_argument('--expected-facets', type=int, required=True)" in helper)
check('freeze helper validates full_source plus selected_spans',
      "if 'full_source' in source and 'selected_spans' in source:" in helper
      and "lines(source['full_source'], selected['start_line'], selected['end_line'], snapshot)" in helper)
selection='campaign-code/theory366/orthogonal/source-selection-v1.json'
selected=json.loads((ROOT/selection).read_text());spans=[]
for source in selected['sources']:
    primary=source['full_source'];raw=(ROOT/primary['path']).read_bytes()
    check('new selected primary digest '+primary['path'],sha256(raw).hexdigest()==primary['sha256'])
    all_lines=raw.splitlines(keepends=True)
    for span in source['selected_spans']:
        first,last=span['start_line'],span['end_line'];snapshot=span['snapshot']
        check('bounded selected span '+snapshot['path'],type(first)is int and type(last)is int and 1<=first<=last<=len(all_lines))
        excerpt=(ROOT/snapshot['path']).read_bytes()
        check('exact selected snapshot digest '+snapshot['path'],sha256(excerpt).hexdigest()==snapshot['sha256'])
        check('exact selected primary span '+snapshot['path'],b''.join(all_lines[first-1:last])==excerpt)
        spans.append(dict(primary=primary,path=snapshot['path'],first=first,last=last,sha256=snapshot['sha256']))
previous='campaign-code/theory366/review/runtime/static-review-receipt-v1.json'
receipt=dict(schema='Theory366IndependentRuntimeIsolationAddendum-v2',status='PASS STATIC ADDENDUM; actual activation pending',
    previous_review=pin(previous),checks=checks,
    pins=[pin(p)for p in (P+'backend-draft-v4.py',P+'freeze_dependencies_v2.py',selection,
                          'campaign-code/theory366/review/runtime/static_addendum_v2.py')],
    selected_new_source_spans=spans,recommended_backend=P+'backend-draft-v4.py',
    recommended_freeze_helper=P+'freeze_dependencies_v2.py',
    new_native_rules=0,new_native_interfaces=0,Source_backend_instances=0,native_engine_instances=0,
    global_mutations=0,automatic_promotions=0,
    limits=['This addendum inherits the exact v3 structural/authority review and checks only its single deepcopy change.',
        'Typed final publication/source records and actual installed current Source/CLI remain a later review gate.'])
with (HERE/'static-review-addendum-v2.json').open('x')as h:json.dump(receipt,h,sort_keys=True,indent=2);h.write('\n')
print(json.dumps(dict(status=receipt['status'],checks=len(checks),selected_spans=len(spans),Source_backend_instances=0),sort_keys=True))
