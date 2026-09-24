"""Union main-reviewed adjudications; unresolved records never count as complete.

This is a publication utility, not a source of mathematical authority. The
main integrator must review the source arguments and scope of every input lane.
Shared-kernel interpretation, native instance checks and new proofs remain
separate, even where they concern the same record.
"""
from collections import Counter
from copy import deepcopy
import argparse
import gzip
import json
from pathlib import Path
from theory257_adjudication import ROOT,selected,install,json_data,digest,file_sha
from theory257_role_kernels import RoleKernels

def load_rows(path):
    p=ROOT/path
    if p.suffix=='.json':return json.loads(p.read_text())['records']
    return [json.loads(s) for s in p.read_text().splitlines()]

def identifier(row):return row.get('record_id',row.get('id'))

def review_complete(row,path):
    """Recognize explicit lane completion, not a positive mathematical result.

    A completed open-obligation or address-rejection review is admissible.
    Missing completion flags and an unresolved review are not interchangeable.
    The two frozen legacy calibration formats have their own checked contracts.
    """
    if any(row.get(key) is False for key in ('review_complete','semantic_review_complete')):
        return False
    claim=next((row.get(key) for key in
                ('operative_claim','reviewed_claim','retained_claim') if row.get(key)),None)
    evidence=next((row.get(key) for key in
                   ('support_sources','source_refs','source_references','evidence') if row.get(key)),None)
    if not claim or not evidence:
        return False
    if row.get('record_role_verified') is False:
        return (row.get('disposition') in {'rejected-address-binding','reviewed-role-rejection'}
                and row.get('mathematical_claim_verified') is False
                and bool(row.get('retained_debt')))
    if row.get('record_role_verified') is True:
        return True
    if row.get('review_complete') is True or row.get('semantic_review_complete') is True:
        return True
    if path=='theory257-main-calibration.jsonl':
        return (row.get('reviewed_by')=='Theory257 main agent'
                and row.get('disposition')=='manually-adjudicated-meaning-and-scope'
                and bool(row.get('source_ref')))
    if row.get('review_schema')=='theory257-manual-calibration-incidence/v1':
        binding=row.get('native_binding_check',{})
        return (binding.get('source_sha256_matched') is True
                and binding.get('exact_payload_at_locator_matched') is True
                and bool(row.get('operative_claim'))
                and bool(row.get('review_authority')))
    return False

def normalize(source,decisions):
    # Prefer individual interpretation for wording, retaining all shared-kernel
    # checks as alternate evidence; deeper verification is not lost to priority.
    if not decisions or any(not review_complete(d['row'],d['path']) for d in decisions):
        raise ValueError('cannot normalize an incomplete source review')
    chosen=decisions[-1];r=chosen['row'];rid=source['record_id']
    refs=[]
    for d in decisions:
        v=d['row'];refs.append({'path':d['path'],'sha256':d['sha256'],'record_id':rid})
        refs.extend(v.get('support_sources',v.get('source_refs',v.get('source_references',v.get('evidence',[])))))
    ref={k:source['source_address'][k] for k in ['path','sha256']}
    ref.update(source['source_locator']);ref['record_id']=rid
    claim=r.get('operative_claim',r.get('reviewed_claim',r.get('retained_claim',r.get('reason',''))))
    if not isinstance(claim,str):claim=json.dumps(claim,sort_keys=True)
    if not claim:raise ValueError('missing interpreted claim '+rid)
    role=r.get('relation_role',r.get('role',r.get('mechanism_family',r.get('kernel_id','source-interpreted-'+source['collection']))))
    kinds=set(r.get('relation_kinds',[]));kinds.add(role)
    for d in decisions:
        v=d['row'];kinds.add(v.get('kernel_id',v.get('mechanism_family',role)))
    math=[d for d in decisions if d['row'].get('mathematical_claim_verified') is True]
    # Keep complete arguments in their pinned lane packets, not duplicated in
    # every runtime record. These references preserve every alternate route.
    alternatives=[{'path':d['path'],'sha256':d['sha256'],'record_id':rid,
                   'kernel_id':d['row'].get('kernel_id',d['row'].get('mechanism_family','individual-calibration')),
                   'mathematical_claim_verified':d['row'].get('mathematical_claim_verified') is True}
                  for d in decisions]
    refs=list({digest(ref):ref for ref in refs}.values())
    return {'id':rid,'record_id':rid,'collection':source['collection'],'stratum':source['stratum'],
      'source_ref':ref,'payload_sha256':source['payload_sha256'],
      'relation_role':role,'relation_kinds':sorted(kinds),
      'disposition':r.get('disposition',r.get('decision','source-meaning-reviewed')),
      'operative_claim':claim,'authority':'main-adjudicated interpretation; underlying mathematical authority explicitly scoped',
      'reviewed_by':'Theory257 main integrator after source-family and per-record applicability review',
      'evidence':refs,'alternative_adjudications':alternatives,
      'mathematical_claim_verified':bool(math),
      'mathematical_verification_scope':[{'path':d['path'],'kernel':d['row'].get('kernel_id'),
          'claim':d['row'].get('retained_claim'),'scope':d['row'].get('mathematical_claim_scope','bounded named instance only')} for d in math],
      'retained_debt':[d['row'].get('retained_debt',d['row'].get('remaining_native_input',d['row'].get('guard_debts',[]))) for d in decisions],
      'semantic_review_complete':True,'automatic_promotions':0,'executable':False}

