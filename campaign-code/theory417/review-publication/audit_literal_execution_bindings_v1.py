#!/usr/bin/env python3
"""Check actual selected producers, original literal predicates and installed execution.

This verifies exact evidence scope. Mathematical proof depth remains the named
marking/continuity reviews; broad parent closure is expressly excluded.
"""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def tree(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():assert pin(x['path'])=={k:x[k]for k in('path','bytes','sha256')},x['path']
  for v in x.values():tree(v)
 elif type(x)is list:
  for v in x:tree(v)
selected_path=D+'root/selected-records-input-v1.json';selected=read(selected_path);by={r['ordinal']:r for r in selected['records']}
assert len(by)==89 and selected['root_adjudicated']is True and selected['automatic_promotions']==0
for i in(87,88):assert by[i]['root_adjudicated']is True and by[i]['full_parent_closed']is False
literal_path=D+'review-continuity/literal-closure-predicates-v1.json';literal=read(literal_path)
assert len(literal['rows'])==3 and len({(r['commitment_id'],r['facet_id'])for r in literal['rows']})==3
assert all(r['facet_id']=='t403-discussion-source-execution-and-retrieval'for r in literal['rows'])
assert all('or its exact missing producer is pursued and retained' in r['literal_completion_test']for r in literal['rows'])
retrieval_path=D+'review-continuity/literal-retrieval-independent-audit-v1.json';retrieval=read(retrieval_path);tree(retrieval)
assert len(retrieval['rows'])==4 and all(r['execution_credit']==0 and r['native_input_inferred']is False for r in retrieval['rows'])
public_path=D+'root/public-execution-adoption-v1.json';public=read(public_path);tree(public)
assert public['root_adjudicated']is True and public['root_selected']==pin(selected_path) and public['current_alias_activated']is False and public['final_atlas_publication_performed']is False
review=read(public['review']['path']);assert review['public_frontend_executed']is True and review['final_published_configuration_tested']is False
expected={'quartic-factor1':('constructed',2),'degree10-factor2':('constructed',2),'callback-one':('budget-stop',1),'extended-useful-partial':('obstructed',2),'changed-factor-ideal':('no-certificate',2),'boolean-factor':('no-certificate',2)}
assert {c['case']for c in review['calls']}==set(expected)
checked=[]
for c in review['calls']:
 out=read(c['output']['path']);ex=out['result']['result'];assert c['returncode']==0 and c['passed']is True and(out['result']['mode'],out['atlas_mutated'])==('explicit-native-execution',False)
 assert(ex['status'],ex['checker_calls'])==expected[c['case']]
 assert Path(out['configuration']['path']).resolve()==(R/review['configuration']['path']).resolve() and out['configuration']['sha256']==review['configuration']['sha256']
 if c['case']in('quartic-factor1','degree10-factor2'):
  v=ex['result'];assert v['sort']=='OriginalProductPullback417' and len(v['cycle_coefficients'])==352 and not any(v['source_divisor_coefficients'][174:]) and v['rational_function']['exact_function']
 if c['case']=='callback-one':assert len(ex['partial_constructions'])==1
 if c['case']=='extended-useful-partial':assert ex['result']['actual_function']['function']['cofactor_function_factors'] and any(ex['result']['remaining_extended_coefficients'])
 checked.append(dict(case=c['case'],status=ex['status'],checker_calls=ex['checker_calls'],output=c['output']))
report=dict(schema='Theory417IndependentLiteralExecutionBindingReview-v1',status='PASS-BOUNDED-EVIDENCE-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,selected_records=pin(selected_path),literal_questions=pin(literal_path),historical_retrieval=pin(retrieval_path),actual_public_execution=pin(public_path),mathematical_review=pin(D+'review-marking/advisory-packet-v1.json'),continuity_semantics=pin(D+'review-continuity/semantic-review-v3.md'),source_reconstruction_proposal=pin(D+'root/marking/reconstruction-source-proposal-v1.json'),source_reconstruction_implementation=pin(D+'root/marking/residual_period_inverse_v2.py'),source_reconstruction_execution=pin(D+'root/marking/residual-period-inverse-v2.json'),native_source_contracts=pin(D+'runtime/native-technique-contracts-v1.json'),audit_program=pin(O+'audit_literal_execution_bindings_v1.py'),checked_public_receipts=checked,selected_producer_ids=[by[87]['id'],by[88]['id']],broad_parent_closures=0,recommendation='Exact local predicate completion is supported by retrieved typed historical evidence and the root-admitted executable supported-function/pullback source mechanism. The separately executed marked-conic residue inverse retains its exact-input complete-intersection scope. Root admission and independent literal completion review must still pin their exact rows.',scope_distinctions=['PrincipalProduct417 constructs supported principal functions and original fixed-product witnesses; it is not a general marked-Hodge-class-to-ideal inverse API.','The smooth split-conic residue reconstruction is a separate executed source-directed computation, not a new general period reconstruction theorem.','Inherited CPS curve-in-surface and degree3/4/6 fake-linear controls remain guarded; no unsupported codimension-two or degree8 transfer.','Written historical retrieval is not a native construction or independent source-execution effort.','Final published configuration/manual/aliases and official successor are still pending and are not claimed by these installed-frontend receipts.'],whole_binding_completion_admitted=False,substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'literal-execution-binding-review-v1.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=report['status'],public_cases=len(checked),literal_bindings=len(literal['rows']),broad_parent_closures=0)))
