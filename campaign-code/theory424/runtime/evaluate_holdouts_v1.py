"""Prospective registry coverage experiment; no fitted model or atlas mutation."""
from common_v1 import *
import re,sys,copy,time
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
started=time.monotonic()
protocol=read(D/'prospective-protocol-v1.json');old=read(protocol['frozen_registry']['path'])['records']
# Machine-readable outputs enter the retrieval corpus before semantic annotation.
artifacts=[
('fresh-cubic','campaign-code/theory424/geometry/cubic-service-output-v1.json'),
('fresh-signed','campaign-code/theory424/integral-history/signed22-h3-v1.json'),
('fresh-central','campaign-code/theory424/integral-history/central-effective-v1.json'),
('fresh-octic','campaign-code/theory424/analytic/octic-period-output-v1.json'),
('fresh-building','campaign-code/theory424/review-lanes/orbit-state-changed-output-v1.json'),
('fresh-c49','campaign-code/theory424/root/c49-cycle-changed-response-v1.json')]
owner=QualifiedReviewedFrontier(read('theory423-search-current-v1.json'))
docs=[owner.current_view(r) for r in owner._records]
corpus_count=len(docs)
for key,path in artifacts:
    raw=read(path)
    # No manually supplied receiver/target/summary fields in this initial document.
    docs.append(dict(id=key,payload=raw,statement=json.dumps(raw,sort_keys=True),artifact=pin(path)))
put('unannotated-holdout-corpus-v1.json',dict(schema='Theory424NewUnannotatedOutputs-v1',rows=docs[-6:],automatic_promotions=0))

def tokens(x):return set(re.findall('[a-z0-9]+',x.casefold()))
prepared=[]
for r in docs:
    prepared.append((r,tokens(canonical(r).decode()),tokens(' '.join(str(r.get(k,''))for k in ['title','actual_receiver','statement','construction'])),sha256(canonical(r)).hexdigest()))

def rank(question,policy,registry):
    byid={}
    for card in registry:
        for r in card['record_refs']:byid.setdefault(r['id'],[]).append(card)
    ts=tokens(question['query']);hits=[]
    for r,full,core,digest in prepared:
        cards=byid.get(r['id'],[])
        if policy.startswith('typed'):
            cards=[c for c in cards if c['receiver']==question['receiver']]
            if not cards:continue
            card=cards[0];score=len(ts&tokens(card['summary']))
        else:
            card=None;score=len(ts&(full if policy=='full-row' else core))
            if not score:continue
        hits.append(dict(id=r['id'],score=score,record_sha256=digest,family=card['family']if card else None))
    hits.sort(key=lambda h:(-h['score'],h['id']))
    if policy=='typed-current-diverse':
        unique=[];seen=set()
        for h in hits:
            if h['family'] not in seen:unique.append(h);seen.add(h['family'])
        hits=unique
    return hits,byid

def check(question,hit,byid):
    cards=byid.get(hit['id'],[])
    for card in cards:
        if card['receiver']!=question['receiver']:continue
        if question['target'] in card['outputs']:
            return dict(accepted=True,terminal='validated-contract',contract=card['id'],family=card['family'],guards=card['guards'],residual=card['missing'])
        if set(question.get('partial',[]))&set(card['outputs']):
            return dict(accepted=True,terminal='useful-partial',contract=card['id'],family=card['family'],guards=card['guards'],residual=question['residual'])
    return dict(accepted=False,terminal='unresolved-contract' if not cards else 'typed-mismatch',residual='No exact receiver/output contract in this frozen registry; no mathematical nonexistence claim.')

def evaluate(phase,questions,registry):
    results=[]
    for question in questions:
        for policy in protocol['policies']:
            hits,byid=rank(question,policy,registry);checks=[]
            for h in hits[:3]:checks.append(dict(proposal=h,**check(question,h,byid)))
            results.append(dict(phase=phase,question=question,policy=policy,display=hits[:3],checks=checks,checker_calls=len(checks),first_useful=next((i+1 for i,c in enumerate(checks)if c['accepted']),None)))
    return results