def collect(extra_paths=()):
    rows=selected();byid={r['record_id']:r for r in rows};all_decisions={}
    kernels=RoleKernels(rows)
    role_rows=[]
    for r in rows:
        v=kernels.adjudicate(r)
        if review_complete(v,'adjudication/theory257/role-review-final-v1.json.gz'):role_rows.append(v)
    code='apoly/theory257_role_kernels.py'
    role_packet={'schema':'Theory257RoleReviewFinal-v1','records':role_rows,
       'source_pins':kernels.sources.pins,'code_sha256':file_sha(ROOT/code),
       'source_snapshots_unchanged':all(kernels.sources.verify_unchanged().values()),
       'mathematical_claim_verified':False,'automatic_promotions':0}
    assert role_packet['source_snapshots_unchanged']
    streams=[('adjudication/theory257/role-review-final-v1.json.gz',role_rows,digest(role_packet))]
    paths=['adjudication/theory257/native-incidence-review-v2.json',*extra_paths]
    if (ROOT/'theory257-observer-frame-v2.jsonl').exists():paths.append('theory257-observer-frame-v2.jsonl')
    paths+=['theory257-main-calibration.jsonl','theory257-calibration-incidence.jsonl','theory257-calibration-observers.jsonl']
    for path in paths:streams.append((path,load_rows(path),file_sha(ROOT/path)))
    for path,records,sha in streams:
        for r in records:
            rid=identifier(r)
            if rid not in byid:raise ValueError('outside frozen sample '+str(rid))
            if r.get('payload_sha256')!=byid[rid]['payload_sha256']:raise ValueError('payload disagreement '+rid)
            if r.get('automatic_promotions')!=0:raise ValueError('promotion flag '+rid)
            if not review_complete(r,path):continue
            all_decisions.setdefault(rid,[]).append({'path':path,'sha256':sha,'row':r})
    missing=[r for r in rows if r['record_id'] not in all_decisions]
    return rows,all_decisions,missing,role_packet

def run(extra_paths,write=False):
    rows,decisions,missing,role_packet=collect(extra_paths)
    counts=Counter(r['collection'] for r in rows if r['record_id'] in decisions)
    print(json.dumps({'covered':len(decisions),'selected':len(rows),'by_collection':counts,
                      'unresolved':len(missing),'unresolved_by_collection':Counter(r['collection'] for r in missing)},indent=2))
    if not write:return
    if missing:raise ValueError('cannot publish completed tranche with unresolved source meanings')
    rolepath='adjudication/theory257/role-review-final-v1.json.gz'
    install(rolepath,gzip.compress(json_data(role_packet),mtime=0))
    rolesha=file_sha(ROOT/rolepath)
    for ds in decisions.values():
        for d in ds:
            if d['path']==rolepath:d['sha256']=rolesha
    out=[normalize(r,decisions[r['record_id']]) for r in rows]
    raw=''.join(json.dumps(r,sort_keys=True)+'\n' for r in out).encode()
    path='adjudication/theory257/operational-records-v1.jsonl.gz'
    install(path,gzip.compress(raw,mtime=0))
    summary={'schema':'Theory257AdjudicationCoverage-v1','selected':len(rows),'semantic_dispositions':len(out),
      'by_collection':dict(counts),'unresolved':0,'registry':path,'registry_sha256':file_sha(ROOT/path),
      'native_instance_verified_records':sum(r['mathematical_claim_verified'] for r in out),
      'source_role_only_or_source_scoped_records':sum(not r['mathematical_claim_verified'] for r in out),
      'kernel_ids':dict(Counter(k for r in out for k in {d['kernel_id'] for d in r['alternative_adjudications']})),
      'automatic_promotions':0,'not_claimed':'27987 independent proofs or native constructors'}
    install('adjudication/theory257/adjudication-coverage-v1.json',json_data(summary))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',action='append',default=[]);p.add_argument('--write',action='store_true');a=p.parse_args();run(a.input,a.write)
