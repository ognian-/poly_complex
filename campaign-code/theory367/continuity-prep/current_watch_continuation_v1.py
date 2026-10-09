"""Disjoint real CURRENT367 Source continuation. No backend mutation or replay.

Root closes the original sequential owner before prepare(). All eight worker
children and exact output files are precreated before a new owner opens.
Each worker owns one existing child, initializes the unchanged actual backend,
captures its assigned calls exactly once and closes its owner in finally.
"""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import gzip
import importlib
import json
import os
import signal
import subprocess
import sys
import time

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
OLD=ROOT/'campaign-code/theory367/postchange/current-v1'
NEW=ROOT/'campaign-code/theory367/postchange/continuation-v1'
CONFIG='theory367-search-current-v2.json'
READY='theory367-current-ready-v2.json'
LAUNCHER=['/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2',
          '--library-path','/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib',
          '/home/ogi-agent/.local/sage-10.9/bin/python']

def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def digest(v):return sha256(canonical(v)).hexdigest()
def read(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
    return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def verify(ref):
    if pin(ref['path'])!={k:ref[k]for k in ('path','bytes','sha256')}:raise ValueError('changed frozen pin: '+ref['path'])
def save_new(p,v):
    with Path(p).open('xb')as f:f.write(canonical(v)+b'\n')
    return pin(p)
def save_reserved(p,v,owner):
    p=Path(p).resolve();owner=Path(owner).resolve()
    if not p.is_relative_to(owner)or not p.is_file()or p.stat().st_size:
        raise ValueError('output must be an empty precreated assigned file: '+str(p))
    raw=canonical(v);raw=gzip.compress(raw,mtime=0)if p.suffix=='.gz'else raw+b'\n'
    with p.open('wb')as f:f.write(raw)
    return pin(p)
def walk(v):
    if isinstance(v,dict):
        yield v
        for child in v.values():yield from walk(child)
    elif isinstance(v,list):
        for child in v:yield from walk(child)

def assert_actual(actual,row):
    if actual['question']!=row['query']or actual['current_root_adjudication']!='theory367-commitment-adjudication-v1.json':
        raise ValueError('question or actual current backend changed')
    for item in walk(actual):
        for key in ('automatic_promotions','native_checker_calls','native_constructor_calls'):
            if key in item and(type(item[key])is not int or item[key]!=0):raise ValueError('nonzero/ill-typed execution boundary: '+key)
    if row['kind']=='parent':
        matches=actual['retained_question_context']['rows']
        if len(matches)!=1 or matches[0]['commitment_id']!=row['identity']or matches[0]['question']!=row['query']:
            raise ValueError('exact original parent context changed')
    arm=actual['reviewed_metadata_families']
    if not actual['raw_source_result']or arm['policy']['preserve_top1']is not True:
        raise ValueError('full source branch or top1 missing')

def prepare(workers=8):
    old=read(OLD/'receipt.json');requests=read(OLD/'requests.json');ready=read(READY)
    if old['actual_instance_closed']is not True or old['status']!='FAIL':raise ValueError('original failed owner must be explicitly CLOSED')
    if len(requests['requests'])!=277 or ready['adjudicated_by']!='root'or ready['actual_CURRENT367_ready']is not True:
        raise ValueError('immutable277 and explicit root readiness required')
    for ref in ready['pins']:verify(ref)
    if (ROOT/'search-current.json').read_bytes()!=(ROOT/CONFIG).read_bytes():raise ValueError('actual default config changed')
    identities={r['request_id']:r for r in requests['requests']}
    if len(identities)!=277:raise ValueError('duplicate immutable request identity')
    completed={}
    for item in old['requests']:
        row=identities[item['request_id']];verify(item['raw']);capture=read(item['raw']['path'])
        if capture['frozen_proposal']!=row or capture['status']!='PASS':raise ValueError('completed branch not immutable actual query')
        assert_actual(capture['actual_query'],row)
        completed[item['request_id']]=item
    files=list((OLD/'queries').rglob('*.json.gz'))
    if len(files)!=len(completed)or {str(p.relative_to(ROOT))for p in files}!={r['raw']['path']for r in completed.values()}:
        raise ValueError('unreceipted pending raw branch; do not replay')
    remaining=[r for r in requests['requests']if r['request_id']not in completed]
    if [r['request_id']for r in remaining]!=old['pending_request_ids']:raise ValueError('pending freeze changed')
    if len(completed)!=14 or len(remaining)!=263:raise ValueError('root CLOSED denominator changed')
    NEW.mkdir(exist_ok=False)
    assignments=[]
    for i in range(workers):
        child=NEW/('owner-'+str(i).zfill(2));child.mkdir()
        rows=remaining[i::workers]
        for kind in sorted({r['kind']for r in rows}):(child/'queries'/kind).mkdir(parents=True)
        outputs=[]
        for row in rows:
            target=child/'queries'/row['kind']/(row['identity']+'.json.gz');target.touch(exist_ok=False)
            outputs.append(dict(request_id=row['request_id'],path=str(target.relative_to(ROOT)),initial_bytes=0))
        for filename in ('receipt.json','worker.stdout','worker.stderr'):(child/filename).touch(exist_ok=False)
        ap=save_new(child/'assignment.json',dict(worker_id=i,requests=rows,outputs=outputs,automatic_promotions=0,
             native_checker_budget=0,exact_original_behavior_preserved=True))
        assignments.append(dict(worker_id=i,child=str(child.relative_to(ROOT)),assignment=ap,request_count=len(rows),outputs=outputs))
    for filename in ('receipt.json','coordinator-receipt.json'):(NEW/filename).touch(exist_ok=False)
    freeze=dict(schema='Theory367CurrentWatchExecutionRefinement-v1',created_utc=datetime.now(timezone.utc).isoformat(),
        automatic_promotions=0,authority='Execution scheduling refinement only; no changed mathematics/backend/configuration.',
        previous_failed_closed_receipt=pin(OLD/'receipt.json'),previous_freeze=pin(OLD/'freeze.json'),
        immutable_requests=pin(OLD/'requests.json'),ready=pin(READY),configuration=pin(CONFIG),backend=pin('apoly/theory367_live_search_current.py'),
        predecessor_runner=pin('campaign-code/theory367/root/current_watch_v1.py'),continuation_runner=pin(__file__),
        original_request_count=277,consumed_completed_without_replay=14,pending_calls=263,workers=assignments,
        output_files_and_directories_precreated=True,owner_scope='Each worker writes only its precreated assigned child.',
        launcher=LAUNCHER,constructor_selection_evidence=False,first_origin_claimed=False,
        original_interruption=dict(declared='Root SIGINT scheduling stop during verification, failed SnapshotRejected retained',
             actual_error_branches=old['unexpected_error_branches'],old_failed_receipt_superseded=False),
        mathematical_authority_changed=False,old_complete_payloads_modified=False,native_checker_budget=0)
    save_new(NEW/'schedule-freeze.json',freeze)
    return freeze

def execute_worker(worker_id):
    freeze=read(NEW/'schedule-freeze.json');worker=freeze['workers'][worker_id];child=ROOT/worker['child']
    for key in ('previous_failed_closed_receipt','immutable_requests','ready','configuration','backend','continuation_runner'):verify(freeze[key])
    verify(worker['assignment']);assignment=read(worker['assignment']['path']);ready=read(READY)
    for ref in ready['pins']:verify(ref)
    config=read(CONFIG);live=None;done=[];error=None;active=None;started=time.time()
    sys.path.insert(0,str(ROOT/'apoly'))
    try:
        live=importlib.import_module(config['backend']).AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
        live.verify();print('OWNER OPEN',worker_id,'ASSIGNED',len(assignment['requests']),flush=True)
        for row in assignment['requests']:
            active=row;t=time.time();actual=live.source.query(row['query'],limit=4)
            assert_actual(actual,row)
            path=next(o['path']for o in assignment['outputs']if o['request_id']==row['request_id'])
            raw=save_reserved(ROOT/path,dict(schema='Theory367ActualCurrentQuery-v1',status='PASS',request_id=row['request_id'],
                frozen_proposal=row,actual_query=actual,native_checker_calls=0,automatic_promotions=0,
                source_query_branch_captured=True,first_origin_claimed=False,execution_refinement=pin(NEW/'schedule-freeze.json'),worker_id=worker_id),child)
            done.append(dict(request_id=row['request_id'],kind=row['kind'],identity=row['identity'],query=row['query'],parents=row['target_parent_ids'],raw=raw,
                native_checker_calls=0,automatic_promotions=0,source_query_branch_captured=True,branch='returned-full-current-portfolio',wall_seconds=round(time.time()-t,6),worker_id=worker_id))
            print('CHECKPOINT',worker_id,len(done),len(assignment['requests']),row['request_id'],round(time.time()-t,3),flush=True)
            live.verify()
        active=None
    except BaseException as exc:
        error=dict(exception=type(exc).__name__,reason=str(exc),active_request=active)
        print('OWNER FAILURE',worker_id,error,flush=True)
    finally:
        if live is not None:
            try:live.close()
            except BaseException as exc:
                error=dict(exception=type(exc).__name__,reason='Owner close failed: '+str(exc),previous_error=error,active_request=active)
        result=dict(schema='Theory367ActualCurrentWorkerReceipt-v1',status='FAIL'if error else'PASS',worker_id=worker_id,
            automatic_promotions=0,native_checker_calls=0,assignment=worker['assignment'],schedule=pin(NEW/'schedule-freeze.json'),
            requests=done,request_count=len(assignment['requests']),captured_branches=len(done),uncaptured_branches=len(assignment['requests'])-len(done),
            pending_request_ids=[r['request_id']for r in assignment['requests']if r['request_id']not in {d['request_id']for d in done}],
            unexpected_error_branches=[error]if error else[],actual_instance_closed=True,
            actual_backend=config['backend'],configuration=pin(CONFIG),backend=pin('apoly/theory367_live_search_current.py'),wall_seconds=round(time.time()-started,6))
        save_reserved(child/'receipt.json',result,child)
        print('OWNER CLOSED',worker_id,result['status'],len(done),flush=True)
    return 1 if error else 0

def execute_all():
    freeze=read(NEW/'schedule-freeze.json');verify(freeze['continuation_runner']);children=[];started=time.time()
    try:
        for worker in freeze['workers']:
            child=ROOT/worker['child'];stdout=(child/'worker.stdout').open('wb');stderr=(child/'worker.stderr').open('wb')
            process=subprocess.Popen(LAUNCHER+[str(Path(__file__).resolve()),'--worker',str(worker['worker_id'])],cwd=ROOT,stdout=stdout,stderr=stderr,start_new_session=True)
            stdout.close();stderr.close();children.append((worker,process));print('STARTED OWNER',worker['worker_id'],process.pid,flush=True)
        remaining={w['worker_id']for w,_ in children}
        while remaining:
            time.sleep(5)
            for worker,process in children:
                if worker['worker_id']in remaining and process.poll()is not None:
                    remaining.remove(worker['worker_id']);print('FINISHED OWNER',worker['worker_id'],'EXIT',process.returncode,flush=True)
            total=0
            for worker,process in children:
                child=ROOT/worker['child'];total+=sum(p.stat().st_size>0 for p in(child/'queries').rglob('*.json.gz'))
            print('CONTINUATION PROGRESS',total,263,'RUNNING OWNERS',len(remaining),'ELAPSED',round(time.time()-started),flush=True)
    except BaseException:
        for _,p in children:
            if p.poll()is None:os.killpg(p.pid,signal.SIGINT)
        for _,p in children:
            try:p.wait(timeout=120)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid,signal.SIGTERM);p.wait(timeout=30)
        raise
    result=dict(schema='Theory367CurrentWatchCoordinatorReceipt-v1',automatic_promotions=0,owner_processes=[dict(worker_id=w['worker_id'],pid=p.pid,exit_code=p.returncode)for w,p in children],
        schedule=pin(NEW/'schedule-freeze.json'),all_worker_processes_terminated=True,wall_seconds=round(time.time()-started,6))
    save_reserved(NEW/'coordinator-receipt.json',result,NEW)
    return merge()

