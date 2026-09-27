"""Paid nondecreasing row escapes with binding shared reserves."""
import json
from hashlib import sha256
from pathlib import Path
import theory286_ac as previous
import theory285_ac as terminal
import theory284_ac as paid
import theory283_ac as helper
import theory279_ac as cyclic
import theory264_ac_receiver as ac
from theory281_ac import historical_orbits
from theory284_ac_review import trace
ROOT=Path(__file__).resolve().parents[1]
BUDGETS=(16,64,256)

def write(p,x):
    p=ROOT/p
    if p.exists():raise RuntimeError('frozen output exists')
    p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')

def freeze():
    excluded,_=historical_orbits()
    for n in range(281,287):
        p=ROOT/f'theory{n}-ac-design.json'
        if p.exists():
            for row in json.loads(p.read_text()).get('cases',[]):
                excluded.add(cyclic.signed_key(tuple(tuple(w) for w in row['source'])))
    paid.SALT='theory287-binding-escape:';cases=[];seen=set()
    for lengths in ((5,6),(7,8),(9,10),(11,12)):
        count=draw=0
        while count<6:
            label=str(lengths)+':'+str(draw);draw+=1
            source=tuple(paid.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths))
            key=cyclic.signed_key(source)
            if abs(paid.bounds.determinant(source))!=1 or key in excluded or key in seen:continue
            seen.add(key);cases.append({'id':f'escape-{lengths[0]}-{count}','source':source,'draw':draw-1});count+=1
    write('theory287-ac-design.json',{'schema':'Theory287ACDesign-v1','cases':cases,'budgets':BUDGETS,
      'arms':['overlap','row-escape'],'excluded_orbits':len(excluded),'salt':paid.SALT,'automatic_promotions':0})

def run(source,budget,escape):
    terminal.ALLOWANCE=budget
    base=terminal.run(source,True);used=base['calls'];attempts=list(base['attempts']);cert=base['certificate']
    events=[];symbolic=[]
    if escape and not cert:
        for move in (2,3,4,5):
            if budget-used<2:
                events.append({'move':move,'status':'acquisition_budget_stop'});continue
            a=paid.paid_path(source,(move,),limits=terminal.LIMITS,allowance=budget-used,phase='escape-row')
            used+=a['native_calls_total'];attempts.append(a)
            endpoint=tuple(tuple(w) for w in a['prefix_replay']['target'])
            if a['status']!='completed' or sum(map(len,endpoint))<sum(map(len,source)):
                events.append({'move':move,'status':'not_nondecreasing_or_not_completed'});continue
            d=terminal.descent(endpoint);prefix=(move,)+tuple(d['path'])
            prop=helper.propose(d['target'],depth=2,all_helpers=True)
            symbolic.append({'move':move,'descent':d,'helper':prop['non_native']})
            for candidate in sorted(prop['candidates'],key=helper.candidate_rank):
                path=prefix+tuple(candidate['native_path'])
                if len(path)>terminal.LIMITS.max_path_length:
                    events.append({'move':move,'status':'path_cap','atoms':len(path)});continue
                if 2*len(path)>budget-used:
                    events.append({'move':move,'status':'completion_budget_stop','needed':2*len(path),'remaining':budget-used});continue
                a=paid.paid_path(source,path,limits=terminal.LIMITS,allowance=budget-used,target=ac.TARGET)
                used+=a['native_calls_total'];attempts.append(a)
                if a['certificate']:
                    cert=a['certificate'];break
            if cert:break
    assert used==sum(a['native_calls_total'] for a in attempts)<=budget
    return {'status':'found' if cert else 'bounded_no_certificate','calls':used,'certificate':cert,
      'base':base,'attempts':attempts,'escape_events':events,'symbolic_escape':symbolic,'automatic_promotions':0}

def build():
    design=json.loads((ROOT/'theory287-ac-design.json').read_text());rows=[];count=steps=0
    for case in design['cases']:
        source=tuple(tuple(w) for w in case['source'])
        for b in BUDGETS:
            arms={}
            for name in design['arms']:
                r=run(source,b,name=='row-escape')
                for a in r['attempts']:
                    states,resource=trace(source,a['attempted_native_moves'])
                    assert states==json.loads(json.dumps(a['literal_states']))
                    assert resource==(len(a['attempted_native_moves']),a['observed_peak'],a['observed_work'])
                    count+=1;steps+=resource[0]
                arms[name]=r
            rows.append({'id':case['id'],'source':source,'budget':b,'arms':arms})
            print(case['id'],b,{k:(v['status'],v['calls']) for k,v in arms.items()},flush=True)
    summary={str(b):{a:{'successes':sum(r['arms'][a]['status']=='found' for r in rows if r['budget']==b),
      'calls':sum(r['arms'][a]['calls'] for r in rows if r['budget']==b),
      'solved':[r['id'] for r in rows if r['budget']==b and r['arms'][a]['status']=='found'],
      'escape_budget_stops':sum(sum(e['status'].endswith('budget_stop') for e in r['arms'][a]['escape_events']) for r in rows if r['budget']==b)}
      for a in design['arms']} for b in BUDGETS}
    write('theory287-ac.json',{'schema':'Theory287AC-v1','cases':rows,'summary':summary,
       'independently_traced_attempts':count,'additional_review_steps':steps,
       'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in ['theory287-ac-design.md','theory287-ac-design.json','apoly/theory287_ac.py']],
       'automatic_promotions':0});print(summary)

if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else build()
