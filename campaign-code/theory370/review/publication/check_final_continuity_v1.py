"""Read-only final370 scope, root feedback, successor and ledger conservation.

This checker does not invoke closure or mutate authoritative state.
"""
from collections import Counter
from hashlib import sha256
import json
from check_search_v1 import ROOT, OUT, canonical, pin, load, check, visit, freeze, CHECKS, ERRORS, PINS

B='campaign-code/theory370/'
SCOPE=B+'execution-scope-v1.json'
FINAL='planning/after-theory370/scope-v1.json'
EXECUTED=B+'executed-scope-v1.json'
COVERAGE=B+'root/complete-receiver-coverage-v1.json'
WORKS=[f'evidence/Theory370-work-{n}-v1.json' for n in range(41905,41911)]

def at(value,address):
    for part in address.strip('/').split('/') if address.strip('/') else []:
        part=part.replace('~1','/').replace('~0','~')
        value=value[int(part)] if isinstance(value,list) else value[part]
    return value

def resolve(ref):
    p=ref.get('manifest',ref);visit(p)
    value=at(load(p['path']),ref.get('json_pointer',''))
    if 'canonical_sha256' in ref:
        check(sha256(canonical(value)).hexdigest()==ref['canonical_sha256'],
              'pointer canonical value '+p['path']+ref.get('json_pointer',''))
    return value

