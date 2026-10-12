"""Serialize root's explicit decisions after reading all three sealed reviews.

This is not a promotion policy. It serves this campaign's manually selected
63 clauses and preserves every broader receiver obligation.
"""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory387/'
def read(p):
    b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
    p=Path(p);p=p.relative_to(R) if p.is_absolute() else p
    b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
    b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();assert len(b)<100_000_000
    f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,('immutable output',p)
    else:f.write_bytes(b)
    return pin(p)
def pointer(p,s):return dict(manifest=pin(p),json_pointer=s,full_record_preserved=True)
def norm(x):
    if isinstance(x,dict):
        if {'path','bytes','sha256'}<=x.keys():
            p=Path(x['path'])
            if p.is_absolute() and p.is_relative_to(R):
                q=pin(p);assert (q['bytes'],q['sha256'])==(x['bytes'],x['sha256']);return dict(x,**q)
        return {k:norm(v) for k,v in x.items()}
    if isinstance(x,list):return [norm(v) for v in x]
    return x
def texts(x):
    if isinstance(x,str):return [x]
    if isinstance(x,list):return [str(v) for v in x]
    if isinstance(x,dict):return [k+': '+str(v) for k,v in x.items()]
    return []

assert (R/D/'root/mathematical-adjudication-v1.md').exists(),'Root must first state its manual decision'
for lane in ['geometry','integral','analytic']:assert (R/D/('review-'+lane)/'seal-v1.json').exists()
reviews={};reviewfiles=[]
for lane in ['geometry','integral','analytic']:
    p=D+'review-'+lane+'/review-v1.json';reviewfiles.append(pin(p))
    for i,x in enumerate(read(p)['records']):reviews[x.get('id',x.get('record_id'))]=(x,p,i)
scope=read(D+'execution-scope-v1.json');operative={tuple(p) for p in read(scope['operative_binding_view']['path'])['operative_pairs']}
parent_questions={q['commitment_id']:q for q in scope['questions']}
rows=read(D+'root/selected-records-draft-v1.json')['records']
for r in rows:
    if r['id']=='t387-cm11-rosati-metric-galois-adapter':
        review,p,idx=reviews['t387-geometry-cm11-special-orbits'] if 't387-geometry-cm11-special-orbits' in reviews else next(v for v in reviews.values() if v[0].get('ordinal')==31)
    else:review,p,idx=reviews[r['id']]
    if r['id']!='t387-cm11-rosati-metric-galois-adapter':r['statement']=review['reviewed_statement']
    r['remaining_operand']=review['retained_residual'] if r['id']!='t387-cm11-rosati-metric-galois-adapter' else r['remaining_operand']
    r['guards']+=texts(review.get('qualification',review.get('qualifications',[])))+texts(review.get('reviewed_current_guards',[]))
    r['independent_review']=pointer(p,'/records/'+str(idx))
    r['evidence']+=[pin(p),pin(D+'root/mathematical-adjudication-v1.md')]
    for key in ['proof_and_evidence','independent_evidence']:
        r['evidence']+=norm(review.get(key,[]))
    if r['id']=='t387-period-cell-tangent-metric':
        r['statement']=r['statement'].replace('exact rank-two tangent Gram','positive rank-three tangent Gram with a rank-two correction to the identity')
        r['guards'].append('The full tangent Gram has rank3; only H-I has rank2. The old candidate wording is corrected here.')
    if r.get('test_ordinal')==22:
        r['statement']='All positive coprime diagonal Rees weights give an integral central fibre exactly at(2,3); every other branch has a nonintegral central fibre, including the nonreduced single line X^3=0.'
    if r.get('test_ordinal')==41:
        r['statement']+=' With the data law Q fixed, three distinct positive supports and two distinct positive dampings give a strictly convex quadratic KSD objective on the weight simplex and a unique weight minimizer.'
        r['guards'].append('Hold Q fixed when varying candidate weights; the checker evaluates the Hessian at matching supplied source weights. This does not identify moving supports or unrestricted Thorin laws.')
        r['evidence'].append(pin(D+'root/cross-review-derivations-v1.md'))
    if r['id']=='t387-integral-chain-metric-cancellation':
        r['remaining_operand']='The reducing-subspace criterion and rational repair are now supplied by the new companion result. Optimal chain-section energy, integral/equivariant compatibility and actual physical fold/history/generator transport remain open.'

