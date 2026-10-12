"""Serialize the root's explicit, reviewed Theory388 decisions.

This is campaign-local transcription, not an automatic promotion policy.
Continuity and runtime admissions are deliberately separate decisions.
"""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory388/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    p=Path(p)
    if p.is_absolute():p=p.relative_to(R)
    b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
    b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    assert len(b)<100_000_000
    f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,('immutable',p)
    else:f.write_bytes(b)
    return pin(p)
def ptr(p,s):return dict(manifest=pin(p),json_pointer=s,full_record_preserved=True)
def normalize(x):
    if isinstance(x,list):return [normalize(v) for v in x]
    if isinstance(x,dict):
        out={k:normalize(v) for k,v in x.items()}
        if 'path' in x and 'sha256' in x:
            p=Path(x['path'])
            if p.is_absolute() and p.is_relative_to(R):
                q=pin(p);assert q['sha256']==x['sha256'];out.update(q)
        return out
    return x
def evidence(x):
    out=[]
    if isinstance(x,list):
        for v in x:out+=evidence(v)
    if isinstance(x,dict):
        if {'path','sha256'}<=x.keys():
            p=Path(x['path'])
            if not p.is_absolute() or p.is_relative_to(R):
                if (R/p).exists():
                    q=pin(p);assert q['sha256']==x['sha256'];out.append(q)
        else:
            for v in x.values():out+=evidence(v)
    return out
def text(x):return ' '.join(map(str,x)) if isinstance(x,list) else str(x)

assert (R/D/'root/mathematical-adjudication-v1.md').exists()
targets=read(D+'root/record-target-policy-v1.json')['targets']
scope=read(D+'execution-scope-v1.json')
parents={q['commitment_id']:q for q in scope['questions']}
operative={tuple(v) for v in read(scope['operative_binding_view']['path'])['operative_pairs']}
tests=read(D+'continuity-prep/complete-assignment-v1.json')['tests']
oldtests=read('campaign-code/theory387/root/successor-test-portfolio-v2.json')['tests']
inventory='campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json'
literals=read(inventory)['source_actions']
reviews={};source_reviews={};reviewfiles=[]
for lane,key in [('integral','source_reviews'),('analytic','rows'),('geometry','source_actions')]:
    assert (R/D/('review-'+lane)/'seal-v1.json').exists()
    p=D+'review-'+lane+'/review-v1.json';reviewfiles.append(pin(p))
    for i,v in enumerate(read(p)['records']):reviews[v['id']]=(v,p,i)
    sp=D+'review-'+lane+('/source-action-reviews-v1.json' if lane=='analytic' else '/source-reviews-v1.json')
    for i,v in enumerate(read(sp)[key]):
        n=v.get('source_action_ordinal',v.get('inventory_ordinal'))
        source_reviews.setdefault(n,[]).append((lane,v,sp,'/'+key+'/'+str(i)))

rows=[]
for lane,cp,key in [('integral-history','integral-history/per-test-results-v1.json','tests'),('geometry','geometry/candidate-records-v1.json','records'),('analytic','analytic/proposed-records-v3.json','records')]:
    cp=D+cp
    for i,old in enumerate(read(cp)[key]):
        n=old.get('ordinal') or old.get('hypotheses_and_guards',{}).get('original_test',{}).get('ordinal')
        assert n
        t=oldtests[n-1];ps=targets[str(n)]
        binds=[b for b in t.get('existing_bindings',[]) if b['commitment_id'] in ps]
        proof=pin(D+lane+('/derivations-v1.md' if lane=='geometry' else '/primary-proofs-v1.md'))
        rows.append(dict(id=old['id'],test_ordinal=n,test_ordinals=[n],integration_lane=lane,
            parents=ps,existing_bindings=binds,watched_facets=sorted({b['facet_id'] for b in binds}),
            statement=old.get('statement',old.get('result')),remaining_operand=old.get('remaining_operand',old.get('residual')),
            evidence=evidence(old)+[proof,pin(cp)],written_proof=proof,
            original_candidate=ptr(cp,'/'+key+'/'+str(i)),
            prospective_test=ptr(D+'continuity-prep/complete-assignment-v1.json','/tests/'+str(n-1)),
            guards=[t['broader_nonclaim']],callable_services=[]))
for old in read(D+'root/metric-candidate-records-v1.json')['records']:
    r=copy.deepcopy(old);r['integration_lane']='root';rows.append(r)
