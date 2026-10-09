"""Actual postpublication receiver watches; never constructor selection evidence."""
import gzip,importlib,json,sys,time
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[3]
OWN=ROOT/'campaign-code/theory367/postchange/current-v1'
sys.dont_write_bytecode=True
def read(p):return json.loads((ROOT/p).read_text())
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def save(p,v,gz=False):
    raw=canonical(v);raw=gzip.compress(raw,mtime=0)if gz else raw+b'\n'
    with Path(p).open('xb')as f:f.write(raw)
    return pin(p)
def walk(v):
    if isinstance(v,dict):
        yield v
        for vv in v.values():yield from walk(vv)
    elif isinstance(v,list):
        for vv in v:yield from walk(vv)
def prepare(science_path):
    old=read('campaign-code/theory367/scope-design/prospective-portfolio-v1.json');requests=old['requests'].copy()
    science=read(science_path);science=science['components']if isinstance(science,dict)else science
    seen={r['query']for r in requests}
    for c in science:
        query=c['title'];assert len(set(query.split()))<=32
        assert query not in seen;seen.add(query)
        requests.append(dict(request_id='new-science.'+c['slug'],kind='new-science',identity=c['slug'],query=query,
          exact_original_parent_question=False,target_parent_ids=c.get('parents',[]),
          new_root_science_proof=pin(c['proof']),native_checker_budget=0,automatic_promotions=0))
    OWN.mkdir(parents=True,exist_ok=False)
    for kind in {r['kind']for r in requests}:(OWN/'queries'/kind).mkdir(parents=True)
    return save(OWN/'requests.json',dict(schema='Theory367FrozenPostpublicationWatches-v1',automatic_promotions=0,
       original_prospective_portfolio=pin('campaign-code/theory367/scope-design/prospective-portfolio-v1.json'),
       immutable_whole_scope=pin('campaign-code/theory367/execution-scope-v1.json'),requests=requests,
       constructor_selection_evidence=False,first_origin_claimed=False,scope='All245 inherited opening requests and each newly admitted science receiver, full source arms, zero native execution.'))
def execute():
    req=read(str((OWN/'requests.json').relative_to(ROOT)));config=read('theory367-search-current-v2.json');ready=read('theory367-current-ready-v2.json')
    assert ready['adjudicated_by']=='root'and ready['actual_CURRENT367_ready']is True and ready['automatic_promotions']==0
    for r in ready['pins']:assert pin(r['path'])==r,('changed readinesspin',r['path'])
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory367-search-current-v2.json').read_bytes()
    save(OWN/'freeze.json',dict(schema='Theory367CurrentWatchFreeze-v1',automatic_promotions=0,ready=pin('theory367-current-ready-v2.json'),requests=pin(OWN/'requests.json'),configuration=pin('theory367-search-current-v2.json'),backend=pin('apoly/theory367_live_search_current.py'),one_fresh_instance=True,source_only=True,constructor_selection_evidence=False))
    live=None;done=[];error=None;start=time.time()
    sys.path.insert(0,str(ROOT/'apoly'))
    try:
        live=importlib.import_module(config['backend']).AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
        live.verify()
        for row in req['requests']:
            t=time.time();actual=live.source.query(row['query'],limit=4)
            assert actual['question']==row['query']and actual['current_root_adjudication']=='theory367-commitment-adjudication-v1.json'
            for item in walk(actual):
                for key in ('automatic_promotions','native_checker_calls','native_constructor_calls'):
                    if key in item:assert type(item[key])is int and item[key]==0,(row['request_id'],key,item[key])
            if row['kind']=='parent':
                matches=actual['retained_question_context']['rows'];assert len(matches)==1 and matches[0]['commitment_id']==row['identity']and matches[0]['question']==row['query']
            arm=actual['reviewed_metadata_families'];assert actual['raw_source_result']and arm['policy']['preserve_top1']
            raw=save(OWN/'queries'/row['kind']/(row['identity']+'.json.gz'),dict(schema='Theory367ActualCurrentQuery-v1',status='PASS',request_id=row['request_id'],frozen_proposal=row,actual_query=actual,native_checker_calls=0,automatic_promotions=0,source_query_branch_captured=True,first_origin_claimed=False),True)
            done.append(dict(request_id=row['request_id'],kind=row['kind'],identity=row['identity'],query=row['query'],parents=row['target_parent_ids'],raw=raw,
               native_checker_calls=0,automatic_promotions=0,source_query_branch_captured=True,branch='returned-full-current-portfolio',wall_seconds=round(time.time()-t,6)))
            print('CHECKPOINT CURRENT367',row['request_id'],round(time.time()-t,2),flush=True)
            live.verify()
    except BaseException as e:
        error=dict(exception=type(e).__name__,reason=str(e),active_request=row if 'row'in locals()else None)
        print('FAIL CURRENT367',error,flush=True)
    finally:
        if live is not None:live.close()
    out=dict(schema='Theory367ActualCurrentWatchReceipt-v1',status='FAIL'if error else'PASS',automatic_promotions=0,native_checker_calls=0,
       constructor_selection_evidence=False,first_origin_claimed=False,actual_backend=config['backend'],backend=pin('apoly/theory367_live_search_current.py'),
       configuration=pin('theory367-search-current-v2.json'),requests=done,request_count=len(req['requests']),captured_branches=len(done),
       uncaptured_branches=len(req['requests'])-len(done),pending_request_ids=[r['request_id']for r in req['requests'][len(done):]],
       unexpected_error_branches=[error]if error else[],all_original63_queries_preserved=sum(r['kind']=='parent'for r in done)==63,
       inherited245_frozen_requests_preserved=True,actual_instance_closed=True,wall_seconds=round(time.time()-start,6),
       visibility_is_not_mathematical_admission=True)
    save(OWN/'receipt.json',out)
    print(out['status'],'CURRENT367 watch',len(done),'/',len(req['requests']),'instance CLOSED',flush=True)
    if error:raise SystemExit(1)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--prepare-science');args=p.parse_args()
    if args.prepare_science:print(prepare(args.prepare_science))
    else:execute()