# Finish and persist the unannotated experiment before creating new labels.
before=evaluate('unannotated',protocol['questions'],old)
put('unannotated-results-v1.json',dict(rows=before,registry=protocol['frozen_registry'],question_freeze=pin(D/'prospective-protocol-v1.json'),annotation_added=0,automatic_promotions=0))

annotations=[]
for question,(_,path) in zip(protocol['questions'],artifacts):
    outputs=[question['target']]
    if question['id']=='fresh-central':outputs=['ample-Cartier-class','effective-rational-cycle']
    annotations.append(dict(id='t424-contract-'+question['id'],family=question['family'],receiver=question['receiver'],outputs=outputs,summary=question['query'],guards=[question['residual'],'Actual source receiver is binding; this card is advisory and does not supply a missing native map.'],missing=question['residual'],record_refs=[dict(id=question['id'],record=ref(D/'unannotated-holdout-corpus-v1.json','/rows/'+str(len(annotations))))],evidence=[pin(path)],campaign=424,authority='advisory exact output annotation; root decides mathematical admission',native_composable=False,automatic_promotions=0))
put('producer-contracts-v1.json',dict(schema='Theory424BoundedProducerRegistry-v1',records=old+annotations,previous=protocol['frozen_registry'],manual_annotation=True,new_annotations=6,annotation_cost=dict(new_family_cards=6,receiver_fields=6,output_sort_fields=7,guard_and_residual_reviews=12,minimum_explicit_semantic_decisions=31,estimated_substantive_minutes=4,reading_and_admin_not_counted=True),not_free_generalization=True,automatic_promotions=0))
after=evaluate('annotated-diagnostic',protocol['questions'],old+annotations)
controls=[]
for question in protocol['questions']:
    q=copy.deepcopy(question);q['id']+='-hostile';q['receiver']+='-unmarked';q['partial']=[];controls.append(q)
for qid in ['fresh-cubic','fresh-c49']:
    q=copy.deepcopy(next(q for q in protocol['questions']if q['id']==qid));q['id']+='-partial';q['partial']=[q['target']];q['target']='full-original-global-marking-or-inverse';controls.append(q)
control_results=evaluate('guard-and-partial',controls,old+annotations)
all_results=before+after+control_results

def metrics(rows):
    return {p:dict(questions=len([r for r in rows if r['policy']==p]),useful_questions=sum(r['first_useful'] is not None for r in rows if r['policy']==p),complete_local_contracts=sum(any(c['terminal']=='validated-contract' for c in r['checks'])for r in rows if r['policy']==p),partial_questions=sum(any(c['terminal']=='useful-partial'for c in r['checks'])for r in rows if r['policy']==p),checker_calls=sum(r['checker_calls']for r in rows if r['policy']==p))for p in protocol['policies']}
metric=dict(unannotated=metrics(before),annotated_diagnostic=metrics(after),whole_lineage_unannotated=metrics([r for r in before if r['question']['split']=='whole-lineage']),temporal_unannotated=metrics([r for r in before if r['question']['split']=='temporal']))
owner.verify();owner.close()
put('search-experiment-v1.json',dict(schema='Theory424ProspectiveContractRecovery-v1',protocol=pin(D/'prospective-protocol-v1.json'),historical_qualified_records=corpus_count,new_unannotated_outputs=6,results=all_results,metrics=metric,unannotated_phase_persisted_before_annotations=True,annotation_cost=read(D/'producer-contracts-v1.json')['annotation_cost'],current_default_changed=False,learned_generalization_claim=False,seconds=time.monotonic()-started,automatic_promotions=0))
# Each policy's ordered checks is an executable bounded AST, never a proof AST.
episodes=[];canonical_cases={}
for i,row in enumerate(all_results):
    question=row['question'];key=question['id'];canonical_cases.setdefault(key,dict(question=question,family=question['family'],episode_indices=[]))['episode_indices'].append(i)
    actions=[dict(id='check'+str(j),op='check-reviewed-contract',depends=[] if j==0 else ['check'+str(j-1)],candidate=check['proposal']['id'])for j,check in enumerate(row['checks'])]
    terminal='bounded-no-path'
    if row['first_useful'] is not None:terminal=row['checks'][row['first_useful']-1]['terminal']
    episodes.append(dict(id='episode'+str(i),question_id=key,family=question['family'],phase=row['phase'],policy=row['policy'],visible_registry=protocol['frozen_registry']if row['phase']=='unannotated'else pin(D/'producer-contracts-v1.json'),initial_state_sha256=sha256(canonical(question)).hexdigest(),construction_ast=actions,checker_results=row['checks'],checker_budget=3,terminal=terminal,residual=question['residual'],reopening='A new exact receiver/output producer, changed guards or expanded checked budget may reopen this bounded result.',native_constructor_calls=0,atlas_mutated=False,authority_before='candidate',authority_after='candidate',manual_root_admission_pending=True,automatic_promotions=0))