r=read(D+'root/nilmanifold-candidate-v1.json');r['integration_lane']='root';rows.append(r)
service_map={8:['gamma','interval'],9:['angular'],10:['clifford'],11:['cir'],12:['contact'],13:['foxh','convolution'],14:['halfstein'],30:['correlated','ruled'],34:['doeblin','sector'],35:['entropy'],41:['moving'],45:['pinching'],49:['interval','primitive'],52:['correlated','ruled']}
for r in rows:
    rev,p,i=reviews[r['id']]
    r['statement']=rev['reviewed_statement'];r['remaining_operand']=rev['retained_residual']
    r['guards']+= [text(rev.get('qualification',''))]+list(rev.get('reviewed_current_guards',[]))
    r['independent_review']=ptr(p,'/records/'+str(i))
    r['evidence']+=evidence(rev.get('proof_and_evidence',[]))+[pin(p),pin(D+'root/mathematical-adjudication-v1.md')]
    n=r.get('test_ordinal')
    if n==2:r['statement']=r['statement'].replace('with seven2-generators','with eight2-generators (seven comparison faces and G)')
    if n==28:r['remaining_operand']='The varying metric and finite-cover heat identity are now supplied by the current companion result. Construct the explicit bar-to-geometric orientation map and an original Work2/Psi map satisfying the retained commutator and generator guards.'
    if n in [24,32,33]:
        r['evidence'] += [pin(D+'review-geometry/K3-source-correction-v1.json'),pin(D+'root/cross-review-v1.json'),pin(D+'root/cross-review-derivations-v1.md')]
    if n==33:r['statement']+=' In the corresponding numerical comparison family the bound holds exactly for positive integer g>=61; this is not a generalization of the source theorem.'
    if r['id']=='t388-heisenberg-varying-metric-ricci-flow':
        r['statement']+=' Integer coverings satisfy delta_n* g_r(s)=n^2 g_(nr)(s/n^2) and the exact rescaled evolving-heat intertwiner.'
        r['remaining_operand']='Construct the explicit bar-to-geometric orientation map and compare normalized finite-cover heat/entropy on the changed metric carriers. Original Work2/Psi and physical-law adapters retain their commutator, state and generator obligations.'
        r['evidence'] += [pin(D+'review-integral/nilmanifold-cover-heat-relation-v1.json'),pin(D+'root/cross-review-v1.json'),pin(D+'root/cross-review-derivations-v1.md')]
        r['guards'].append('The general finite-cover heat identity is written mathematics, not a new public solver; r changes to nr and time scales by n^2.')
    if n in service_map:r['callable_services']=['t388-analytic-'+x for x in service_map[n]]
    if n==5:r['callable_services']=['t388-checked-schreyer']
    if n in [31,50,57]:r['callable_services']=['t388-cm11-integral-pairing']
    r.setdefault('existing_bindings',[])
    r['existing_bindings']=[b for b in r['existing_bindings'] if (b['commitment_id'],b['facet_id']) in operative]
    r['watched_facets']=sorted({b['facet_id'] for b in r['existing_bindings']})
    assert set(r['parents'])<=set(parents)
    r['parent_question_guards']=[dict(commitment_id=p,question=parents[p]['question'],guard='Only the stated scoped receiver result is supplied; the full original completion test and all missing maps remain pending.') for p in r['parents'] if not any(b['commitment_id']==p for b in r['existing_bindings'])]
    # A source association publishes the independently reviewed application and
    # guard, never repeats an erroneous draft assertion as current evidence.
    extra=r.get('source_action_results',r.get('source_application_results',[])) if r['integration_lane']=='root' else []
    r['source_action_results']=extra
    ns=sorted({s for k in r.get('test_ordinals',[]) for s in tests[k-1]['source_action_ordinals']})
    for s in ns:
        options=source_reviews[s];lane=r['integration_lane'].replace('-history','')
        preferred=[x for x in options if x[0]==lane] or options
        for sl,v,sp,jp in preferred:
            qualification=v.get('qualification','')
            application=v.get('reviewed_changed_application',v.get('reviewed_application',v.get('reviewed_statement','')))
            guard=v.get('reviewed_current_source_guard',v.get('source_specific_guards',v.get('reviewed_current_guards',qualification)))
            residual=v.get('reviewed_residual',v.get('retained_residual',v.get('precise_remaining_operands',r['remaining_operand'])))
            lit=literals[s]
            r['source_action_results'].append(dict(source_action_ordinal=s,commitment_id=v['commitment_id'],
                literal_source_ref=ptr(inventory,'/source_actions/'+str(s)),source_specific_guard=text(guard),
                exact_literal_next_action=lit.get('original_literal_next_action',lit.get('next_action',lit.get('literal_next_action','See pinned complete literal source record.'))),
                actual_changed_application=text(application),qualification=text(qualification),residual=text(residual),
                source_result_ref=ptr(sp,jp),independent_source_review=ptr(sp,jp),
                source_read_packet=ptr(sp,jp),evidence=evidence(v.get('proof_and_evidence',[]))+[pin(sp)],
                status='reviewed-scoped-application-with-original-source-guards',parent_pending=True,
                literal_source_action_closed=False,automatic_promotions=0))
    r['evidence']=list({v['path']:v for v in normalize(r['evidence'])}.values())
    r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory388',record_kind='scoped-result',
        authority_class='formally-verified-algebraic-kernel' if r['id']=='t388-orthogonal-remainder-formal-kernel' else 'reviewed-written-and-selectively-reconstructed-exact-result',
        status='admitted-scoped-with-receiver-guards',root_adjudicated=True,root_adjudication_required=False,
        independent_review_required=False,semantic_executable=False,native_ports=0,native_input_inferred=False,
        receiver_scope_binding=False,full_parent_closed=False,original_completion_tests_pending=True,automatic_promotions=0)
    r=normalize(r)
