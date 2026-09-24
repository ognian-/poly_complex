"""Main-reviewed disjoint records extend, but do not rewrite, the old registry."""
from collections import Counter,defaultdict
from copy import deepcopy
import argparse,gzip,json
from theory257_adjudication import ROOT,file_sha,digest,install,json_data
from theory257_merge import normalize,review_complete
from theory258_bulk_selection import selected,MANIFEST

OLD='adjudication/theory257/operational-records-v1.jsonl.gz'
NEW='adjudication/theory258/operational-records-v1.jsonl.gz'
INPUTS='theory258-reviewed-inputs.json'


def read_rows(path):
    data=(ROOT/path).read_bytes()
    if path.endswith('.gz'):data=gzip.decompress(data)
    if path.endswith('.json') or path.endswith('.json.gz'):
        obj=json.loads(data);return obj['records']
    return [json.loads(s) for s in data.splitlines()]


def build():
    config=json.loads((ROOT/INPUTS).read_text())
    if config.get('main_source_review_complete') is not True:raise ValueError('main source review required')
    audit=config['strict_native_memory_audit']
    if file_sha(ROOT/audit['path'])!=audit['sha256']:raise ValueError('strict native audit changed')
    strict=json.loads((ROOT/audit['path']).read_text())
    if strict['selected']!=2104 or not strict['all_payloads_and_loop_operands_identical']:
        raise ValueError('native memory not independently closed under strict interpretation')
    sample=selected();byid={r['record_id']:r for r in sample};decisions=defaultdict(list)
    for spec in config['inputs']:
        path=spec['path']
        if not spec.get('main_review_argument') or file_sha(ROOT/path)!=spec['sha256']:
            raise ValueError('unreviewed or changed input packet')
        if file_sha(ROOT/spec['main_review_argument'])!=spec['argument_sha256']:
            raise ValueError('main review argument changed')
        seen=set()
        for row in read_rows(path):
            if row.get('disposition')=='reviewed-role-rejection-address-identity-corrected':
                c=row['retained_claim']
                if (row.get('record_role_verified') is not False or row.get('mathematical_claim_verified') is not False
                    or c['addressed_work']==c['actual_receipt_work'] or c['receipt_identity_compatible'] is not False):
                    raise ValueError('invalid reviewed address-correction subtype')
                # Normalize the reviewed subtype for the legacy merge contract;
                # the exact original correction remains in its pinned packet.
                row={**row,'detailed_disposition':row['disposition'],'disposition':'reviewed-role-rejection'}
            rid=row['record_id']
            if rid in seen or rid not in byid:raise ValueError('duplicate/outside sample ID: '+rid)
            seen.add(rid)
            if row.get('automatic_promotions')!=0 or row.get('mathematical_claim_verified') is not False:
                raise ValueError('bulk source-role packet cannot confer mathematical proof authority')
            if not review_complete(row,path):raise ValueError('unresolved review: '+rid)
            if row.get('payload_sha256',byid[rid]['payload_sha256'])!=byid[rid]['payload_sha256']:
                raise ValueError('wrong exact payload: '+rid)
            decisions[rid].append({'path':path,'sha256':spec['sha256'],'row':row})
    missing=sorted(set(byid)-decisions.keys())
    if missing:raise ValueError('unreviewed selected records: '+str(missing[:30])+' count='+str(len(missing)))
    new=[]
    for row in sample:
        result=normalize(row,decisions[row['record_id']])
        result['reviewed_by']='Theory258 main integrator after source-family and exact applicability review'
        result['campaign']='Theory258';new.append(result)
    old=read_rows(OLD)
    if {r['id'] for r in old}&{r['id'] for r in new}:raise ValueError('review tranches overlap')
    union=old+new
    if len(union)!=len({r['id'] for r in union}) or len(new)!=27987:raise ValueError('coverage mismatch')
    newpath='adjudication/theory258/new-reviewed-records-v1.jsonl.gz'
    encode=lambda rows:gzip.compress((''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in rows)).encode(),mtime=0)
    install(newpath,encode(new));install(NEW,encode(union))
    receipt={'schema':'Theory258ReviewCoverage-v1','new_selected':len(sample),'new_reviewed':len(new),
        'new_incomplete':0,'new_by_collection':dict(Counter(r['collection'] for r in new)),
        'new_native_mathematical_checks':sum(r['mathematical_claim_verified'] for r in new),
        'old_preserved':len(old),'combined_reviewed':len(union),'disjoint':True,
        'old_registry':{'path':OLD,'sha256':file_sha(ROOT/OLD)},
        'new_registry':{'path':newpath,'sha256':file_sha(ROOT/newpath)},
        'combined_registry':{'path':NEW,'sha256':file_sha(ROOT/NEW)},
        'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'main_input_manifest_sha256':file_sha(ROOT/INPUTS),
        'constructor_results_separate_from_bulk_record_counts':True,'automatic_promotions':0}
    install('adjudication/theory258/coverage-v1.json',json_data(receipt));print(json.dumps(receipt,indent=2))

if __name__=='__main__':build()