put(T/'episodes-v1.json',dict(schema='Theory424TrajectoryEpisodes-v1',episodes=episodes,automatic_promotions=0))
put(T/'canonical-trajectories-v1.json',dict(schema='Theory424CanonicalTrajectories-v1',cases=list(canonical_cases.values()),raw_episodes=len(episodes),canonical_cases=len(canonical_cases),independent_families=6,duplicate_quotient='Policy and serialization aliases of each question are grouped; hostile and partial residual variants stay distinct, but share mathematical-family weight.',family_effective_sample_size_upper_bound=6,training_ESS=0,automatic_promotions=0))
put(T/'prospective-protocol-v1.json',dict(schema='Theory424TrajectoryProtocol-v1',runtime_protocol=pin(D/'prospective-protocol-v1.json'),checker_budget=3,model='none; symbolic baselines only',annotation_cost_charged=True,automatic_promotions=0))
hostile=[r for r in control_results if r['question']['id'].endswith('-hostile')and r['policy']=='typed-current-diverse'];partials=[r for r in control_results if r['question']['id'].endswith('-partial')and r['policy']=='typed-current-diverse']
evaluation=dict(schema='Theory424TrajectoryEvaluation-v1',search_metrics=metric,equal_cap=dict(checker_calls=3,constructors=0),actual_new_constructor_calls=3,shared_service_receipts_are_single_executions=True,hostile_receiver_cases=len(hostile),hostile_receiver_abstentions=sum(r['first_useful'] is None for r in hostile),useful_partials=sum(r['first_useful'] is not None for r in partials),full_original_target_completions=0,default_changed=False,annotation_cost=read(D/'producer-contracts-v1.json')['annotation_cost'],temporal_holdout=dict(predecessor_campaign=423,producers_campaign=424,questions=4,training_rows=0,learned_generalization_claim=False),whole_lineage_holdouts=[dict(lineage=q['family'],questions=1,registry_423_contains_lineage=False,trained_on_lineage=False)for q in protocol['questions']if q['split']=='whole-lineage'],leakage_audit=dict(independent_question_count=5,runtime_authored_question_count=1,annotations_use_question_words=True,after_annotation_scores_are_informed_diagnostics=True,features=['literal receiver','requested output sort','summary token overlap'],full_row_baseline_contains_metadata=True,id_used_only_for_ties=True,training_ESS=0,unannotated_candidates_remain_unresolved=True),RL_gate='CLOSED: no fitted model, no independent learned gain; annotations cannot satisfy readiness',automatic_promotions=0)
put(T/'evaluation-v1.json',evaluation)
put(T/'model-card-v1.json',dict(schema='Theory424SymbolicModelCard-v1',model='none',raw_episodes=len(episodes),canonical_cases=len(canonical_cases),independent_families=6,family_ESS_upper_bound=6,training_ESS=0,action_steps=sum(len(e['construction_ast'])for e in episodes),weights=None,learned_gain=False,annotation_cost=evaluation['annotation_cost'],no_path_scope='Frozen visible registry, exact literal receiver/output sorts, selected docs and checker cap3.',automatic_promotions=0))
print(json.dumps(dict(metrics=metric,episodes=len(episodes),cases=len(canonical_cases),seconds=time.monotonic()-started),indent=2))
