"""Paid local-word cache, sharing repeated relators across presentation states."""
import json
from pathlib import Path
from hashlib import sha256
import theory290_ac as p
ROOT=Path(__file__).resolve().parents[1]
SALT='theory291-paid-word-cache-v1:'

def run(source,budget,cached):
    original=p.materialize;cache={};hits=misses=0
    def materialize(state,move,meter,phase):
        nonlocal hits,misses
        if phase!='preparation_native':return original(state,move,meter,phase)
        d=p.ac.decode(move,p.ac.ORDINARY);old=state[d.i]
        other=state[d.j] if d.kind=='multiply' else ()
        key=(d.kind,old,other,d.sign if d.kind=='multiply' else 0,
             d.letter if d.kind=='conjugate' else 0)
        meter.charge('cache_key_lookup',2+len(old)+len(other),(move,key))
        if key in cache:
            word=cache[key]
            # Explicit changed-word assembly; unchanged relator is retained.
            meter.charge('cache_hit_assembly',1+p.size(state)+len(word),(move,key))
            hits+=1;out=list(state);out[d.i]=word
            return tuple(out)
        nxt=original(state,move,meter,phase)
        meter.charge('cache_write',1+len(nxt[d.i]),key)
        misses+=1;cache[key]=nxt[d.i]
        return nxt
    try:
        if cached:p.materialize=materialize
        result=p.run(source,budget,'materialize')
    finally:p.materialize=original
    result.update(cache_hits=hits,cache_misses=misses,cache_entries=len(cache),
                  cache_preparation_paid=True)
    result['successor_values_returned']=result['materialized_successors']
    result['completed_uncached_successors']=result['materialized_successors']-hits
    # A native construction can finish before a later cache-write charge stops
    # the run. The paid construction events include that final completed word.
    result['native_successor_materializations']=result['events_by_phase'].get('preparation_native',0)
    result['legacy_counter_note']='materialized_successors is inherited and includes cache hits; use native_successor_materializations for actual constructions'
    return result

def design():
    parent=json.loads((ROOT/'theory290-ac-design.json').read_text())
    excluded,_=p.historical_orbits()
    for n in range(281,291):
        path=ROOT/f'theory{n}-ac-design.json'
        if path.exists():
            for row in json.loads(path.read_text()).get('cases',[]):
                excluded.add(p.cyclic.signed_key(tuple(tuple(w) for w in row['source'])))
    cases=[{**row,'stratum':'inherited-unresolved'} for row in parent['cases'] if row['stratum']=='inherited-unresolved']
    oldsalt=p.SALT;p.SALT=SALT
    try:
      for lengths in ((3,4),(5,6),(7,8),(9,10)):
        draw=0
        while True:
            label=str(lengths)+':'+str(draw)
            source=tuple(p.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths));draw+=1
            key=p.cyclic.signed_key(source)
            if abs(p.determinant(source))!=1 or key in excluded:continue
            excluded.add(key);cases.append({'id':f'fresh-{lengths[0]}','source':source,'stratum':'fresh','draw':draw-1});break
    finally:p.SALT=oldsalt
    return {'schema':'Theory291ACDesign-v1','cases':cases,'budgets':p.BUDGETS,'salt':SALT,
        'arms':['materialize','paid-cache'],'excluded_orbits':len(excluded),'not_assumed_trivial':True,
        'cost_model':'parent deterministic word/queue cost plus key lookup, write and hit assembly',
        'automatic_promotions':0}

def build():
    frozen=json.loads((ROOT/'theory291-ac-design.json').read_text());rows=[];checked=0
    for case in frozen['cases']:
      for budget in frozen['budgets']:
        source=tuple(tuple(w) for w in case['source']);arms={}
        for arm in frozen['arms']:
            result=run(source,budget,arm=='paid-cache')
            if result['certificate']:p.independent_replay(result['certificate']);checked+=1
            arms[arm]=result
        rows.append({**case,'budget':budget,'arms':arms})
    # Exact metamorphic receiver check on all 14 literal moves and shared words.
    checks=0
    for case in frozen['cases']:
        source=tuple(tuple(w) for w in case['source'])
        for move in range(14):
            d=p.ac.decode(move,p.ac.ORDINARY)
            a=p.ac.apply(source,move,p.ac.ORDINARY)
            if d.kind!='multiply':
                alternate=list(source);alternate[1-d.i]=(1,2,1)
                b=p.ac.apply(tuple(alternate),move,p.ac.ORDINARY)
                assert a[d.i]==b[d.i]
            checks+=1
    summary={str(b):{arm:{'solves':sum(r['arms'][arm]['status']=='found' for r in rows if r['budget']==b),
        'cache_hits':sum(r['arms'][arm]['cache_hits'] for r in rows if r['budget']==b),
        'successor_values_returned':sum(r['arms'][arm]['successor_values_returned'] for r in rows if r['budget']==b),
        'native_successor_materializations':sum(r['arms'][arm]['native_successor_materializations'] for r in rows if r['budget']==b)}
        for arm in frozen['arms']} for b in frozen['budgets']}
    result={'schema':'Theory291AC-v1','rows':rows,'summary':summary,'independent_replays':checked,
        'local_word_checks':checks,'design_sha256':sha256((ROOT/'theory291-ac-design.json').read_bytes()).hexdigest(),
        'automatic_promotions':0,'bound':'ordinary14, peak input+2, depth96, path-work8192; no nonreachability proof'}
    (ROOT/'theory291-ac.json').write_text(json.dumps(result,indent=2)+'\n');print(summary)
if __name__=='__main__':
    import sys
    if '--design' in sys.argv:
        path=ROOT/'theory291-ac-design.json';assert not path.exists();path.write_text(json.dumps(design(),indent=2)+'\n')
    else:build()