rows=normalize(rows)
assert len(rows)==len({r['id'] for r in rows})==62
assert {s['source_action_ordinal'] for r in rows for s in r['source_action_results'] if 'source_action_ordinal'in s}==set(range(46))
assert {k for r in rows for k in r.get('test_ordinals',[])}==set(range(1,58))
selected=put(D+'root/selected-records-input-v1.json',dict(schema='Theory388RootSelectedRecords-v1',records=rows,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
residuals={};handoff=[]
for r in rows:
    t=dict(existing_bindings=r['existing_bindings'],cross_line_guard_bindings=[],parent_question_guards=r['parent_question_guards'],new_pending_records=[],full_parent_closed=False,
        completed_subtests=[r['statement']],remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],qualifications=r['guards'],automatic_promotions=0)
    residuals[r['id']]=t
    handoff.append(dict(t,record_id=r['id'],source_scoped_record=r['id'],candidate_parents=r['parents'],literal_remaining_operand=r['remaining_operand'],disposition='enrich-existing-open-residuals-with-completed-clause-annotations',root_manual_disposition=True))
rp=put(D+'root/root-residual-decisions-v1.json',dict(schema='RootReceiverResidualDecisions-v1',selected=selected,residual_targets=residuals,new_whole_binding_closures=0,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
put(D+'root/residual-handoff-v1.json',dict(rows=handoff,standalone_pending=[],all_original_parents_pending=True,literal_residual_reuse_not_question_omission=True,root_residual_decision=rp,automatic_promotions=0))
oldpath='campaign-code/theory387/root/local-debt-lifecycle-v3.json'
old=read(oldpath);life=copy.deepcopy(old)
life.update(current_campaign='Theory388',parent_lifecycle=pin(oldpath),new_exact_local_discharges=0,new_completed_scoped_clauses=62,root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'))
life['partial_completed_clauses'] += [dict(record_id=r['id'],completed=r['statement'],remaining=r['remaining_operand'],evidence=r['evidence']) for r in rows]
assert life['completed_bindings']==old['completed_bindings'] and len(life['completed_bindings'])==94
put(D+'root/local-debt-lifecycle-v1.json',life)
put(D+'root/reviewed-mathematics-freeze-v1.json',dict(schema='Theory388ReviewedMathematicsFreeze-v1',reviews=reviewfiles,
    review_seals=[pin(D+'review-'+x+'/seal-v1.json') for x in ['integral','analytic','geometry']],
    root_derivations=pin(D+'root/cross-review-derivations-v1.md'),selected=selected,root_adjudicated=True,automatic_promotions=0))
put(D+'root/scoped-math-admission-v1.json',dict(schema='RootScopedMathematicsAdmission-v1',records=selected,root_adjudicated=True,adjudicated_by='root',decision='Admit exactly62 reviewed scoped clauses and their source-specific qualifications; no broad parent, whole binding or global native rule closure.',automatic_promotions=0))
print(json.dumps(dict(status='ROOT-MATHEMATICS-ADMITTED',records=62,original_tests=57,source_actions=46,broad_closures=0)))
