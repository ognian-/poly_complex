"""Fresh policy experiment: fixed word DAG, fully paid cyclic-length priority."""
import heapq,json,time
from collections import Counter
from hashlib import sha256
import theory290_ac as p
from theory292_ac import WordDAG
from theory257_adjudication import ROOT,install,json_data,file_sha

def run(source,budget,arm):
    if arm not in ('length','cyclic'):raise ValueError('frozen policy arm')
    m=p.Meter(budget);start=time.monotonic();dag=None;status='bounded_no_certificate'
    certificate=None;generated=expanded=admitted=0;stops=Counter();reserve=[]
    peak=min(p.LIMITS.max_total_relator_length,p.size(source)+4);path_found=states_found=None
    try:
        m.charge('source_validation',1+p.size(source));p.ac.validate_state(source,p.ac.ORDINARY)
        m.charge('preparation_abelianization',1+2*p.size(source))
        if abs(p.determinant(source))!=1:raise p.ac.GuardError('unimodularity necessary, not triviality')
        dag=WordDAG(m);src=tuple(dag.encode(w) for w in source);target=tuple(dag.encode(w) for w in p.ac.TARGET)
        def priority(state):
            length=dag.size(state)
            if arm=='length':return (length,length)
            score=0
            for word in dag.decode(state):
                i,j=0,len(word)
                while j-i>=2:
                    m.charge('policy_cyclic_endpoint',2)
                    if word[i]!=-word[j-1]:break
                    i+=1;j-=1
                score+=j-i
            return (score,length)
        m.charge('dag_queue',5);queue=[(priority(src),0,(),src,0,dag.size(src))]
        history=[(src,None,None)];seen={src}
        while queue:
            m.charge('dag_pop',1);_,depth,path,state,rec,work=heapq.heappop(queue)
            m.charge('dag_state_compare',2)
            if state==target:
                ids=[];at=rec
                while at is not None:
                    m.charge('dag_history_read',3);ss,at,mv=history[at];ids.append(ss)
                ids.reverse();m.charge('dag_history_reverse',len(ids))
                states=[dag.decode(ss) for ss in ids]
                path_found,states_found=path,states
                certificate,rejected=p.paid_completion(source,path,states,m)
                if certificate is not None:status='found'
                else:status='target_without_paid_completion';reserve.append(rejected)
                break
            if depth>=p.LIMITS.max_path_length:stops['path_cap']+=1;continue
            expanded+=1
            for move in range(14):
                m.charge('preparation_select',1,(path,move));nxt=dag.move(state,move);generated+=1
                length=dag.size(nxt)
                if length>peak:stops['window']+=1;continue
                if work+length>p.LIMITS.max_work:stops['work_cap']+=1;continue
                m.charge('dag_seen_lookup',2)
                if nxt in seen:stops['already_seen']+=1;continue
                newpath=path+(move,)
                m.charge('dag_queue',5+len(newpath),(newpath,nxt))
                seen.add(nxt);history.append((nxt,rec,move));admitted+=1
                heapq.heappush(queue,(priority(nxt),depth+1,newpath,nxt,len(history)-1,work+length))
        else:status='visible_queue_exhausted'
    except p.BudgetStop:status='total_budget_stop'
    assert m.used==sum(m.counts.values())<=budget
    return {'status':status,'total_modeled_work':m.used,'cost_by_phase':dict(m.counts),
      'events_by_phase':dict(m.events),'event_digest':m.digest.hexdigest(),'budget_stop':m.last_rejection,
      'expanded_states':expanded,'materialized_successors':generated,'admitted_states':admitted,
      'dag_nodes':len(dag.nodes) if dag else 0,'intern_hits':dag.hits if dag else 0,
      'search_peak':peak,'stop_counts':dict(stops),'certificate':certificate,
      'target_proposal_path':path_found,'target_proposal_states':states_found,
      'completion_reserve_rejections':reserve,'seconds':time.monotonic()-start,'automatic_promotions':0}

def design():
    excluded,_=p.historical_orbits()
    for n in range(281,293):
        path=ROOT/f'theory{n}-ac-design.json'
        if path.exists():
            for row in json.loads(path.read_text()).get('cases',[]):
                excluded.add(p.cyclic.signed_key(tuple(tuple(w) for w in row['source'])))
    parent=json.loads((ROOT/'theory291-ac-design.json').read_text())
    cases=[{**r,'stratum':'inherited-unresolved'} for r in parent['cases'] if r['stratum']=='inherited-unresolved']
    salt=p.SALT;p.SALT='theory293-fixed-DAG-policy-v1:'
    try:
        for lengths in ((3,4),(5,6),(7,8),(9,10)):
            draw=0
            while True:
                label=str(lengths)+':'+str(draw)
                source=tuple(p.hashed_word(n,label+':'+str(i)) for i,n in enumerate(lengths));draw+=1
                key=p.cyclic.signed_key(source)
                if abs(p.determinant(source))!=1 or key in excluded:continue
                excluded.add(key);cases.append({'id':f'fresh-{lengths[0]}','source':source,'stratum':'fresh','draw':draw-1});break
    finally:p.SALT=salt
    out={'schema':'Theory293ACDesign-v1','cases':cases,'budgets':[2048,8192,32768],
      'arms':['length','cyclic'],'representation':'identical canonical prefix DAG and native14 moves',
      'window':'input+4 for both arms; same state dedup and depth/work limits',
      'priority':'(total length,total length) versus (sum cyclic lengths,total length)',
      'cost':'declared event tariffs including policy reads, not primitive RAM or CPU',
      'freshness':'signed orbit disjoint from frozen prior designs; outcomes not used to select',
      'offline_generation':'not charged to online budget; common frozen source population',
      'not_assumed_trivial':True,'automatic_promotions':0}
    install('theory293-ac-design.json',json_data(out));print('frozen14 cases,4 new signed orbits')

def build():
    d=json.loads((ROOT/'theory293-ac-design.json').read_text());rows=[];replays=0
    for case in d['cases']:
        src=tuple(tuple(w) for w in case['source'])
        for budget in d['budgets']:
            arms={arm:run(src,budget,arm) for arm in d['arms']}
            for out in arms.values():
                if out['certificate']:p.independent_replay(out['certificate']);replays+=1
            rows.append({**case,'budget':budget,'arms':arms})
    summary={str(b):{stratum:{arm:sum(r['arms'][arm]['status']=='found' for r in rows if r['budget']==b and r['stratum']==stratum) for arm in d['arms']} for stratum in ('fresh','inherited-unresolved')} for b in d['budgets']}
    install('theory293-ac.json',json_data({'schema':'Theory293AC-v1','rows':rows,'summary':summary,
        'design_sha256':file_sha(ROOT/'theory293-ac-design.json'),'independent_replays':replays,
        'automatic_promotions':0,'cost_scope':'declared event tariffs; preparation and certificate expansion/replay charged'}))
    print(summary)
if __name__=='__main__':
    import sys
    design() if '--design' in sys.argv else build()

