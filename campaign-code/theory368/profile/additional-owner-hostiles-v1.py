"""Actual owner poisoning controls, every hostile uses a fresh complete owner."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json, sys, gc, time, signal
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;R=D.parents[2]
sys.path.insert(0,str(R/'apoly'))
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
    with(D/name).open('x')as f:json.dump(x,f,sort_keys=True,indent=2);f.write('\n')
def main():
    g=D/'additional-owner-hostile-goal-v1.json';goal=json.load(open(g));assert goal['before_code']
    for k in ('backend','extension','helper','baseline_success'):
        p=R/goal[k]['path'];assert pin(p)==goal[k]
    import theory368_batch_planned_live_search as backend
    import theory367_source as families
    rows=[];owner=None
    save('additional-owner-hostile-freeze-v1.json',dict(goal=pin(g),code=pin(Path(__file__).resolve()),automatic_promotions=0))
    try:
        for kind in ('postings','POLICY','callable'):
            def timeout(s,f):raise TimeoutError('Freshownerhostile bounded budget480s')
            signal.signal(signal.SIGALRM,timeout);signal.alarm(480)
            started=time.perf_counter();owner=backend.AtlasObjectBoundSearch(use_catalogue=False)
            initialized=time.perf_counter()-started;index=owner._eager.metadata
            if kind=='postings':
                key=sorted(index.postings)[0];old=set(index.postings[key]);index.postings[key].add('THEORY368-NONEXISTENT-HOSTILE')
                def restore():index.postings[key].clear();index.postings[key].update(old)
                def exact():return index.postings[key]==old
            elif kind=='POLICY':
                old=deepcopy(families.POLICY);families.POLICY['automatic_promotions']=1
                def restore():families.POLICY.clear();families.POLICY.update(old)
                def exact():return families.POLICY==old
            else:
                old=index.search;had='search'in index.__dict__;index.search=lambda *a,**kw:{}
                def restore():
                    if had:index.search=old
                    else:del index.search
                def exact():return index.search==old
            first=None;second=None
            try:
                try:owner.verify()
                except ValueError as e:first=dict(type=type(e).__name__,message=str(e))
            finally:restore()
            try:owner.verify()
            except ValueError as e:second=dict(type=type(e).__name__,message=str(e))
            row=dict(kind=kind,first_rejection=first,restoration_rejection=second,restored_exactly=exact(),
                     owner_failed=owner._failed,snapshot_poisoned=owner._snapshot._poisoned,
                     native_rules=len(owner.native._rules),native_interfaces=len(owner.native._interfaces),
                     initialization_seconds=initialized,native_checker_calls=0,full_questions_after_mutation=0)
            assert first and second and row['restored_exactly']and row['owner_failed']and row['snapshot_poisoned']
            owner.close();row['owner_closed']=True;rows.append(row)
            save('additional-owner-'+kind.lower()+'-receipt-v1.json',row)
            print('PASS actualfreshowner',kind,'rejects/restorationdoesnotheal',flush=True)
            owner=None;del index,old,restore,exact;gc.collect();signal.alarm(0)
        save('additional-owner-hostiles-receipt-v1.json',dict(schema='Theory368ActualOwnerHostiles-v1',status='PASS',
            automatic_promotions=0,goal=pin(g),code=pin(Path(__file__).resolve()),rows=rows,
            new_owners=3,pin_set_expansions=0,native_checker_calls=0,default_search_changed=False))
    except BaseException as e:
        save('additional-owner-hostiles-failure-v1.json',dict(status='FAIL',error_type=type(e).__name__,error=str(e),
             complete_rows=rows,automatic_promotions=0));raise
    finally:
        signal.alarm(0)
        if owner is not None:owner.close()
if __name__=='__main__':main()
