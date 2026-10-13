"""Independent semantic hostile controls for exact set/authority conservation."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import ast, importlib.util, json, sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import whole_binding_closure_v1 as m

class Fixture:
    def __init__(self,count=2):
        self.docs={}
        self.count=count
        self.put('proof.md',dict(proof='explicit derivation'))
        self.put('source.md',dict(source='pinned finite-field hypotheses'))
        self.put('selected.json',dict(records=[dict(id='result')]))
        old=[dict(commitment_id='p',facet_id='old',evidence=['preserve exactly'])]
        self.old=dict(completed_bindings=old,automatic_promotions=0)
        pending=[['p'+str(i),'shared']for i in range(count)]+[['p','surviving']]
        self.opening=dict(all_historical_pairs=[['p','old']]+pending,operative_pairs=pending,completed_local_pairs=[['p','old']],historical_contexts_preserved=True,scoped_results_are_inputs=True,automatic_promotions=0)
        self.put('opening.json',self.opening)
        literals=[dict(commitment_id=p,facet_id=f,literal_facet_question='Original question '+p,literal_completion_test='Full exact predicate '+p,guards=['domain retained'])for p,f in pending]
        self.put('literal.json',dict(rows=literals))
        rows=[]
        for i,row in enumerate(literals[:count]):
            rows.append(dict(commitment_id=row['commitment_id'],facet_id=row['facet_id'],literal_reference=dict(self.pin('literal.json'),json_pointer='/rows/'+str(i)),literal_facet_question=row['literal_facet_question'],literal_completion_test=row['literal_completion_test'],literal_guards=row['guards'],proof_evidence=[self.pin('proof.md')],dependency_evidence=[self.pin('source.md')],reopening_conditions=['Reopen if the source or receiver changes.'],record_ids=['result'],full_literal_predicate_proved=True,full_parent_closed=False))
        self.review=dict(schema='IndependentLiteralReview-v1',status='PASS-ADVISORY',independent_of_primary=True,recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',selected_records=self.pin('selected.json'),opening_operative_view=self.pin('opening.json'),literal_questions=self.pin('literal.json'),accepted_bindings=deepcopy(rows),broad_parent_closures=0,automatic_promotions=0,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,old_completed_inputs=1,total_completed_inputs=1+count)
        self.put('review.json',self.review)
        self.admission=dict(schema='Theory397ExactBindingCompletionAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,all_broad_original_parents_pending=True,selected_records=self.pin('selected.json'),opening_operative_view=self.pin('opening.json'),literal_questions=self.pin('literal.json'),independent_review=self.pin('review.json'),completed_bindings=deepcopy(rows))
        self.put('admission.json',self.admission)
        self.decisions=dict(new_whole_binding_closures=count,new_exact_local_discharges=count,binding_completion_admission=self.pin('admission.json'))
        self.lifecycle=dict(completed_bindings=deepcopy(old)+deepcopy(rows),adjudicated_by='root',all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,automatic_promotions=0)
        self.successor=dict(deepcopy(self.opening),operative_pairs=[['p','surviving']],completed_local_pairs=[['p','old']]+pending[:count],pending_record_ids=[])
        self.local=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,completed_bindings=deepcopy(rows),new_whole_binding_closures=count,record_ids=['result'],full_parent_closed=False,remaining_broader_questions_retained=True,binding_completion_admission=self.pin('admission.json'),old_completed_inputs=1,new_completed_inputs=1+count,prospective_binding_investigations=count+1)
        self.residual=dict(root_adjudicated=True,automatic_promotions=0,residual_targets={'result':dict(full_parent_closed=False,new_pending_records=[],existing_bindings=[dict(commitment_id='p',facet_id='surviving')])})
    def put(self,path,value):self.docs[path]=deepcopy(value)
    def pin(self,path):
        raw=json.dumps(self.docs[path],sort_keys=True).encode();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
    def read(self,path):return deepcopy(self.docs[path])
    def check(self,ref):m.need(self.pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},'Changed dependency pin')
    def refresh(self):
        self.put('review.json',self.review);self.admission['independent_review']=self.pin('review.json')
        self.put('admission.json',self.admission);self.decisions['binding_completion_admission']=self.pin('admission.json')
    def validate(self):
        admission=m.validate_admission(self.decisions,self.pin('selected.json'),self.pin('opening.json'),self.read,self.check)
        m.validate_lifecycle(self.old['completed_bindings'],self.lifecycle['completed_bindings'],admission)
        return m.exact_partition(self.old,self.lifecycle,self.opening,self.successor,self.local,self.review,self.residual)

results=[]
def case(name, mutation=None, count=2, reject=True):
    fixture=Fixture(count)
    if mutation:mutation(fixture)
    try:
        value=fixture.validate()
    except (ValueError,KeyError,TypeError,IndexError)as error:
        assert reject,(name,str(error));results.append(dict(name=name,status='HOSTILE-REJECTED',reason=str(error)))
    else:
        assert not reject,name
        assert value['bindings']==1 and value['completed_inputs']==1+count and value['new_whole_binding_closures']==count and value['facets']==1
        results.append(dict(name=name,status='PASS',partition=value))

for count in (1,2,3):case('positive dynamic '+str(count),count=count,reject=False)
case('unauthorized extra drop',lambda f:f.successor.update(operative_pairs=[]))
case('reopened completed input',lambda f:f.successor['operative_pairs'].append(['p','old']))
case('deleted old completed evidence',lambda f:f.lifecycle['completed_bindings'].pop(0))
case('rewritten old evidence',lambda f:f.lifecycle['completed_bindings'][0].update(evidence=['replaced']))
case('duplicate completed row',lambda f:f.lifecycle['completed_bindings'].append(f.lifecycle['completed_bindings'][-1]))
case('duplicated opening incidence',lambda f:f.opening['operative_pairs'].append(f.opening['operative_pairs'][0]))
case('historical pair dropped',lambda f:f.successor['all_historical_pairs'].pop(0))
case('surviving residual on closed binding',lambda f:f.residual['residual_targets']['result']['existing_bindings'].append(dict(commitment_id='p0',facet_id='shared')))
case('opening investigations mislabeled successor count',lambda f:f.local.update(prospective_binding_investigations=1))
case('source dependency changed triggers reopening',lambda f:f.docs['source.md'].update(source='changed theorem hypotheses'))
case('proof dependency changed triggers reopening',lambda f:f.docs['proof.md'].update(proof='changed proof'))
case('root proof absent',lambda f:(f.admission['completed_bindings'][0].update(proof_evidence=[]),f.refresh()))
case('independent review is same primary',lambda f:(f.review.update(independent_of_primary=False),f.refresh()))
case('independent scope changed',lambda f:(f.review['accepted_bindings'][0].update(literal_completion_test='weaker predicate'),f.refresh()))
case('root authority absent',lambda f:(f.admission.update(root_adjudicated=False),f.refresh()))
case('automatic promotion attempted',lambda f:(f.admission.update(automatic_promotions=1),f.refresh()))
case('full parent closure attempted',lambda f:(f.admission.update(full_parent_closed=True),f.refresh()))
case('partial proof cannot close',lambda f:(f.admission['completed_bindings'][0].update(full_literal_predicate_proved=False),f.refresh()))
case('wrong original question',lambda f:(f.admission['completed_bindings'][0].update(literal_facet_question='different original'),f.refresh()))
case('wrong original completion',lambda f:(f.admission['completed_bindings'][0].update(literal_completion_test='weaker predicate'),f.refresh()))
case('changed original guard',lambda f:(f.admission['completed_bindings'][0].update(literal_guards=[]),f.refresh()))
case('different original row',lambda f:(f.admission['completed_bindings'][0]['literal_reference'].update(json_pointer='/rows/1'),f.refresh()))
case('unselected current producer',lambda f:(f.admission['completed_bindings'][0].update(record_ids=['unselected']),f.refresh()))
case('missing reopening condition',lambda f:(f.admission['completed_bindings'][0].update(reopening_conditions=[]),f.refresh()))
case('wrong declared count',lambda f:f.decisions.update(new_whole_binding_closures=3,new_exact_local_discharges=3))
case('unadmitted nonzero discharge',lambda f:f.decisions.pop('binding_completion_admission'))
case('mismatched discharge count',lambda f:f.decisions.update(new_exact_local_discharges=0))
# The explicit zero path remains usable without an admission, preserving the old review boundary.
f=Fixture();f.decisions=dict(new_whole_binding_closures=0,new_exact_local_discharges=0)
assert m.validate_admission(f.decisions,f.pin('selected.json'),f.pin('opening.json'),f.read,f.check) is None
m.validate_lifecycle(f.old['completed_bindings'],f.old['completed_bindings'],None)
results.append(dict(name='zero-discharge path does not require or infer admission',status='PASS'))
# Closing one of two bindings on the same facet must keep the facet pending.
f=Fixture();f.lifecycle['completed_bindings'].pop();f.local['completed_bindings'].pop();f.local['new_whole_binding_closures']=1;f.local['new_completed_inputs']=2;f.review['accepted_bindings'].pop();f.review['total_completed_inputs']=2
f.successor['operative_pairs'].append(['p1','shared']);f.successor['completed_local_pairs'].remove(['p1','shared'])
x=m.exact_partition(f.old,f.lifecycle,f.opening,f.successor,f.local,f.review,f.residual)
assert x['facets']==2 and x['bindings']==2 and x['completed_inputs']==2
results.append(dict(name='partially completed shared facet remains pending',status='PASS'))
for path in HERE.glob('*.py'):ast.parse(path.read_text())
manifest=json.loads((HERE/'candidate-plan-v1.json').read_text())
root=HERE.parents[2]
for row in manifest['preserved_originals']:
    raw=(root/row['path']).read_bytes();assert dict(path=row['path'],bytes=len(raw),sha256=sha256(raw).hexdigest())==row
results.append(dict(name='historical code pins unchanged',status='PASS',files=len(manifest['preserved_originals'])))
receipt=dict(schema='Theory397ExactClosureControls-v1',status='PASS',automatic_promotions=0,actual_math_admitted=False,authoritative_writes_performed=False,controls=results)
(HERE/'controls-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(dict(status='PASS',controls=len(results))))
