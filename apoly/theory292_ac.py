"""Paid canonical prefix DAGs; exact moves and uncached certificate expansion."""
import heapq,json,time
from collections import Counter
import theory290_ac as p
from theory257_adjudication import ROOT,install,json_data,file_sha

class WordDAG:
    def __init__(self,meter):
        self.m=meter;self.nodes=[(0,0,0)];self.table={};self.hits=0
        self.m.charge('dag_empty',1)
    def append(self,i,x):
        self.m.charge('dag_endpoint',1)
        prev,last,n=self.nodes[i]
        if n and last==-x:return prev
        self.m.charge('dag_intern_lookup',1)
        key=(i,x)
        if key in self.table:self.hits+=1;return self.table[key]
        self.m.charge('dag_node_allocation',3)
        j=len(self.nodes);self.nodes.append((i,x,n+1));self.table[key]=j;return j
    def encode(self,word):
        i=0
        for x in word:i=self.append(i,x)
        return i
    def letters(self,i,reverse=False):
        out=[]
        while i:
            self.m.charge('dag_letter_read',1)
            i,x,n=self.nodes[i];out.append(x)
        if not reverse:
            self.m.charge('dag_scratch_reverse',len(out));out.reverse()
        return out
    def inverse(self,i):
        j=0
        for x in self.letters(i,True):j=self.append(j,-x)
        return j
    def multiply(self,i,j,sign):
        for x in self.letters(j,sign<0):i=self.append(i,x if sign>0 else -x)
        return i
    def move(self,state,move):
        self.m.charge('dag_native',1,(state,move));d=p.ac.decode(move,p.ac.ORDINARY)
        i=state[d.i]
        if d.kind=='invert':j=self.inverse(i)
        elif d.kind=='multiply':j=self.multiply(i,state[d.j],d.sign)
        else:
            j=self.append(0,d.letter)
            j=self.multiply(j,i,1);j=self.append(j,-d.letter)
        out=list(state);out[d.i]=j;return tuple(out)
    def size(self,state):return sum(self.nodes[i][2] for i in state)
    def decode(self,state):return tuple(tuple(self.letters(i)) for i in state)

def run(source,budget):
    m=p.Meter(budget);start=time.monotonic();dag=None;status='bounded_no_certificate'
    certificate=None;generated=expanded=admitted=0;stops=Counter();reserve=[]
    peak=min(p.LIMITS.max_total_relator_length,p.size(source)+2);path_found=states_found=None
    try:
        m.charge('source_validation',1+p.size(source));p.ac.validate_state(source,p.ac.ORDINARY)
        m.charge('preparation_abelianization',1+2*p.size(source))
        if abs(p.determinant(source))!=1:raise p.ac.GuardError('unimodularity necessary, not triviality')
        dag=WordDAG(m);src=tuple(dag.encode(w) for w in source);target=tuple(dag.encode(w) for w in p.ac.TARGET)
        m.charge('dag_queue',5);queue=[(dag.size(src),0,(),src,0,dag.size(src))]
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
                heapq.heappush(queue,(length,depth+1,newpath,nxt,len(history)-1,work+length))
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
    import theory291_ac as parent
    d=parent.design();d['schema']='Theory292ACDesign-v1'
    # Reuse the already frozen literal panel: changed representation/cost test,
    # explicitly not a new blind source-discovery evaluation.
    d['cases']=json.loads((ROOT/'theory291-ac-design.json').read_text())['cases']
    d['panel_origin']='Theory291 frozen14; outcome-known representation comparison'
    d['arms']=['flat','prefix-dag'];d['cost_model']='charged word-RAM nodes, traversals, queues, full terminal expansion and uncached replay'
    d['parent_design_sha256']=file_sha(ROOT/'theory291-ac-design.json')
    install('theory292-ac-design.json',json_data(d));return d

def build():
    d=json.loads((ROOT/'theory292-ac-design.json').read_text());rows=[];checks=0;replays=0
    for case in d['cases']:
        src=tuple(tuple(w) for w in case['source'])
        m=p.Meter(10**7);dag=WordDAG(m);ids=tuple(dag.encode(w) for w in src)
        for move in range(14):
            assert dag.decode(dag.move(ids,move))==p.ac.apply(src,move,p.ac.ORDINARY);checks+=1
        for budget in d['budgets']:
            arms={'flat':p.run(src,budget,'materialize'),'prefix-dag':run(src,budget)}
            for out in arms.values():
                if out['certificate']:p.independent_replay(out['certificate']);replays+=1
            rows.append({**case,'budget':budget,'arms':arms})
    summary={str(b):{arm:{'solves':sum(r['arms'][arm]['status']=='found' for r in rows if r['budget']==b),
      'expanded':sum(r['arms'][arm]['expanded_states'] for r in rows if r['budget']==b),
      'intern_hits':sum(r['arms'][arm].get('intern_hits',0) for r in rows if r['budget']==b)}
      for arm in d['arms']} for b in d['budgets']}
    install('theory292-ac.json',json_data({'schema':'Theory292AC-v1','rows':rows,'summary':summary,
      'move_checks':checks,'independent_replays':replays,'design_sha256':file_sha(ROOT/'theory292-ac-design.json'),
      'cost_scope':'abstract fully charged declared word-RAM, not a measured CPU speed claim',
      'bounds':'ordinary14; input+2 peak; depth96; pathwork8192; frozen budgets',
      'automatic_promotions':0}));print(summary)
if __name__=='__main__':
    import sys
    design() if '--design' in sys.argv else build()
