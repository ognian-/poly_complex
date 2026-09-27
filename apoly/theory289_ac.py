"""Completion-reserved proposals; all accepted original-source paths are paid."""
import json,time
from itertools import product
from hashlib import sha256
from pathlib import Path
import theory288_ac as parent
import theory285_ac as terminal
import theory284_ac as paid
import theory283_ac as helper
import theory279_ac as cyclic
import theory264_ac_receiver as ac
from theory281_ac import historical_orbits
from theory284_ac_review import trace
ROOT=Path(__file__).resolve().parents[1]
BUDGETS=(64,256,512)
def write(p,x):
    p=ROOT/p
    if p.exists():raise RuntimeError('frozen output exists')
    p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def freeze():
    old=json.loads((ROOT/'theory288-ac.json').read_text())
    cases=[{'id':'carry-'+r['id'],'stratum':'inherited-unresolved','source':r['source']} for r in old['cases'] if r['budget']==512 and r['stratum']=='inherited-unresolved' and r['arms']['two-row']['status']!='found']
    assert len(cases)==10
    excluded,_=historical_orbits()
    for n in range(281,289):
        p=ROOT/f'theory{n}-ac-design.json'
        if p.exists():
            for r in json.loads(p.read_text()).get('cases',[]):excluded.add(cyclic.signed_key(tuple(tuple(w) for w in r['source'])))
    paid.SALT='theory289-completion-reserved:';seen=set()
    for lengths in ((5,6),(7,8),(9,10),(11,12)):
        count=draw=0
        while count<3:
            label=str(lengths)+':'+str(draw);draw+=1
            source=tuple(paid.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths));key=cyclic.signed_key(source)
            if abs(paid.bounds.determinant(source))!=1 or key in excluded or key in seen:continue
            seen.add(key);cases.append({'id':f'fresh-{lengths[0]}-{count}','stratum':'fresh','source':source,'draw':draw-1});count+=1
    write('theory289-ac-design.json',{'schema':'Theory289ACDesign-v1','cases':cases,'budgets':BUDGETS,'arms':['parent','completion-reserved'],'salt':paid.SALT,'excluded_orbits':len(excluded),'automatic_promotions':0})
def proposals(source):
    start=time.monotonic();rows=[];queue=[];prefix_calls=0
    for prefix in [()]+[(m,) for m in (2,3,4,5)]+list(product((2,3,4,5),repeat=2)):
        state=source;ok=True
        for m in prefix:
            nxt=ac.apply(state,m,ac.ORDINARY);prefix_calls+=1
            if sum(map(len,nxt))<sum(map(len,state)):ok=False
            state=nxt
        if not ok:rows.append({'prefix':prefix,'status':'shortening-prefix'});continue
        d=terminal.descent(state);p=helper.propose(d['target'],depth=4,all_helpers=True)
        paths=[prefix+tuple(d['path'])+tuple(c['native_path']) for c in p['candidates']]
        best=min(paths,key=lambda x:(len(x),x)) if paths else None
        rows.append({'prefix':prefix,'descent':d,'helper':p['non_native'],'candidate_count':len(paths),'best_full_path':best})
        if best is not None:queue.append(best)
    return {'queue':sorted(set(queue),key=lambda x:(len(x),x)),'symbolic':rows,'proposal_prefix_step_evaluations':prefix_calls,'seconds':time.monotonic()-start,
      'cost_scope':'proposal work is disclosed separately; no proposal is a certificate'}
def run(source,budget,queue):
    attempts=[];used=0;cert=None;decisions=[]
    for path in queue:
        if len(path)>96:decisions.append({'path':path,'status':'path-cap'});continue
        if 2*len(path)>budget-used:decisions.append({'path':path,'status':'completion-reserve','needed':2*len(path)});continue
        if len(attempts)==4:break
        a=paid.paid_path(source,path,limits=terminal.LIMITS,allowance=budget-used,target=ac.TARGET)
        attempts.append(a);used+=a['native_calls_total']
        if a['certificate']:cert=a['certificate'];break
    assert used==sum(a['native_calls_total'] for a in attempts)<=budget
    return {'status':'found' if cert else 'bounded_no_certificate','calls':used,'attempts':attempts,'certificate':cert,'decisions':decisions}
def build():
    design=json.loads((ROOT/'theory289-ac-design.json').read_text());rows=[];plans=[];checked=steps=0
    for case in design['cases']:
        source=tuple(tuple(w) for w in case['source']);p=proposals(source);plans.append({'id':case['id'],**p})
        for b in BUDGETS:
            arms={'parent':parent.run(source,b,True),'completion-reserved':run(source,b,p['queue'])}
            for r in arms.values():
                for a in r['attempts']:
                    states,res=trace(source,a['attempted_native_moves'])
                    assert states==json.loads(json.dumps(a['literal_states']))
                    assert res==(len(a['attempted_native_moves']),a['observed_peak'],a['observed_work'])
                    checked+=1;steps+=res[0]
            rows.append({**case,'budget':b,'arms':arms});print(case['id'],b,{k:(v['status'],v['calls']) for k,v in arms.items()},flush=True)
    summary={str(b):{st:{a:{'successes':sum(r['arms'][a]['status']=='found' for r in rows if r['budget']==b and r['stratum']==st),
      'calls':sum(r['arms'][a]['calls'] for r in rows if r['budget']==b and r['stratum']==st),
      'solved':[r['id'] for r in rows if r['budget']==b and r['stratum']==st and r['arms'][a]['status']=='found']}
      for a in design['arms']} for st in ('fresh','inherited-unresolved')} for b in BUDGETS}
    write('theory289-ac.json',{'schema':'Theory289AC-v1','cases':rows,'proposal_queues':plans,'summary':summary,
      'independently_traced_attempts':checked,'additional_review_steps':steps,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in ['theory289-ac-design.md','theory289-ac-design.json','apoly/theory289_ac.py']],
      'automatic_promotions':0});print(summary)
if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else build()