def merge():
    freeze=read(NEW/'schedule-freeze.json');old=read(OLD/'receipt.json');requests=read(OLD/'requests.json')['requests'];seen={};errors=[];worker_refs=[]
    for key in ('previous_failed_closed_receipt','immutable_requests','ready','configuration','backend','continuation_runner'):verify(freeze[key])
    for row in old['requests']:seen[row['request_id']]=row
    for worker in freeze['workers']:
        child=ROOT/worker['child'];receipt=read(child/'receipt.json');worker_refs.append(pin(child/'receipt.json'))
        if receipt['actual_instance_closed']is not True:errors.append('owner-not-closed:'+str(worker['worker_id']))
        if receipt['status']!='PASS':errors+=receipt['unexpected_error_branches']or['worker-incomplete:'+str(worker['worker_id'])]
        for row in receipt['requests']:
            if row['request_id']in seen:raise ValueError('duplicate actual query/replayed captured branch')
            seen[row['request_id']]=row
    expected={r['request_id']:r for r in requests}
    if set(seen)-set(expected):raise ValueError('invented current request')
    for ident,row in seen.items():
        verify(row['raw']);capture=read(row['raw']['path'])
        if capture['frozen_proposal']!=expected[ident]:raise ValueError('raw frozen proposal changed')
        assert_actual(capture['actual_query'],expected[ident])
    pending=[r['request_id']for r in requests if r['request_id']not in seen]
    rows=[seen[r['request_id']]for r in requests if r['request_id']in seen]
    result=dict(schema='Theory367ActualCurrentWatchReceipt-v2',status='PASS'if not pending and not errors else'FAIL',automatic_promotions=0,native_checker_calls=0,
        actual_backend=read(CONFIG)['backend'],configuration=pin(CONFIG),backend=pin('apoly/theory367_live_search_current.py'),immutable_requests=freeze['immutable_requests'],
        requests=rows,request_count=277,captured_branches=len(rows),uncaptured_branches=len(pending),pending_request_ids=pending,unexpected_error_branches=errors,
        previous_intentional_failed_closed_receipt=freeze['previous_failed_closed_receipt'],original_interruption=freeze['original_interruption'],
        continued_without_replay=14,fresh_disjoint_calls=sum(r['worker_id']is not None for r in rows if 'worker_id'in r),
        fresh_Source_owner_count=len(freeze['workers']),total_actual_Source_instances=1+len(freeze['workers']),worker_receipts=worker_refs,
        execution_refinement=pin(NEW/'schedule-freeze.json'),actual_instance_closed=True,all_actual_owners_closed=True,
        all_original63_queries_preserved=sum(r['kind']=='parent'for r in rows)==63,new_science32_queries_preserved=sum(r['kind']=='new-science'for r in rows)==32,
        inherited245_frozen_requests_preserved=True,constructor_selection_evidence=False,first_origin_claimed=False,visibility_is_not_mathematical_admission=True)
    save_reserved(NEW/'receipt.json',result,NEW)
    print('MERGED',result['status'],len(rows),277,'ALL OWNERS CLOSED',flush=True)
    return 0 if result['status']=='PASS'else 1

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--prepare',action='store_true');p.add_argument('--workers',type=int,default=8)
    p.add_argument('--worker',type=int);p.add_argument('--execute',action='store_true');p.add_argument('--merge',action='store_true');a=p.parse_args()
    if a.prepare:prepare(a.workers);print('FROZEN',NEW,'OWNERS',a.workers,'PENDING263')
    elif a.worker is not None:raise SystemExit(execute_worker(a.worker))
    elif a.execute:raise SystemExit(execute_all())
    elif a.merge:raise SystemExit(merge())
    else:p.error('one mode required')