newcurve=read(D+'review-geometry/new-candidate-v1.json')
rows.append(dict(id='t387-review-cm11-full25-curve-functional-span',integration_lane='geometry',
    parents=['compiler-cm-primitive-field-extension'],watched_facets=[],
    statement='Eleven actual curves (1+zeta^k+pi^2)_*C over F243 enlarge the CM11 divisor-pairing span from15 to25 and its fixed rank from3 to5; the invariant integral theta-degree image remains5Z in the enlarged generated lattice.',
    remaining_operand='Saturate the numerical curve lattice and construct an invariant degree-one producer or a bounded obstruction beyond this family; retain Chow descent, characteristic-zero lifting and rational H1 marking as separate targets.',
    guards=['Actual CM11 Jacobian and retained divisor recipes over F243; full rational NS dimension25 is independently established.','The fixed degree5Z calculation is confined to the declared generated functional lattice; no universal no-cycle theorem or Chow equivalence follows.'],
    evidence=[pin(D+'review-geometry/new-candidate-v1.json'),pin(D+'review-geometry/curve-span-completion-v1.json'),pin(D+'review-geometry/review-v1.md'),pin(D+'root/review-cm11-new-curves-v1.json'),pin(D+'root/cross-review-derivations-v1.md')],
    callable_services=['t387-cm11-divisor-metric'],independent_review=pin(D+'root/review-cm11-new-curves-v1.json')))
newchain=read(D+'review-integral/new-relation-candidate-v1.json')
rows.append(dict(id=newchain['record_id'],integration_lane='root',parents=newchain['parents'],watched_facets=[],
    statement=newchain['statement']+' The actual cube has a nonzero rank-one energy penalty.',
    remaining_operand='Construct and compare energy-optimal chain sections under retained integral/equivariant restrictions; test larger original subcomplexes and actual fold/history or physical generator maps.',
    guards=newchain['side_conditions']+[newchain['parent_question_guard'],'The repaired section is rational and is not asserted energy-minimizing among chain sections.'],
    evidence=norm(newchain['evidence'])+[pin(D+'root/cross-review-derivations-v1.md')],
    callable_services=['t387-integral-chain-metric'],independent_review=pin(D+'review-integral/new-relation-candidate-v1.json')))
services_by_test={8:['gamma','gamma-square'],9:['angular-middle','triangle-positive'],10:['dirac'],11:['cir'],12:['contact','contact-critical'],13:['thorin'],14:['stein'],26:['witt'],27:['witt'],30:['history','ruled371'],34:['doeblin'],35:['entropy','entropy-critical'],41:['msde'],45:['triangle-positive'],49:['native','gamma-square'],52:['crossline']}
for r in rows:
    n=r.get('test_ordinal')
    if n in services_by_test:r['callable_services']=['t387-separately-callable-'+x for x in services_by_test[n]]
    if n==48:r['callable_services']=['t387-nonreduced-series']
    if r['id']=='t387-cm11-rosati-metric-galois-adapter':r['callable_services']=['t387-cm11-divisor-metric','t387-exact-metric-profile']
    if r['id']=='t387-integral-chain-metric-cancellation':r['callable_services']=['t387-integral-chain-metric','t387-chain-metric-profile']
    assert set(r['parents'])<=set(parent_questions) and r['parents']
    pairs=r.get('existing_bindings',[dict(commitment_id=p,facet_id=f) for p in r['parents'] for f in r['watched_facets'] if (p,f) in operative])
    pairs=[b for b in pairs if (b['commitment_id'],b['facet_id']) in operative and b['commitment_id'] in r['parents']]
    r['existing_bindings']=pairs;r['watched_facets']=sorted({b['facet_id'] for b in pairs})
    r['parent_question_guards']=[dict(commitment_id=p,question=parent_questions[p]['question'],guard='The stated scoped result is an input; the original completion test and unconstructed receiver maps remain pending.') for p in r['parents'] if not any(b['commitment_id']==p for b in pairs)]
    r['evidence']=list({x['path']:x for x in norm(r['evidence'])}.values())
    for x in r['evidence']:assert pin(x['path'])=={k:x[k] for k in ['path','bytes','sha256']},x
    r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory387',record_kind='scoped-result',
        authority_class='formally-verified-algebraic-kernel' if r['id']=='t387-metric-contraction-formal-kernel' else 'reviewed-written-and-selectively-reconstructed-exact-result',
        status='admitted-scoped-with-receiver-guards',root_adjudicated=True,root_adjudication_required=False,
        independent_review_required=False,semantic_executable=False,native_ports=0,native_input_inferred=False,
        receiver_scope_binding=False,full_parent_closed=False,original_completion_tests_pending=True,automatic_promotions=0)
