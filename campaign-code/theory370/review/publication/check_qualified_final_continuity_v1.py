"""Fresh qualification-boundary ledger and complete successor read-only audit."""
import argparse, json
from collections import Counter
from hashlib import sha256
from check_search_v1 import ROOT, canonical, pin, load, check, visit, freeze, CHECKS, ERRORS, PINS

TARGET='t370-CM15-primitive-integral-rational-exceptional-Hodge-target'

def resolve(ref):
    p=ref.get('manifest',ref);visit(p);value=load(p['path'])
    address=ref.get('json_pointer','')
    for part in address.strip('/').split('/') if address.strip('/') else []:
        part=part.replace('~1','/').replace('~0','~')
        value=value[int(part)] if isinstance(value,list) else value[part]
    if 'canonical_sha256' in ref:
        check(sha256(canonical(value)).hexdigest()==ref['canonical_sha256'],
              'qualified reference canonical value '+p['path']+address)
    return value

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--successor',required=True)
    parser.add_argument('--executed',required=True)
    parser.add_argument('--closure-observation');parser.add_argument('--validation-observation');args=parser.parse_args()
    cfg=load('theory370-search-current-v2.json');visit(cfg)
    oldfinal=load('campaign-code/theory370/review/publication/final-continuity-integrity-v2.json')
    oldref=oldfinal['current_successor'];visit(oldref)
    before=load(oldref['path']);after=load(args.successor);executed=load(args.executed)
    initial=load('campaign-code/theory370/execution-scope-v1.json')
    oldparents={q['commitment_id']:q for q in before['questions']};parents={q['commitment_id']:q for q in after['questions']}
    initialparents={q['commitment_id']:q for q in initial['questions']}
    check(len(parents)==len(after['questions'])==63 and set(parents)==set(oldparents)==set(initialparents),
          'all63 original parents preserved in qualified current full successor')
    manifest=load(cfg['reviewed_frontier']['manifest']['path']);visit(manifest)
    currentrecords=[r for lib in manifest['libraries'] for r in load(lib['records']['path'])['records']]
    current={r['id']:r for r in currentrecords}
    oldmanifest=load('atlas-deltas/theory370/reviewed-frontier-manifest-v1.json')
    oldids={r['id'] for lib in oldmanifest['libraries'] for r in load(lib['records']['path'])['records']}
    newids=set(current)-oldids
    check(len(newids)==1 and len(current)==125,'one new qualification current125addresses')
    qualifier=next(iter(newids));newpairs={(p,qualifier) for p in set(current[qualifier]['parents'])}
    oldpairs={(p,r['facet_id']) for p,q in oldparents.items() for r in q['current_facet_receiver_interpretations']}
    fullpairs={(p,r['facet_id']) for p,q in parents.items() for r in q['current_facet_receiver_interpretations']}
    check(len(oldpairs)==1417 and len({f for p,f in oldpairs})==352
          and len(newpairs)==4 and fullpairs==oldpairs|newpairs
          and len(fullpairs)==1421 and len({f for p,f in fullpairs})==353,
          'complete qualified successor1421bindings353facets exact appended union')
    oldoccurrences=0;newoccurrences=0;qualifiedcontexts=[];correctedcontexts=[];parentfieldchanges=[]
    for parent,old in oldparents.items():
        now=parents[parent]
        oldview=old['current_facet_receiver_interpretations'];newview=now['current_facet_receiver_interpretations']
        oldoccurrences+=len(oldview);newoccurrences+=len(newview)
        check(newview[:len(oldview)]==oldview,'every previous full interpretation context prefix literal '+parent)
        changed=[]
        for key,value in old.items():
            if key=='current_facet_receiver_interpretations':continue
            if key.startswith('root_theory370_'):
                if now.get(key)!=value:changed.append(key)
                continue
            if key in ('complete_theory370_new_discovery_questions','accepted_actual_math_facets_from_theory370',
                       'actual_theory370_advisory_receiver_pass_refs','prospective_theory370_next_probe_handoff'):
                check(now[key][:len(value)]==value,'prior successor facet/action handoff prefix retained '+parent+'/'+key)
            else:check(now.get(key)==value,'prior successor full parent field literal retained '+parent+'/'+key)
        parentfieldchanges.append(dict(parent=parent,qualified_current_root_fields=changed))
        check(now['question']==initialparents[parent]['question'] and now['completion_test']==initialparents[parent]['completion_test'],
              'original registered question and completion test unchanged '+parent)
        for context in newview[len(oldview):]:
            if context['facet_id']==qualifier:qualifiedcontexts.append((parent,context))
            elif context['facet_id']==TARGET:correctedcontexts.append((parent,context))
            else:check(False,'unexpected postqualification appended facet '+parent+'/'+context['facet_id'])
            literal=context.get('full_literal_root_selected_record',context.get('full_literal_authoritative_record'))
            check(literal==current[context['facet_id']] and context['literal_registered_guards']==literal['guards']
                  and context['current_remaining_operand']==literal['remaining_operand'],
                  'latest appended context full corrected record exact guards operands '+parent+'/'+context['facet_id'])
            check(context['original_facet_or_broader_parent_closed'] is False
                  and context['prospective_original_constructor_executed'] is False and context['automatic_promotions']==0,
                  'qualification current context no native or original closure '+parent+'/'+context['facet_id'])
    check({(p,c['facet_id']) for p,c in qualifiedcontexts}==newpairs and len(qualifiedcontexts)==4,
          'all4new qualifier contexts exactly once')
    expected_corrected={(p,TARGET) for p in set(current[TARGET]['parents'])}
    check({(p,c['facet_id']) for p,c in correctedcontexts}==expected_corrected and len(correctedcontexts)==4,
          'all4corrected target contexts appended while old contexts retained')
    check(oldoccurrences==4329 and newoccurrences==4337,'all4329old successor occurrences plus8qualified contexts')
    check(sum(len(q['accepted_pending_source_actions_from_theory368']) for q in after['questions'])==46,
          'all46 source action literals still carried')
    auditref=after['actual_theory370_postqualification_all1229_advisory_audit_v2']
    audit=resolve(auditref);visit(audit)
    inventory=load('campaign-code/theory370/root/operative-inventory-v1.json')
    oldbindings={(r['commitment_id'],r['facet_id']):r for r in inventory['incidences']}
    auditpairs=[];audits_by_parent={p:[] for p in parents};reference_audits=[];direct_refs=[]
    for i,row in enumerate(audit['rows']):
        pair=row['commitment_id'],row['facet_id'];auditpairs.append(pair);audits_by_parent[pair[0]].append(row)
        literal=resolve(row['exact_original_binding'])
        check(literal==oldbindings[pair] and row['original_guards']==literal['guards']
              and row['original_remaining_operand']==literal['remaining_operand']
              and row['original_prior_receiver']==literal['prior_receiver'],
              'every postqualified old binding full literal operand guard receiver '+str(pair))
        previous=resolve(row['previous_root_receiver_pass'])
        check(previous['commitment_id']==pair[0] and previous['facet_id']==pair[1],
              'postqualification actual prior individual pass pointer '+str(pair))
        check(row['original_question']==initialparents[pair[0]]['question']
              and row['original_completion_test']==initialparents[pair[0]]['completion_test']
              and row['full_parent_closed'] is False and row['original_question_or_target_completed'] is False
              and row['prospective_original_constructor_executed'] is False and row['old_mathematical_producer_reexecuted'] is False
              and row['automatic_promotions']==0 and row['receiver_local_result'] and row['next_probe'] and row['missing_operand'],
              'postqualification substantive guard pass original target remains pending '+str(pair))
        relevance_ref=row.get('exact_qualified_reference_audit')
        if relevance_ref:
            relevance=resolve(relevance_ref);reference_audits.append((pair,relevance))
            check(relevance['parent_id']==pair[0] and relevance['facet_id']==pair[1]
                  and relevance['original_receiver_changed'] is False
                  and relevance['original_guard_payload_must_remain_literal'] is True
                  and relevance['new_CM15_reference_requires_postqualification_overlay'] is True,
                  'exact CM15-sensitive reference overlay preserves original receiver '+str(pair))
            if relevance['direct_inherited_composite15_subobligation']:direct_refs.append(pair)
    check(len(auditpairs)==len(set(auditpairs))==1229 and set(auditpairs)==set(oldbindings),
          'all1229 postqualified original bindings exactly once290facets63parents')
    check(len({f for p,f in auditpairs})==290 and len(audit['source_action_rows'])==46,
          'qualified audit all290facets46source action records')
    check(len(reference_audits)==39 and len(direct_refs)==5
          and audit['counts']['qualified_CM15_reference_rows']==39
          and audit['counts']['original_receivers_without_CM15_reference']==1190,
          'exact39carrier-sensitive overlays5direct routes1190unchanged complement')
    carried_relevance=[]
    for parent,q in parents.items():
        actual=[resolve(ref) for ref in q['postqualification_theory370_all_original_receiver_audit_refs_v2']]
        check(actual==audits_by_parent[parent],'successor all actual postqualified original pass refs '+parent)
        overlay=q['postqualification_theory370_current_receiver_semantic_overlay_v2']
        for ref in overlay['qualified_inherited_reference_audit_refs']:
            relevance=resolve(ref);carried_relevance.append((parent,relevance['facet_id']))
        check(overlay['all_original_questions_completion_tests_and_remaining_operands_preserved'] is True
              and overlay['full_parent_closed'] is False and overlay['automatic_promotions']==0,
              'qualified receiver overlay original pending scope boundary '+parent)
    check(Counter(carried_relevance)==Counter(pair for pair,value in reference_audits),
          'all39specific relevance overlays carried into complete successor exactly once')
    rootcoveragepath='campaign-code/theory370/root/complete-receiver-coverage-v2.json'
    rootcoverage=load(rootcoveragepath);visit(rootcoverage)
    check(rootcoverage['adjudicated_by']=='root' and rootcoverage['automatic_promotions']==0,
          'current complete postqualification coverage root-adjudicated only')
    rootpairs=[];root_by_parent={p:[] for p in parents}
    for row in rootcoverage['rows']:
        pair=row['commitment_id'],row['facet_id'];rootpairs.append(pair);root_by_parent[pair[0]].append(row)
        literal=oldbindings[pair]
        check(row['original_guards']==literal['guards'] and row['original_remaining_operand']==literal['remaining_operand']
              and row['full_parent_closed'] is False and row['prospective_original_constructor_executed'] is False
              and row['automatic_promotions']==0,'current root qualified row retains original raw guards and pending test '+str(pair))
    check(len(rootpairs)==len(set(rootpairs))==1229 and set(rootpairs)==set(oldbindings),
          'current root qualified coverage all1229bindings exactly once')
    for parent,q in parents.items():
        references=q['actual_theory370_postqualification_receiver_passes_v2']
        check([resolve(ref) for ref in references]==root_by_parent[parent],
              'qualified current successor actual root receiver pass pointers '+parent)
    check(after['current_manual']==pin(cfg['immutable_manual']) and after['current_search_configuration']==pin(cfg['immutable_configuration']),
          'qualified final successor exact currentv2 manual and configuration')
    visit(after['current_manual']);visit(after['current_search_configuration'])
    check(after['root_finalization_pending'] is False and after['successor_opened'] is False
          and after['clean_successor_baseline_commit'] is None,'qualified final successor finalized but future campaign unopened')
    raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes();prefix=before['opening_prefix']
    check(before['opening_event_count']==1027 and sha256(raw[:prefix['bytes']]).hexdigest()==prefix['sha256']
          and len(raw[:prefix['bytes']].splitlines())==1027,'exact1027event previous closing ledger prefix preserved')
    events=[json.loads(line) for line in raw[prefix['bytes']:].splitlines()]
    check(len(events)==64 and [e['sequence'] for e in events]==list(range(1028,1092))
          and len(raw.splitlines())==1091,'actual qualification ledger1027to1091contiguous64events')
    check(events[0]['event']=='change' and set(events[0]['changes']['commitment_ids'])==set(parents)
          and all(e['event']=='attempt' for e in events[1:])
          and {e['commitment_id'] for e in events[1:]}==set(parents),
          'one qualification change then63current qualified passes')
    for event in events[1:]:
        parent=event['commitment_id']
        check(event['question_addressed']==initialparents[parent]['question'] and event['outcome']=='partial'
              and event['full_parent_closed'] is False and event['adjudicated_by']=='root' and event['automatic_promotions']==0,
              'actual qualified root partial pass original pending question '+parent)
        check(event['changes']==dict(lines=[],inputs=[],commitment_ids=[]),'qualified attempt no later reopening '+parent)
        for ref in event['evidence']:visit(ref.get('manifest',ref))
        next_fields=[key for key,value in parents[parent].items()
                     if ('root_theory370' in key or 'postqualification' in key) and value==event['next_action']]
        result_fields=[key for key,value in parents[parent].items()
                       if ('root_theory370' in key or 'postqualification' in key) and value==event['result']]
        check(bool(next_fields) and bool(result_fields),'qualified current successor action/result equals actual latest event '+parent,
              current_next_action_fields=next_fields,current_result_fields=result_fields)
    check(after['opening_event_count']==1091 and after['opening_prefix']==dict(bytes=len(raw),sha256=sha256(raw).hexdigest()),
          'qualified successor exact current1091ledger bytes')
    lanes=executed['closure_evidence']
    check(set(lanes)=={'prospective_search','source_mechanisms','atlas_publication','successor_scope'},'qualified all4required closure lanes')
    for lane,refs in lanes.items():
        check(bool(refs),'qualified nonempty closure lane '+lane)
        for ref in refs:visit(ref.get('manifest',ref))
    check(lanes['successor_scope']==[pin(args.successor)],'qualified executed scope exact actual successorv2')
    halo=load('halo-deltas/theory370/manifest.json')
    check(len(halo['clients'])==4 and halo['hard_gates']==15 and halo['hard_gates_closed']==halo['automatic_promotions']==0,
          'all4clients all15hard gates open after qualification')
    check((ROOT/args.successor).stat().st_size<100_000_000 and (ROOT/args.executed).stat().st_size<100_000_000,
          'qualified scope artifacts below100MB')
    evidence_paths=['evidence/Theory370-work-41911-v1.json','theory370-source-context-manifest-v2.json',
                    'campaign-code/theory370/trajectory/manifest-v2.json']
    for path in evidence_paths:
        packet=load(path);visit(packet)
        check(packet['automatic_promotions']==0,'qualified work/source/trajectory companion zero promotion '+path)
    text=(ROOT/'work-41911.md').read_text()
    check(evidence_paths[0] in text,'new qualification work points to exact independent evidence')
    official=[]
    for path in [args.closure_observation,args.validation_observation]:
        if path:
            packet=load(path)
            check(packet['status']=='PASS' and packet['exit_code']==0 and packet['automatic_promotions']==0
                  and packet['pending']==63 and ('scope-v2.json' in packet['command']),
                  'actual pinned latest v2 official checker observation '+path)
            official.append(pin(path))
    report=dict(schema='Theory370IndependentQualifiedFinalContinuity-v1',status='BOUNDED-PASS' if not ERRORS else 'FAIL',
        counts=dict(parents=63,previous_bindings=1417,qualified_bindings=1421,previous_facets=352,qualified_facets=353,
                    source_actions=46,previous_events=1027,current_events=1091,old_interpretations=oldoccurrences,
                    qualified_interpretations=newoccurrences,checks=len(CHECKS),pins=len(PINS)),checks=CHECKS,errors=ERRORS,
        previous_successor=oldref,current_successor=pin(args.successor),executed_scope=pin(args.executed),
        current_ledger=pin('discovery-frontier/commitments-v1.jsonl'),current_config=pin(cfg['immutable_configuration']),
        current_manual=pin(cfg['immutable_manual']),qualification_id=qualifier,
        postqualification_all1229_audit=auditref,
        root_complete_qualified_coverage=pin(rootcoveragepath),
        qualified_companion_evidence=[pin(path) for path in evidence_paths],official_observations=official,
        current_root_field_changes=parentfieldchanges,automatic_promotions=0,broad_parent_closures=0,
        original_completion_tests_pending=True,all15hard_gates_open=True,Source_instances=0,native_checker_calls=0,
        official_closure_invoked=False,old_math_replayed=False,
        authority='Exact append and authority-boundary audit; no record consistency checker decides mathematics.')
    ref=freeze('qualified-final-continuity-integrity-v1.json',report)
    print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))

if __name__=='__main__':main()
