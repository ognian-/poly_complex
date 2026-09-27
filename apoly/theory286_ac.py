"""Fresh equal-budget AC terminal portfolios; all chosen native moves paid."""
from dataclasses import asdict
from hashlib import sha256
import json,time
from pathlib import Path
import theory285_ac as mechanism
import theory284_ac as parent
import theory279_ac as cyclic
from theory281_ac import historical_orbits
from theory284_ac_review import trace

ROOT=Path(__file__).resolve().parents[1]
BUDGET=1024

def write(name,data):
    path=ROOT/name
    if path.exists():raise RuntimeError('frozen output exists')
    path.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')

def freeze():
    excluded,_=historical_orbits();pins=[]
    for n in range(281,286):
        p=ROOT/f'theory{n}-ac-design.json'
        if p.exists():
            pins.append({'path':str(p.relative_to(ROOT)),'sha256':sha256(p.read_bytes()).hexdigest()})
            for row in json.loads(p.read_text()).get('cases',[]):
                excluded.add(cyclic.signed_key(tuple(tuple(w) for w in row['source'])))
    parent.SALT='theory286-paid-terminals:';cases=[];seen=set()
    for lengths in ((5,6),(7,8),(9,10),(11,12)):
        accepted=draw=0
        while accepted<16:
            label=str(lengths)+':'+str(draw);draw+=1
            source=tuple(parent.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths))
            if abs(parent.bounds.determinant(source))!=1:continue
            key=cyclic.signed_key(source)
            if key in excluded or key in seen:continue
            seen.add(key);cases.append({'id':f'pair-{lengths[0]}-{accepted}','source':source,'draw':draw-1});accepted+=1
    write('theory286-ac-design.json',{'schema':'Theory286ACDesign-v1','cases':cases,
      'budget':BUDGET,'limits':asdict(mechanism.LIMITS),'salt':parent.SALT,
      'prior_panel_pins':pins,'excluded_orbits':len(excluded),
      'arms':['direct','overlap','direct-then-overlap'],'automatic_promotions':0})

def run(source,arm):
    stages=[];used=0
    for flag in {'direct':[False],'overlap':[True],'direct-then-overlap':[False,True]}[arm]:
        mechanism.ALLOWANCE=BUDGET-used
        stage=mechanism.run(source,flag);stages.append(stage);used+=stage['calls']
        if stage['certificate'] or used>=BUDGET:break
    attempts=[a for r in stages for a in r['attempts']]
    certificate=next((s['certificate'] for s in stages if s['certificate']),None)
    assert used==sum(a['native_calls_total'] for a in attempts)<=BUDGET
    return {'status':'found' if certificate else 'bounded_no_certificate',
      'calls':used,'stages':stages,'attempts':attempts,'certificate':certificate}

def build():
    design=json.loads((ROOT/'theory286-ac-design.json').read_text());rows=[];checked=steps=0
    for row in design['cases']:
        source=tuple(tuple(w) for w in row['source']);arms={}
        for arm in design['arms']:
            start=time.monotonic();r=run(source,arm);r['seconds']=time.monotonic()-start
            for attempt in r['attempts']:
                states,resource=trace(source,attempt['attempted_native_moves'])
                assert states==json.loads(json.dumps(attempt['literal_states']))
                assert resource==(len(attempt['attempted_native_moves']),attempt['observed_peak'],attempt['observed_work'])
                checked+=1;steps+=resource[0]
            arms[arm]=r
        rows.append({**row,'arms':arms})
        print(row['id'],{k:(v['status'],v['calls']) for k,v in arms.items()},flush=True)
    summary={a:{'successes':sum(r['arms'][a]['status']=='found' for r in rows),
       'calls':sum(r['arms'][a]['calls'] for r in rows),
       'solved':[r['id'] for r in rows if r['arms'][a]['status']=='found']} for a in design['arms']}
    write('theory286-ac.json',{'schema':'Theory286PaidTerminals-v1','cases':rows,'summary':summary,
      'independently_traced_attempts':checked,'additional_review_steps':steps,
      'automatic_promotions':0,'pins':[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()}
         for p in ('theory286-ac-design.md','theory286-ac-design.json','apoly/theory286_ac.py','apoly/theory285_ac.py')]})
    print(summary,flush=True)

if __name__=='__main__':
    import sys
    freeze() if '--freeze' in sys.argv else build()
