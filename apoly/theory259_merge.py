"""Append the main-admitted third source-role tranche, never theorem promotions."""
from collections import Counter,defaultdict
import gzip,json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_merge import normalize,review_complete
from theory258_merge import read_rows
from theory259_bulk_selection import selected,MANIFEST

OLD='adjudication/theory258/operational-records-v1.jsonl.gz'
NEW='adjudication/theory259/operational-records-v1.jsonl.gz'
INPUTS='theory259-reviewed-inputs.json'

def build():
    cfg=json.loads((ROOT/INPUTS).read_text())
    if cfg.get('main_source_review_complete') is not True:raise ValueError('main adjudication required')
    for p in ('main_review','strict_native_memory_audit'):
        spec=cfg[p]
        if file_sha(ROOT/spec['path'])!=spec['sha256']:raise ValueError('review/audit changed')
    audit=json.loads((ROOT/cfg['strict_native_memory_audit']['path']).read_text())
    if audit['selected']!=2177 or not all(audit.get(k) is True for k in ('all_selected_payloads_preserved','all_native_operand_contexts_preserved','strict_emitter_used_from_outset','all_source_pins_unchanged')):raise ValueError('strict native predicate not met')
    manifest=json.loads((ROOT/MANIFEST).read_text())
    if file_sha(ROOT/OLD)!=manifest['exclusion_pins'][OLD]:raise ValueError('old registry changed')
    sample=selected();byid={x['record_id']:x for x in sample};decisions=defaultdict(list)
    for spec in cfg['inputs']:
        if file_sha(ROOT/spec['path'])!=spec['sha256'] or file_sha(ROOT/spec['main_review_argument'])!=spec['argument_sha256']:raise ValueError('changed input/argument')
        seen=set()
        for row in read_rows(spec['path']):
            row=dict(row);rid=row['record_id']
            if rid in seen or rid not in byid:raise ValueError('duplicate/outside selection '+rid)
            seen.add(rid)
            if row.get('disposition')=='reviewed-role-rejection-address-identity-corrected':
                c=row['retained_claim']
                if row.get('record_role_verified') is not False or c['receipt_identity_compatible'] is not False or c['addressed_work']==c['actual_receipt_work']:raise ValueError('invalid address correction')
                row.update(detailed_disposition=row['disposition'],disposition='reviewed-role-rejection')
            if row.get('automatic_promotions')!=0 or row.get('mathematical_claim_verified') is not False or not review_complete(row,spec['path']):raise ValueError('unadmitted authority/role '+rid)
            if row.get('payload_sha256')!=byid[rid]['payload_sha256']:raise ValueError('payload mismatch '+rid)
            decisions[rid].append({'path':spec['path'],'sha256':spec['sha256'],'row':row})
    if set(decisions)!=set(byid):raise ValueError('incomplete role coverage '+str(set(byid)-set(decisions)))
    fresh=[]
    for row in sample:
        r=normalize(row,decisions[row['record_id']]);r.update(campaign='Theory259',reviewed_by='Theory259 main integrator after source-family applicability and individual exceptions')
        fresh.append(r)
    old=read_rows(OLD)
    if len(old)!=55974 or len(fresh)!=27987 or {r['id'] for r in old}&{r['id'] for r in fresh}:raise ValueError('tranche overlap/count')
    union=old+fresh
    if len({r['id'] for r in union})!=83961:raise ValueError('union uniqueness')
    encode=lambda rows:gzip.compress((''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in rows)).encode(),mtime=0)
    path='adjudication/theory259/new-reviewed-records-v1.jsonl.gz';install(path,encode(fresh));install(NEW,encode(union))
    pin=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    receipt={'schema':'Theory259ReviewCoverage-v1','new_selected':27987,'new_reviewed':len(fresh),'new_incomplete':0,
      'old_preserved':len(old),'combined_reviewed':len(union),'historical_denominator':279845,'historical_remaining':195884,
      'new_by_collection':dict(Counter(r['collection'] for r in fresh)),
      'new_native_mathematical_checks':0,'disjoint':True,'old_registry':pin(OLD),'new_registry':pin(path),'combined_registry':pin(NEW),
      'main_inputs':pin(INPUTS),'selection_manifest':pin(MANIFEST),'automatic_promotions':0,
      'scope':'complete selected source-role coverage, not 27987 re-proved mathematical claims or executable ports'}
    install('adjudication/theory259/coverage-v1.json',json_data(receipt));print({k:receipt[k] for k in ('new_reviewed','combined_reviewed','historical_remaining')})

if __name__=='__main__':build()
