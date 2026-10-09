"""Inspect completed real root Source/CLI outputs; no fresh Source execution."""
from hashlib import sha256
import gzip
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[5]
HERE=Path(__file__).resolve().parent
SOURCE='campaign-code/theory365/postchange/receipt.json'
CLI='campaign-code/theory365/root/cli/receipt-v1.json'
checks=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(name)
def read(path):return json.loads((ROOT/path).read_bytes())
def ref(path):
    raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def verify_ref(row):check('actual output digest '+row['path'],ref(row['path'])['sha256']==row['sha256'])


def main():
    missing=[p for p in (SOURCE,) if not(ROOT/p).is_file()]
    if missing:
        print(json.dumps(dict(status='PENDING completed root receipts',missing=missing,Source_backend_instances=0)))
        return 2
    source=read(SOURCE)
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
    v1=read('theory365-search-current-v1.json'); v2=read('theory365-search-current-v2.json')
    activation=read('theory365-search-activation-v2.json')
    changes=[]
    def differences(a,b,path=''):
        if type(a) is dict and type(b) is dict:
            for k in a.keys()|b.keys():
                if k not in a or k not in b: changes.append(path+'/'+k)
                else: differences(a[k],b[k],path+'/'+k)
        elif a!=b: changes.append(path)
    differences(v1,v2)
    check('exact bounded v2 descriptive changes',set(changes)=={'/documentation_revision','/manual','/runtime_revision/new_native_rules','/status'})
    check('v1 count retained and v2 corrected',v1['runtime_revision']['new_native_rules']==0 and v2['runtime_revision']['new_native_rules']==3)
    check('v1/v2 semantic data unchanged',v1['backend']==v2['backend']=='theory365_live_search_current' and v1['data']==v2['data'])
    check('v1/v2 immutable runtime digest unchanged',v1['runtime_revision']['sha256']==v2['runtime_revision']['sha256'])
    check('v2 current routing', (ROOT/'search-current.json').read_bytes()==(ROOT/'theory365-search-current-v2.json').read_bytes())
    check('v2 current manual', (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory365-search-manual-v2.md').read_bytes())
    for key in ['configuration','manual','parent','actual_v1_source_watch','native_control','unchanged_backend','unchanged_dependency','unchanged_service']:
        verify_ref(activation[key])
    verify_ref(freeze['configuration'])
    check('watch exact frozenv1 configuration',freeze['configuration']['path']=='theory365-search-current-v1.json')
    check('no producer or Source replay from metadata fix',activation['new_producer_change'] is False and activation['source_replays']==0)
    output=dict(schema='Theory365IndependentActualSourceAndMetadataReview-v1',status='ACCEPTED_ACTUAL205_SOURCE_WATCH_AND_BOUNDED_V2_METADATA_QUALIFICATION',automatic_promotions=0,checks=len(checks),root_source_receipt=ref(SOURCE),root_activation_v2=ref('theory365-search-activation-v2.json'),actual_source_queries=205,original_parents=parent_count,new_facets=facet_count,returned=returned,bounded_rejections=rejected,initial_sha_reads=stats['initial_sha_reads'],metadata_batches=stats['metadata_batches'],configuration_v1_mismatch_preserved=True,configuration_v2_count_corrected=True,semantic_data_and_code_unchanged=True,Source_backend_instances=0,reviewer_native_engine_instances=0,global_mutations=0,pending=['Completed actual11CLI receipt inspection.'],nonclaims=['The reviewer read all205actual saved branches; did not initialize Source or replay queries.','Configurationv1 had an inaccurate descriptive zero count; this acceptance retains that failure rather than claiming cleanv1metadata.'])
    with(HERE/'actual-source-and-metadata-review-v1.json').open('x')as f:f.write(json.dumps(output,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=output['status'],checks=len(checks),actual_queries=205)))
    return 0

if __name__=='__main__':raise SystemExit(main())
