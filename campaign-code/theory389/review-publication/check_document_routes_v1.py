"""Independent check of the new exact document roles, without running publication."""
import ast
from pathlib import Path
from hashlib import sha256
import json
import re

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
D='campaign-code/theory389/'
path=D+'publication-prep/publish_scoped_math_v4.py'

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

source=(ROOT/path).read_text()
tree=ast.parse(source)
node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='current_document')
contract={'mathematical_adjudication':pin(D+'root/mathematical-adjudication-v2.md'),
          'coordinate_specification':pin(D+'root/coordinate-specs-v3.json')}
ns=dict(ROOT=ROOT,pin=pin,re=re,contract=contract)
exec(compile(ast.Module(body=[node],type_ignores=[]),path,'exec'),ns)
checks=[]
for role,stem,extension in [('mathematical_adjudication','mathematical-adjudication','md'),
                            ('coordinate_specification','coordinate-specs','json')]:
    expected=dict(contract[role])
    assert ns['current_document'](role,stem,extension)==expected['path']
    checks.append(dict(role=role,case='actual-current-version',accepted=True))
    mutations={
      'wrong-digest':dict(expected,sha256='0'*64),
      'wrong-byte-count':dict(expected,bytes=expected['bytes']+1),
      'wrong-role':dict(expected,path=expected['path'].replace(stem,'other-role')),
      'zero-version':dict(expected,path=re.sub(r'-v\d+\.', '-v0.',expected['path'])),
      'parent-traversal':dict(expected,path=D+'root/../'+expected['path'].split('/')[-1]),
      'extra-ref-field':dict(expected,root_adjudicated=True)}
    for name,forged in mutations.items():
        contract[role]=forged
        try:ns['current_document'](role,stem,extension)
        except (AssertionError,KeyError,ValueError,FileNotFoundError):
            checks.append(dict(role=role,case=name,rejected=True))
        else:raise AssertionError('Accepted forged document role: '+name)
    contract[role]=expected
result=dict(schema='Theory389CurrentDocumentRouteReview-v1',status='PASS',automatic_promotions=0,
            publisher=pin(path),actual_documents=contract,checks=checks,
            scope='Exact current-document function extracted from actual v4 publisher; no root admission or publication executed.',
            prior_engineering_review=pin(D+'review-runtime/publication-engineering-validation-v1.json'))
(OUT/'document-route-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',accepted=2,hostile_rejections=12)))
