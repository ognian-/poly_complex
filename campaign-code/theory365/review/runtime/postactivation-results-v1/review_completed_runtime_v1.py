"""Inspect completed real root Source/CLI outputs; no fresh Source execution."""
from hashlib import sha256
import gzip
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[5]
HERE=Path(__file__).resolve().parent
SOURCE='campaign-code/theory365/postchange/receipt.json'
CLI='campaign-code/theory365/root/cli/receipt-v2.json'
checks=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(name)
def read(path):return json.loads((ROOT/path).read_bytes())
def ref(path):
    raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def verify_ref(row):check('actual output digest '+row['path'],ref(row['path'])['sha256']==row['sha256'])


def main():
    missing=[p for p in (SOURCE,CLI) if not(ROOT/p).is_file()]
    if missing:
        print(json.dumps(dict(status='PENDING completed root receipts',missing=missing,Source_backend_instances=0)))
        return 2
    source=read(SOURCE); cli=read(CLI)
    check('completed Source PASS',source['status']=='PASS' and source['request_count']==205
          and source['fresh_root_query_calls']==205 and len(source['requests'])==205)
    check('no omitted Source branches',source['uncaptured_branches']==0
          and source['native_checker_calls']==0 and source['automatic_promotions']==0
          and source['new_mathematical_discoveries_claimed'] is False)
    verify_ref(source['freeze']); freeze=read(source['freeze']['path'])
    check('actual reviewed backend',source['actual_backend']=='theory365_live_search_current')
    check('actual205 frozen requests',len(freeze['requests'])==205)
    frozen={q['id']:q for q in freeze['requests']}; check('unique frozen requests',len(frozen)==205)
    check('all frozen requests consumed',{q['id']for q in source['requests']}==set(frozen))
    parent_count=facet_count=returned=rejected=0; ports=None
    for row in source['requests']:
        verify_ref(row['raw']); payload=json.loads(gzip.decompress((ROOT/row['raw']['path']).read_bytes()))
        request=payload['request']; result=payload['result']; error=payload['error']
        check('exact frozen request '+row['id'],request==frozen[row['id']])
        check('captured actual Source branch '+row['id'],payload['source_query_branch_captured'] is True)
        if request['kind']=='parent':
            parent_count+=1
            check('exact original parent retained '+row['id'],request['exact_original_question'] is True
                  and len(payload['exact_context']['rows'])==1
                  and payload['exact_context']['rows'][0]['commitment_id']==row['id'][7:])
        if request['kind']=='new-facet':facet_count+=1
        if result is None:
            rejected+=1
            check('bounded exact literal rejection '+row['id'],error['reason'] in
                  ('declared-intent-not-visible','conflicting-declared-intent')
                  and row['status']=='bounded-literal-intent-rejection')
            continue
        returned+=1
        check('returned branch consistency '+row['id'],error is None and row['status']=='returned-full-portfolio')
        check('returned root365 context '+row['id'],result['automatic_promotions']==0
              and result['current_root_adjudication']=='theory365-commitment-adjudication-v1.json'
              and result['current_source_context_manifest']=='theory365-source-context-manifest-v1.json'
              and result['literature_candidates']['native_checker_calls']==0)
        boundary=result['continuation_authority_boundary']
        check('actual finite3 boundary '+row['id'],boundary['native_rules']==423 and boundary['native_interfaces']==435
              and boundary['new_native_rules']==3 and boundary['finite_arithmetic_only'] is True
              and boundary['native_input_inferred'] is False and boundary['analytic_proofs_executed'] is False
              and boundary['written_recipes_are_native_ports'] is False and boundary['automatic_promotions']==0)
        literal=result['reviewed_literal_arithmetic_ports']
        check('literal operands not inferred '+row['id'],literal['input_inferred_from_question'] is False
              and literal['SourceCard_cast'] is False and literal['inherited_manual_bindings_unchanged'] is True
              and literal['inherited_manual_registry']=='theory361-v1' and len(literal['ports'])==3)
        if ports is None:ports=literal['ports']
        check('stable source arithmetic declarations '+row['id'],literal['ports']==ports)
        external=result['reviewed_external_source_candidates']
        check('advisory external cards '+row['id'],external['indexed_records']==11
              and external['native_input_inferred'] is False and external['automatic_promotions']==0)
        if request['kind']=='external-source':
            check('actual external card address '+row['id'],len(external['portfolio'])==request['expected_external_cards'])
        if request['kind']=='parent':
            check('actual exact returned parent context '+row['id'],len(result['retained_question_context']['rows'])==1
                  and result['retained_question_context']['rows'][0]['commitment_id']==row['id'][7:])
    check('all63parents/30facets consumed',parent_count==63 and facet_count==30)
    check('actual Source totals',returned==source['full_source_portfolios'] and rejected==source['bounded_literal_rejections'])
    stats=source['verification_statistics']
    check('actual full initial pin hashing',type(stats['initial_sha_reads']) is int and stats['initial_sha_reads']>0)
    check('actual verified metadata batches',stats['metadata_batches']>0)
    check('actual11 completed CLI recipes',cli['status']=='PASS' and cli['actual_documented_recipes']==11
          and len(cli['rows'])==11 and cli['substituted_dispatch'] is False and cli['automatic_promotions']==0)
    verify_ref(cli['entrypoint']); verify_ref(cli['configuration'])
    native_count=0
    for row in cli['rows']:
        verify_ref(row['raw']); payload=read(row['raw']['path']); args=payload['arguments']
        check('actual CLI call '+str(args),args==row['arguments'] and payload['exit_code']==0 and row['exit_code']==0)
        value=json.loads(payload['stdout']);check('actual CLI zero promotions '+str(args),value['automatic_promotions']==0)
        if args[0]!='mechanisms':check('actual CLI365 dispatch '+str(args),value['backend']=='theory365_live_search_current')
        if args[0]=='coordinates':
            matches=value['result']['matches']
            check('actual requested coordinate match',len(matches)==1 and matches[0]['declaration']['id']==args[args.index('--id')+1])
        if args[0]=='grammar':
            matches=value['result']['matches']; declaration=matches[0]['declaration']
            check('actual requested grammar match',len(matches)==1 and declaration['output_sort']==args[args.index('--output-sort')+1]
                  and declaration['executor']=='theory365_services:variational_arguments')
        if args[0]=='interfaces':
            match=value['result']
            check('actual sampling interface match',match['matched_interfaces']==['marked-gem-map-metric-arithmetic']
                  and match['output_sort']=='MarkedGEMMapMetricArithmetic365' and match['checker_calls']==0 and not match['holes'])
        if args[0]=='query' and args[1] in ('1210.3921','2502.10483'):
            portfolio=value['result']['reviewed_external_source_candidates']['portfolio']
            check('actual explicit external paper portfolio '+args[1],len(portfolio)==1 and portfolio[0]['paper_id']==args[1]
                  and portfolio[0]['input_sort']=='SourceCard' and portfolio[0]['executable'] is False)
        if args[0]=='native':
            native_count+=1; result=value['result']['result']
            check('actual CLI native result '+str(args),result['status']=='constructed' and result['checker_calls']==1)
            arithmetic=result['result']['analysis']['result']
            expected=read(args[args.index('--given')+1])[0]['value']['expected_goal']
            check('actual CLI complete independent arithmetic '+str(args),arithmetic['arithmetic']==expected)
            check('actual CLI finite-only result '+str(args),arithmetic['analytic_proofs_executed'] is False
                  and arithmetic['original_poly_cast'] is False and arithmetic['automatic_promotions']==0)
    check('actual three CLI native executions',native_count==3)
    qualification=read('theory365-operator-examples-qualification-v1.json')
    check('preserved genuine live goal rejection',read(qualification['preserved_failed_cli']['path'])['exit_code']!=0)
    verify_ref(qualification['preserved_failed_cli'])
    for pair in qualification['examples']:
        verify_ref(pair['direct_engine_goal']); verify_ref(pair['live_cli_goal'])
        direct=read(pair['direct_engine_goal']['path']); live=read(pair['live_cli_goal']['path'])
        check('only accepted status schema repaired '+pair['port'],direct['accepted_statuses']==['constructed']
              and live['accepted_statuses']==['constructed','obstructed']
              and {k:v for k,v in direct.items() if k!='accepted_statuses'}=={k:v for k,v in live.items() if k!='accepted_statuses'})
    for key in ['backend_unchanged','services_unchanged','runtime_dependencies_unchanged','search_dependencies_unchanged']:
        verify_ref(qualification[key])
    v2=read('theory365-search-current-v2.json'); v3=read('theory365-search-current-v3.json')
    check('v3 backend/data/runtime/arithmetic unchanged',all(v2[k]==v3[k] for k in ['backend','data','runtime_revision','explicit_literal_arithmetic_ports']))
    check('successful prefix no replay',cli['successful_prefix_replayed'] is False and cli['actual_recipe_calls']==12)
    current=read('search-current.json')
    metadata_consistent=current['runtime_revision']['new_native_rules']==3
    output=dict(schema='Theory365IndependentCompletedRootRuntimeReview-v1',automatic_promotions=0,
        status='ROOT_SOURCE_AND_CLI_OUTPUTS_VERIFIED' if metadata_consistent else 'ROOT_SOURCE_AND_CLI_OUTPUTS_VERIFIED; CONFIG_METADATA_CORRECTION_PENDING',
        checks=len(checks),Source_backend_instances=0,reviewer_native_engine_instances=0,
        root_source_receipt=ref(SOURCE),root_cli_receipt=ref(CLI),root_source_requests=205,
        exact_original_parents=63,new_facets=30,returned_portfolios=returned,bounded_literal_rejections=rejected,
        actual_cli_recipes=11,actual_cli_native_executions=3,actual_initial_sha_reads=stats['initial_sha_reads'],
        current_configuration=ref('search-current.json'),configuration_metadata_consistent=metadata_consistent,operator_qualification=ref('theory365-operator-examples-qualification-v1.json'),preserved_v1_rule_count_mismatch=True,preserved_cli_goal_shape_failure=True,
        reviewed_query_arithmetic_ports=ports,global_mutations=0,
        limits=['The reviewer inspected every completed actual root output and exact output SHA, not rerun205queries.',
                'Source/CLI execution is root evidence; reviewer installed21memory controls are a separate receipt.',
                'No native analytic map, probability sampler, entropy theorem or original-poly construction is claimed.'])
    with(HERE/'completed-root-runtime-review-v1.json').open('x')as f:f.write(json.dumps(output,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=output['status'],checks=len(checks),source_queries=205,CLI_recipes=11)))
    return 0


if __name__=='__main__':raise SystemExit(main())