assert len(rows)==len({r['id'] for r in rows})==63
selected=put(D+'root/selected-records-input-v1.json',dict(schema='Theory387RootSelectedRecords-v1',records=rows,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
targets={};handoff=[]
for r in rows:
    t=dict(existing_bindings=r['existing_bindings'],cross_line_guard_bindings=[],parent_question_guards=r['parent_question_guards'],
        new_pending_records=[],full_parent_closed=False,completed_subtests=[r['statement']],
        remaining_operand=r['remaining_operand'],next_action=r['remaining_operand'],qualifications=r['guards'],automatic_promotions=0)
    targets[r['id']]=t;handoff.append(dict(t,record_id=r['id'],source_scoped_record=r['id'],candidate_parents=r['parents'],
        literal_remaining_operand=r['remaining_operand'],disposition='enrich-existing-open-residuals-with-completed-clause-annotations',root_manual_disposition=True))
residual=put(D+'root/root-residual-decisions-v1.json',dict(schema='RootReceiverResidualDecisions-v1',selected=selected,residual_targets=targets,new_whole_binding_closures=0,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
put(D+'root/residual-handoff-v1.json',dict(rows=handoff,standalone_pending=[],all_original_parents_pending=True,literal_residual_reuse_not_question_omission=True,root_residual_decision=residual,automatic_promotions=0))

# Each binding retains its complete literal input and a fresh reviewed application
# by exact reference. Current feedback does not overwrite historical contexts.
coverage=[];source_reviews=[];families={}
for lane,reviewlane in [('geometry','geometry'),('integral-history','integral'),('analytic','analytic')]:
    ap=D+'continuity-prep/assignment-'+lane+'-v1.json';assignment=read(ap)
    assigned={(r['commitment_id'],r['facet_id']):(i,r) for i,r in enumerate(assignment['original_binding_assignments'])}
    bp=D+'review-'+reviewlane+'/binding-reviews-v1.json.gz';doc=read(bp);key='bindings' if 'bindings'in doc else 'rows';brs=doc[key]
    assert {(r['commitment_id'],r['facet_id']) for r in brs}==set(assigned)
    ff=set()
    for i,b in enumerate(brs):
        pair=(b['commitment_id'],b['facet_id']);ai,old=assigned[pair]
        if lane=='geometry':
            application=b['reviewed_mathematical_application']+' '+str(b['receiver_local_composition_test']);remaining=b['literal_remaining_operand'];family=b['independent_mathematical_family']
        elif lane=='integral-history':
            q=b['independent_review'];application=q['necessary_receiver_equation_and_actual_obstruction']+' '+q['new_family_equation_under_review'];remaining=q['literal_operand_compared'];family=q['shared_mathematical_family']
        else:
            application=b['reviewed_parent_local_pass']+' '+b['reviewed_family_statement'];remaining=b['retained_residual'];family=b['reviewed_family_id']
        ff.add(str(family))
        matches=[r for r in rows if any((v['commitment_id'],v['facet_id'])==pair for v in r['existing_bindings'])]
        coverage.append(dict(commitment_id=pair[0],facet_id=pair[1],lane=lane,
            original_complete_assignment=pointer(ap,'/original_binding_assignments/'+str(ai)),
            all_context_indices=old['all_historical_context_indices'],literal_original_and_all_current_contexts_retained=True,
            independent_reviewed_application=pointer(bp,'/'+key+'/'+str(i)),receiver_local_argument=application,
            current_residual=remaining,current_precise_scoped_residuals=[dict(record_id=r['id'],remaining_operand=r['remaining_operand']) for r in matches],
            current_completed_clause_inputs=[r['id'] for r in matches],
            all_parent_level_new_producers=[r['id'] for r in rows if pair[0] in r['parents']],
            root_qualification='Accept only this explicit receiver-local comparison. A new producer elsewhere in the parent does not supply the missing marked map. Original and historical context guards remain; completed clauses are inputs, not repeated debt.',
            shared_mathematical_family=str(family),independent_experiment_per_binding=False,
            facet_closed=False,broader_parent_closed=False,adjudicated_by='root',automatic_promotions=0))
    families[lane]=dict(bindings=len(brs),facets=len({b['facet_id'] for b in brs}),families=len(ff))
    sp=D+'review-'+reviewlane+('/source-action-reviews-v1.json' if lane=='analytic' else '/source-reviews-v1.json');source_reviews.append(pin(sp))
coverage.sort(key=lambda r:(r['commitment_id'],r['facet_id']))
assert len(coverage)==len({(r['commitment_id'],r['facet_id']) for r in coverage})==2290
assert {(r['commitment_id'],r['facet_id']) for r in coverage}==operative
put(D+'root/complete-receiver-coverage-v1.json',dict(schema='Theory387CompleteReceiverCoverage-v1',rows=coverage,
    bindings=2290,facets=556,parents=63,source_actions=46,source_action_reviews=source_reviews,lane_family_counts=families,
    inherited_all165_analytic_qualifications=pin(D+'review-analytic/binding-source-qualifications-v1.json'),
    independent_math_families_not_binding_count=True,all_literal_source_actions_partial=True,
    root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
oldpath='campaign-code/theory386/root/local-debt-lifecycle-v1.json';old=read(oldpath)
life=copy.deepcopy(old);life.update(current_campaign='Theory387',parent_lifecycle=pin(oldpath),new_exact_local_discharges=0,new_completed_scoped_clauses=63,
    root_mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'))
life['partial_completed_clauses']+=[dict(record_id=r['id'],completed=r['statement'],remaining=r['remaining_operand'],evidence=r['evidence']) for r in rows]
assert life['completed_bindings']==old['completed_bindings'] and len(life['completed_bindings'])==94
put(D+'root/local-debt-lifecycle-v1.json',life)
put(D+'root/reviewed-mathematics-freeze-v1.json',dict(schema='Theory387ReviewedMathematicsFreeze-v1',reviews=reviewfiles,
    lane_advisories=[pin(D+'geometry/seal-v1.json'),pin(D+'integral-history/advisory-packet-v1.json'),pin(D+'analytic/seal-v1.json')],
    review_seals=[pin(D+'review-'+x+'/seal-v1.json') for x in ['geometry','integral','analytic']],
    root_derivations=pin(D+'root/cross-review-derivations-v1.md'),selected=selected,root_adjudicated=True,automatic_promotions=0))
put(D+'root/scoped-math-admission-v1.json',dict(schema='RootScopedMathematicsAdmission-v1',root_adjudicated=True,adjudicated_by='root',records=selected,
    decision='Admit exactly these63 scoped clauses after source, receiver and independent reconstruction review. No broad parent closure or native rule is authorized.',automatic_promotions=0))
print(json.dumps(dict(status='ROOT-MATHEMATICS-ADMITTED',records=63,bindings=2290,broad_closures=0,automatic_promotions=0)))
