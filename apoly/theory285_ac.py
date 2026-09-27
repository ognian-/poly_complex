"""Paid cyclic-overlap descent in the literal rank-two AC receiver."""
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
import json
import time
import theory264_ac_receiver as ac
import theory283_ac as helper
import theory284_ac as parent
import theory279_ac as cyclic
from theory284_ac_review import trace as independent_trace

ROOT=Path(__file__).resolve().parents[1]
LIMITS=ac.Limits(96,96,8192)
ALLOWANCE=4096

def variants(w,row,cost):
    out={}
    for sign in (1,-1):
        cur=w if sign==1 else ac.inverse(w); path=() if sign==1 else (row,)
        for _ in range(len(w)+1):
            if cur not in out or (len(path),path)<(len(out[cur]),out[cur]): out[cur]=path
            if not cur:break
            a=-cur[0]
            mid=6+4*row+(1,-1,2,-2).index(a)
            cost['symbolic_reductions']+=1;cost['symbolic_letters']+=len(cur)+2
            cur=ac.free_reduce((a,)+cur+(-a,));path=path+(mid,)
    return tuple(out.items())

def descent(source):
    state=source;path=();steps=[];cost={'symbolic_reductions':0,'symbolic_letters':0,'candidate_pairs':0}
    while sum(map(len,state))>2:
        choices=[]
        forms=[variants(state[i],i,cost) for i in (0,1)]
        for u,pu in forms[0]:
            for v,pv in forms[1]:
                for move in (2,3,4,5):
                    i=(move-2)//2;j=1-i;pair=(u,v)
                    other=pair[j] if move%2==0 else ac.inverse(pair[j])
                    cost['candidate_pairs']+=1;cost['symbolic_reductions']+=1
                    cost['symbolic_letters']+=len(pair[i])+len(other)
                    new=ac.free_reduce(pair[i]+other)
                    end=(new,pair[1]) if i==0 else (pair[0],new)
                    atoms=pu+pv+(move,)
                    if sum(map(len,end))<sum(map(len,state)):
                        choices.append((sum(map(len,end)),len(atoms),atoms,end))
        if not choices:break
        length,_,atoms,end=min(choices)
        steps.append({'source':state,'target':end,'moves':atoms,'new_length':length})
        path+=atoms;state=end
    return {'target':state,'path':path,'rounds':steps,**cost}

def run(source,overlap):
    used=0;attempts=[];prefix=();endpoint=source;plan=None
    if overlap:
        plan=descent(source);prefix=plan['path']
        if 2*len(prefix)>ALLOWANCE:
            return {'status':'budget_stop','calls':0,'certificate':None,'descent':plan,'attempts':[]}
        attempt=parent.paid_path(source,prefix,limits=LIMITS,allowance=ALLOWANCE,target=plan['target'],phase='cyclic-overlap')
        used+=attempt['native_calls_total'];attempts.append(attempt)
        if attempt['status']!='completed':
            return {'status':'bounded_stop','calls':used,'certificate':None,'descent':plan,'attempts':attempts}
        endpoint=plan['target']
    prop=helper.propose(endpoint,depth=2,all_helpers=True)
    cert=None
    for candidate in sorted(prop['candidates'],key=helper.candidate_rank):
        path=prefix+tuple(candidate['native_path'])
        if len(path)>LIMITS.max_path_length or 2*len(path)>ALLOWANCE-used:continue
        attempt=parent.paid_path(source,path,limits=LIMITS,allowance=ALLOWANCE-used,target=ac.TARGET)
        used+=attempt['native_calls_total'];attempts.append(attempt)
        if attempt['certificate']:
            cert=attempt['certificate'];break
    return {'status':'found' if cert else 'bounded_no_certificate','calls':used,'certificate':cert,
            'descent':plan,'attempts':attempts,'tail_symbolic_cost':prop['non_native'],
            'automatic_promotions':0}

def freeze():
    excluded,_=cyclic.historical_orbits() if hasattr(cyclic,'historical_orbits') else (set(),[])
    # Include every explicit recent case orbit. Older historical helper handles its own lists.
    from theory281_ac import historical_orbits
    excluded,_=historical_orbits()
    for n in range(281,285):
        p=ROOT/f'theory{n}-ac-design.json'
        if p.exists():
            for row in json.loads(p.read_text()).get('cases',[]):
                excluded.add(cyclic.signed_key(tuple(tuple(w) for w in row['source'])))
    parent.SALT='theory285-cyclic-overlap:'
    cases=[];seen=set()
    for lengths in ((5,6),(7,8),(9,10),(11,12)):
        accepted=draw=0
        while accepted<4:
            label=str(lengths)+':'+str(draw);draw+=1
            source=tuple(parent.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths))
            if abs(parent.bounds.determinant(source))!=1:continue
            key=cyclic.signed_key(source)
            if key in excluded or key in seen:continue
            seen.add(key);cases.append({'id':f'pair-{lengths[0]}-{accepted}','source':source,'draw':draw-1})
            accepted+=1
    data={'schema':'Theory285ACDesign-v1','cases':cases,'allowance':ALLOWANCE,'limits':asdict(LIMITS),
          'not_assumed_trivial':True,'automatic_promotions':0,'salt':parent.SALT}
    write('theory285-ac-design.json',data)

def write(name,data):
    p=ROOT/name
    if p.exists():raise RuntimeError('append new receipt')
    p.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')

def build():
    design=json.loads((ROOT/'theory285-ac-design.json').read_text());rows=[];checked=0;count_steps=0
    for row in design['cases']:
        source=tuple(tuple(w) for w in row['source']);arms={}
        for name,flag in [('inherited',False),('overlap',True)]:
            start=time.monotonic();r=run(source,flag);r['seconds']=time.monotonic()-start
            for out in r['attempts']:
                states,vec=independent_trace(source,out['attempted_native_moves'])
                assert states==json.loads(json.dumps(out['literal_states']))
                assert vec==(len(out['attempted_native_moves']),out['observed_peak'],out['observed_work'])
                checked+=1;count_steps+=len(out['attempted_native_moves'])
            if r['certificate']:assert r['certificate']['target']==ac.TARGET
            assert r['calls']==sum(a['native_calls_total'] for a in r['attempts'])<=ALLOWANCE
            arms[name]=r
        rows.append({**row,'arms':arms})
        print(row['id'],{k:(v['status'],v['calls']) for k,v in arms.items()},flush=True)
    summary={k:{'successes':sum(r['arms'][k]['status']=='found' for r in rows),
                'calls':sum(r['arms'][k]['calls'] for r in rows)} for k in ('inherited','overlap')}
    write('theory285-ac.json',{'schema':'Theory285PaidOverlap-v1','cases':rows,'summary':summary,
        'independent_observed_replays':checked,'additional_review_steps':count_steps,
        'automatic_promotions':0,'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()}
            for p in ('theory285-ac-design.md','theory285-ac-design.json','apoly/theory285_ac.py')]})
    print(summary)

if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else build()
