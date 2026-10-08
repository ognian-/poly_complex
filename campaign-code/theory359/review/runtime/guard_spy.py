"""Explicitly authorized preactivation isolated Source AST guard experiment.

No live backend, native engine or service is imported or constructed. The
source wrapper class is extracted from frozen source, with a fake parent.
Only the advisory root registry algorithm is used for real intent statuses.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import ast,json
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
freeze=json.loads((OUT/'guard-spy-freeze.json').read_text())
for pin in freeze['pins']:
    assert sha256((ROOT/pin['path']).read_bytes()).hexdigest()==pin['sha256'],pin['path']
import theory359_adjudication as advisory
tree=ast.parse((ROOT/'apoly/theory359_live_search_current.py').read_text())
source=next(n for n in tree.body if isinstance(n,ast.ClassDef)and n.name=='Source')
compiled=compile(ast.fix_missing_locations(ast.Module(body=[source],type_ignores=[])),'frozen-Source-only','exec')
namespace={'deepcopy':deepcopy,'bindings':advisory.query,'question_context':lambda q:{'rows':[],'automatic_promotions':0}}
exec(compiled,namespace)
class Spy:
    def __init__(self):self.calls=[]
    def query(self,q,*,limit):
        self.calls.append((q,limit));return dict(source_suggestions=[{'paper':'retained'}],disagreement={'left':'preserve','right':'preserve'},automatic_promotions=0)
tests=[]
for identity,q,intent,expected in [
    ('conflicting-text','output SortA output SortB',{},'conflicting-declared-intent'),
    ('unknown-output','elliptic',{'output_sort':'GlobalAlgebraicCycleRealization'},'declared-intent-not-visible'),
    ('unknown-input','elliptic',{'input_sort':'SourceCard'},'declared-intent-not-visible'),
    ('unknown-interface','elliptic',{'interface':'unreviewed-constructor'},'declared-intent-not-visible'),
    ('text-v-keyword-conflict','output ActualSNCEllipticTubeConstruction359',{'output_sort':'GlobalAlgebraicCycleRealization'},'conflicting-declared-intent')]:
    parent=Spy();verifies=[];wrapper=namespace['Source'](parent,lambda:verifies.append('verify'))
    direct=advisory.query(q,limit=4,**intent);assert direct['status']==expected and direct['native_checker_calls']==0
    try:wrapper.query(q,limit=4,**intent)
    except ValueError as e:observed=str(e)
    else:raise AssertionError('invalid intent reached federation')
    assert observed==expected and not parent.calls and not verifies
    tests.append(dict(id=identity,direct_status=direct['status'],wrapper_rejected=observed,parent_source_calls=len(parent.calls),live_verify_calls=len(verifies),native_calls=0))
parent=Spy();verifies=[];wrapper=namespace['Source'](parent,lambda:verifies.append('verify'))
result=wrapper.query('actual elliptic tube',limit=4)
assert parent.calls==[('actual elliptic tube',4)]and len(verifies)==2
assert result['source_suggestions']==[{'paper':'retained'}]and result['disagreement']=={'left':'preserve','right':'preserve'}
assert result['current_manual_receiver_bindings']['registry_record_count']==59
receipt=dict(schema='Theory359IndependentPreactivationSourceSpy-v1',automatic_promotions=0,
    freeze_sha256=sha256((OUT/'guard-spy-freeze.json').read_bytes()).hexdigest(),tests=tests,
    invalid_intent_tests=len(tests),all_invalid_parent_source_calls=0,valid_parent_source_calls=1,
    valid_prepost_verify_calls=2,parent_suggestions_and_disagreement_preserved=True,
    unfinished_backend_executed=False,native_engine_constructed=False,native_services_called=False,
    authority='isolated frozen Source AST control with real advisory registry and Spy parent; not fullruntime activation')
p=OUT/'guard-spy-receipt.json';p.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'sha256':sha256(p.read_bytes()).hexdigest(),'invalid_intent_tests':len(tests),'parent_source_calls_invalid':0},sort_keys=True))