def main():
    scope=load(SCOPE);final=load(FINAL);executed=load(EXECUTED)
    original={q['commitment_id']:q for q in scope['questions']}
    successor={q['commitment_id']:q for q in final['questions']}
    check(len(original)==len(scope['questions'])==len(successor)==len(final['questions'])==63
          and set(original)==set(successor),'all63 original parents exactly once in full successor')
    check([q['commitment_id'] for q in scope['questions']]==[q['commitment_id'] for q in final['questions']],
          'full successor original parent order retained')
    inventory=load(B+'root/operative-inventory-v1.json');visit(inventory)
    original_pairs={(r['commitment_id'],r['facet_id']):r for r in inventory['incidences']}
    check(len(original_pairs)==len(inventory['incidences'])==1229
          and len({f for p,f in original_pairs})==290,'inherited1229 exact bindings290facets')
    records=load('atlas-deltas/theory370/reviewed-records-v1.json')['records'];byid={r['id']:r for r in records}
    new_pairs={(p,r['id']) for r in records for p in set(r['parents'])}
    check(len(new_pairs)==188 and len(records)==62,'new62 exact facets188set-valued parent bindings')
    coverage=load(COVERAGE);visit(coverage)
    check(coverage['adjudicated_by']=='root' and coverage['broad_parent_closures']==coverage['automatic_promotions']==0,
          'root coverage sole adjudication no broad closure promotion')
    rows=coverage['rows'];observed=[];byparent={p:[] for p in original}
    for i,row in enumerate(rows):
        pair=row['commitment_id'],row['facet_id'];observed.append(pair);byparent[pair[0]].append((i,row))
        check(pair in original_pairs and resolve(row['exact_original_binding'])==original_pairs[pair],
              'root coverage exact original binding '+str(pair))
        check(row['literal_guard_sha256']==sha256(canonical(original_pairs[pair]['guards'])).hexdigest()
              and row['literal_remaining_operand_sha256']==sha256(canonical(original_pairs[pair]['remaining_operand'])).hexdigest(),
              'root coverage full literal guards operand '+str(pair))
        binding=resolve(row['full_binding_feedback']);facet=resolve(row['full_individual_facet_feedback'])
        check(facet['facet_id']==pair[1],'actual individual facet pointer '+str(pair))
        q=original[pair[0]]
        check(row['original_question']==q['question'] and row['original_completion_test']==q['completion_test']
              and row['prospective_original_constructor_executed'] is False
              and row['original_question_or_target_completed'] is False and row['full_parent_closed'] is False
              and row['source_target_mathematical_relevance_certified_by_coverage'] is False
              and row['automatic_promotions']==0 and row['next_probe'] and row['missing_operand'] and row['receiver_local_result'],
              'each root pass substantive and original tests pending '+str(pair))
        for ref in row.get('receiver_qualifications',[]):visit(ref)
    check(len(observed)==len(set(observed))==1229 and set(observed)==set(original_pairs),
          'all1229root binding passes no missing extra or duplicates')
    check(len(coverage['parent_rows'])==63 and len(coverage['distinct_facet_passes'])==393
          and len({r['facet_id'] for r in coverage['distinct_facet_passes']})==290,
          'all63parents290distinct facets393crosslane individual packets')
    actions=coverage['source_action_rows'];action_literals=[]
    for row in actions:
        action=resolve(row['literal_original_action']);feedback=resolve(row['full_individual_feedback'])
        literal=action.get('literal_action',action)
        check(literal in original[row['parent']]['accepted_pending_source_actions_from_theory368'],
              'full literal accepted source action '+row['parent']+'/'+str(row['lane_source_action_index']))
        check(row['original_source_action_pending'] is True and row['original_source_action_executed_by_assembly'] is False
              and row['automatic_promotions']==0 and row['receiver_local_result'] and row['new_pass_or_prospective_probe']
              and row['missing_operand'],'source action new pass remains pending '+row['parent']+'/'+str(row['lane_source_action_index']))
        action_literals.append((row['parent'],sha256(canonical(literal)).hexdigest()))
    expected_actions=[(p,sha256(canonical(a)).hexdigest()) for p,q in original.items()
                      for a in q['accepted_pending_source_actions_from_theory368']]
    check(len(actions)==len(expected_actions)==46 and Counter(action_literals)==Counter(expected_actions),
          'all46 actual source actions matched exactly')

    inherited_occurrences=0;new_contexts=[];new_questions=[];new_admissions=[]
    for parent,before in original.items():
        after=successor[parent];inherited_occurrences+=len(before['current_facet_receiver_interpretations'])
        for k,v in before.items():
            actual=after[k][:len(v)] if k=='current_facet_receiver_interpretations' else after[k]
            check(actual==v,'all inherited parent fields and prefixes retained '+parent+'/'+k)
        check(resolve(after['whole_original_parent_record_from_theory370_opening'])==before,
              'lossless original whole parent ref '+parent)
        for ctx in after['current_facet_receiver_interpretations'][len(before['current_facet_receiver_interpretations']):]:
            pair=parent,ctx['facet_id'];new_contexts.append(pair);record=byid[pair[1]]
            check(ctx['full_literal_root_selected_record']==record and resolve(ctx['full_root_selected_record_ref'])==record
                  and ctx['literal_registered_guards']==record['guards'] and ctx['current_remaining_operand']==record['remaining_operand'],
                  'complete new full literal context and guards '+str(pair))
            check(ctx['original_parent_question']==before['question'] and ctx['original_parent_completion_test']==before['completion_test']
                  and ctx['original_facet_or_broader_parent_closed'] is False and ctx['prospective_original_constructor_executed'] is False
                  and ctx['semantic_executable'] is False and ctx['native_receiver_inferred'] is False and ctx['automatic_promotions']==0,
                  'new context original test remains pending '+str(pair))
        for ctx in after['complete_theory370_new_discovery_questions']:
            pair=parent,ctx['facet_id'];new_questions.append(pair);record=byid[pair[1]]
            check(ctx['full_literal_root_selected_record']==record and ctx['question']==ctx['completion_test']==record['remaining_operand']
                  and ctx['guards']==record['guards'] and ctx['local_example_closes_broader_parent'] is False,
                  'new question complete registered debt '+str(pair))
        for ctx in after['accepted_actual_math_facets_from_theory370']:
            pair=parent,ctx['facet_id'];new_admissions.append(pair)
            check(ctx['full_literal_root_selected_record']==byid[pair[1]] and ctx['full_parent_closed'] is False
                  and ctx['root_finalization_pending'] is False,'new actual admitted context finalized scoped '+str(pair))
        actualrefs=[resolve(r) for r in after['actual_theory370_advisory_receiver_pass_refs']]
        check(actualrefs==[r for i,r in byparent[parent]],'all actual root pass refs carried '+parent)
    check(inherited_occurrences==4141,'all4141 inherited interpretation occurrences preserved')
    for values,label in [(new_contexts,'contexts'),(new_questions,'questions'),(new_admissions,'admission contexts')]:
        check(len(values)==len(set(values))==188 and set(values)==new_pairs,'all188new '+label+' exact once')
    full_pairs={(p,ctx['facet_id']) for p,q in successor.items() for ctx in q['current_facet_receiver_interpretations']}
    check(full_pairs==set(original_pairs)|new_pairs and len(full_pairs)==1417 and len({f for p,f in full_pairs})==352,
          'full successor1417bindings352facets exact union')
    pending={r['id'] for r in records if r['record_kind']=='pending-question'}
    check(len(pending)==21 and set(final['complete_theory370_new_discovery_catalog']['pending_question_ids'])==pending,
          'all21 new pending questions carried independently of scoped results')

    raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes();opening=scope['opening_prefix']
    prefix=raw[:opening['bytes']]
    check(scope['opening_event_count']==963 and len(prefix.splitlines())==963
          and sha256(prefix).hexdigest()==opening['sha256'],'actual963event opening prefix byte preserved')
    appended=[json.loads(line) for line in raw[opening['bytes']:].splitlines()]
    check(len(raw.splitlines())==1027 and len(appended)==64
          and [e['sequence'] for e in appended]==list(range(964,1028)), 'actual ledger963 to1027 contiguous64append events')
    check(appended[0]['event']=='change' and all(e['event']=='attempt' for e in appended[1:]),
          'one changed producer then63 actual attempts')
    check(set(appended[0]['changes']['commitment_ids'])==set(original),'changed producer event watches all63original parents')
    check({e['commitment_id'] for e in appended[1:]}==set(original),'one attempt for every63original parent')
    for event in appended[1:]:
        parent=event['commitment_id'];before=original[parent];passes=byparent[parent]
        check(event['question_addressed']==before['question'] and event['outcome']=='partial'
              and event['full_parent_closed'] is False and event['adjudicated_by']=='root' and event['automatic_promotions']==0,
              'actual root partial original question '+parent)
        check(event['changes']==dict(lines=[],inputs=[],commitment_ids=[]),'attempt changes no later reopening '+parent)
        pointerset={e.get('json_pointer') for e in event['evidence'] if e.get('path')==COVERAGE}
        check({f'/rows/{i}' for i,row in passes}<=pointerset,'actual ledger evidence allindividual root passes '+parent)
        for ref in event['evidence']:resolve(ref)
        local={r['id'] for r in records if parent in r['parents']}
        check(set(event['result']['local_admitted_ids'])==local and set(event['atlas_disposition']['records'])==local,
              'ledger disposition exact local scoped and pending addresses '+parent)
        check(successor[parent]['root_theory370_next_action']==event['next_action']
              and successor[parent]['root_theory370_result']==event['result'],'successor root action/result equals actual ledger '+parent)
    check(final['opening_event_count']==1027 and final['opening_prefix']==dict(bytes=len(raw),sha256=sha256(raw).hexdigest()),
          'final successor exact current ledger prefix')
    check(final['successor_opened'] is False and final['clean_successor_baseline_commit'] is None,
          'successor remains unopened until future clean baseline')
    check(final['current_manual']==pin('theory370-search-manual-v1.md')
          and final['current_search_configuration']==pin('theory370-search-current-v1.json'),
          'successor actual final immutable current manual/config')
    visit(final['current_manual']);visit(final['current_search_configuration'])
    for k,v in scope.items():
        if k!='execution_status':check(executed[k]==v,'executed full scope old field retained '+k)
    lanes=executed['closure_evidence']
    check(set(lanes)=={'prospective_search','source_mechanisms','atlas_publication','successor_scope'},'all4 formal closure lanes present')
    for lane,refs in lanes.items():
        check(bool(refs),'nonempty closure evidence lane '+lane)
        for ref in refs:resolve(ref)
    check(lanes['successor_scope']==[pin(FINAL)],'closure exact final full successor')
    check((ROOT/FINAL).stat().st_size<100_000_000 and (ROOT/EXECUTED).stat().st_size<100_000_000,'fullscope artifacts below100MB')
    work_records=[]
    for workpath in WORKS:
        evidence=load(workpath);visit(evidence);work_records.extend(evidence['records'])
        check(evidence['root_admission']==pin(B+'root/scoped-math-admission-v1.json')
              and evidence['automatic_promotions']==0 and evidence['all_original_parents_pending'] is True
              and evidence['native_ports']==0,
              'work evidence exact root admission and authority boundaries '+str(evidence['work']))
        text=(ROOT/f"work-{evidence['work']}.md").read_text()
        check(workpath in text,'individual work markdown points to exact evidence '+str(evidence['work']))
    check(len(work_records)==len(set(work_records))==62 and set(work_records)==set(byid),
          'six finegrain work evidence phases cover exact62records once')
    halo=load('halo-deltas/theory370/manifest.json');visit(halo)
    check(len(halo['clients'])==4 and halo['hard_gates']==15 and halo['hard_gates_closed']==halo['automatic_promotions']==0,
          'all4 benchmark clients all15hard gates remain open')
    ats=load(B+'trajectory/model-card-v1.json');manifest=load(B+'trajectory/manifest-v1.json');visit(ats);visit(manifest)
    check(ats['admissible_training_ESS']==manifest['ESS']==0 and ats['prototype_family_ESS']==manifest['prototype_ESS']==1
          and ats['training'] is False and ats['learned_inference'] is False and ats['return_conditioning'] is False
          and ats['RL'] is False and ats['readiness_gate'] is False and ats['automatic_promotions']==0,
          'ATS no training/inference RL readiness ESS0 prototype1 scoped family')
    report=dict(schema='Theory370IndependentFinalPublicationContinuity-v1',status='BOUNDED-PASS' if not ERRORS else 'FAIL',
        counts=dict(parents=63,inherited_bindings=1229,inherited_facets=290,new_bindings=188,new_facets=62,
                    successor_bindings=1417,successor_facets=352,inherited_interpretation_occurrences=4141,
                    source_actions=46,opening_events=963,closing_events=1027,checks=len(CHECKS),pins=len(PINS)),
        checks=CHECKS,errors=ERRORS,evidence=[pin(p) for p in [SCOPE,FINAL,EXECUTED,COVERAGE,*WORKS,
            'discovery-frontier/commitments-v1.jsonl','halo-deltas/theory370/manifest.json',B+'trajectory/manifest-v1.json']],
        original_completion_tests_pending=True,all15_hard_gates_open=True,new_questions_complete_handoff=True,
        broad_parent_closures=0,automatic_promotions=0,Source_instances=0,native_checker_calls=0,
        official_closure_invoked=False,mathematical_soundness_decided_by_this_checker=False)
    ref=freeze('final-continuity-integrity-v1.json',report)
    print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))

if __name__=='__main__':main()
