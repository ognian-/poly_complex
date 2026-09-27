"""Two paid non-shortening row escapes, with shared original-source budget."""
import json
from hashlib import sha256
from pathlib import Path
import theory287_ac as parent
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
    old=json.loads((ROOT/'theory287-ac.json').read_text())
    cases=[{'id':'carry-'+r['id'],'stratum':'inherited-unresolved','source':r['source']}
           for r in old['cases'] if r['budget']==256 and r['arms']['row-escape']['status']!='found']
    assert len(cases)==10
    excluded,_=historical_orbits()
    for n in range(281,288):
        p=ROOT/f'theory{n}-ac-design.json'
        if p.exists():
            for r in json.loads(p.read_text()).get('cases',[]):
                excluded.add(cyclic.signed_key(tuple(tuple(w) for w in r['source'])))
    paid.SALT='theory288-composed-escape:';seen=set()
    for lengths in ((5,6),(7,8),(9,10),(11,12)):
        count=draw=0
        while count<4:
            label=str(lengths)+':'+str(draw);draw+=1
            source=tuple(paid.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths))
            key=cyclic.signed_key(source)
            if abs(paid.bounds.determinant(source))!=1 or key in excluded or key in seen:continue
            seen.add(key);cases.append({'id':f'fresh-{lengths[0]}-{count}','stratum':'fresh','source':source,'draw':draw-1});count+=1
    write('theory288-ac-design.json',{'schema':'Theory288ACDesign-v1','cases':cases,'budgets':BUDGETS,
      'arms':['one-row','two-row'],'salt':paid.SALT,'excluded_orbits':len(excluded),'automatic_promotions':0})
def run(source,budget,two):
    base=parent.run(source,budget,True);used=base['calls'];attempts=list(base['attempts']);cert=base['certificate']
    events=[];symbolic=[]
    if two and not cert:
        for m1 in (2,3,4,5):
            for m2 in (2,3,4,5):
                if cert:break
                if budget-used<4:
                    events.append({'moves':[m1,m2],'status':'acquisition_budget_stop'});continue
                a=paid.paid_path(source,(m1,m2),limits=terminal.LIMITS,allowance=budget-used,phase='two-row-acquisition')
                used+=a['native_calls_total'];attempts.append(a)
                states=a['literal_states']
                if a['status']!='completed' or any(sum(map(len,v))<sum(map(len,u)) for u,v in zip(states,states[1:])):
                    events.append({'moves':[m1,m2],'status':'not_nondecreasing_or_not_completed'});continue
                endpoint=tuple(tuple(w) for w in a['prefix_replay']['target'])
                d=terminal.descent(endpoint);prefix=(m1,m2)+tuple(d['path'])
                prop=helper.propose(d['target'],depth=2,all_helpers=True)
                symbolic.append({'moves':[m1,m2],'descent':d,'helper':prop['non_native']})
                for candidate in sorted(prop['candidates'],key=helper.candidate_rank):
                    path=prefix+tuple(candidate['native_path'])
                    if len(path)>terminal.LIMITS.max_path_length:
                        events.append({'moves':[m1,m2],'status':'path_cap','atoms':len(path)});continue
                    if 2*len(path)>budget-used:
                        events.append({'moves':[m1,m2],'status':'completion_budget_stop','needed':2*len(path),'remaining':budget-used});continue
                    a=paid.paid_path(source,path,limits=terminal.LIMITS,allowance=budget-used,target=ac.TARGET)
                    used+=a['native_calls_total'];attempts.append(a)
                    if a['certificate']:cert=a['certificate'];break
    assert used==sum(a['native_calls_total'] for a in attempts)<=budget
    return {'status':'found' if cert else 'bounded_no_certificate','calls':used,'certificate':cert,
      'base':base,'attempts':attempts,'escape_events':events,'symbolic_escape':symbolic,'automatic_promotions':0}
def build():
    design=json.loads((ROOT/'theory288-ac-design.json').read_text());rows=[];checked=steps=0
    for case in design['cases']:
        source=tuple(tuple(w) for w in case['source'])
        for b in BUDGETS:
            arms={}
            for name in design['arms']:
                r=run(source,b,name=='two-row')
                for a in r['attempts']:
                    states,resource=trace(source,a['attempted_native_moves'])
                    assert states==json.loads(json.dumps(a['literal_states']))
                    assert resource==(len(a['attempted_native_moves']),a['observed_peak'],a['observed_work'])
                    checked+=1;steps+=resource[0]
                arms[name]=r
            rows.append({**case,'budget':b,'arms':arms})
            print(case['id'],b,{k:(v['status'],v['calls']) for k,v in arms.items()},flush=True)
    summary={str(b):{st:{a:{'successes':sum(r['arms'][a]['status']=='found' for r in rows if r['budget']==b and r['stratum']==st),
      'calls':sum(r['arms'][a]['calls'] for r in rows if r['budget']==b and r['stratum']==st),
      'solved':[r['id'] for r in rows if r['budget']==b and r['stratum']==st and r['arms'][a]['status']=='found']}
      for a in design['arms']} for st in ('fresh','inherited-unresolved')} for b in BUDGETS}
    write('theory288-ac.json',{'schema':'Theory288AC-v1','cases':rows,'summary':summary,
      'independently_traced_attempts':checked,'additional_review_steps':steps,
      'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in ['theory288-ac-design.md','theory288-ac-design.json','apoly/theory288_ac.py']],
      'automatic_promotions':0});print(summary)
if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else build()
