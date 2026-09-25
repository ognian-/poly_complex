"""Explicit controls and separately frozen independent receiver questions."""
from collections import Counter
from copy import deepcopy
import json,sys,time,resource
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory270_search import engine
from theory270_live_search import AtlasObjectBoundSearch,local_pins
from theory269_live_search import CURRENT as PARENT

def deck():
    rows=[]
    def add(name,interface,sort,value,budget=1):
        rows.append({'id':name,'given':[{'id':'input','type':sort,'value':value}],
          'question':{'interface':interface,'inputs':['input']},'checker_budget':budget})
    m={'a':'3/2','z':'2','left':'-1/2','right':'1/2','order':3,'branch':'real'}
    add('Mellin-family','supplied-triple-Mellin','TripleMellinInput',m)
    for name,delta in [('branch',{'branch':'unrecorded'}),('multiplicity',{'order':2}),
                       ('chamber',{'a':'0'}),('float',{'a':1.5}),('zero-denominator',{'a':'1/0'})]:
        add('Mellin-'+name,'supplied-triple-Mellin','TripleMellinInput',{**m,**delta})
    for name,w in [('balanced',[1,1,1,1]),('even',[2,1,2,1]),('missing',[1,1,0,1])]:
        add('cycle-'+name,'coarse-odd-cycle','CoarseOddCycleInput',{'weights':w})
    add('cycle-zero-denominator','coarse-odd-cycle','CoarseOddCycleInput',{'weights':['1/0',1,1,1]})
    a={'source':[[-1],[1,2]],'target':[[1],[2]],'atoms':3,'peak':5,'work':20,'budget':384}
    add('AC-fold','target-stabilizer-AC','TargetStabilizerACInput',a)
    add('AC-target','target-stabilizer-AC','TargetStabilizerACInput',{**a,'target':[[2],[1,2]]})
    add('AC-budget','target-stabilizer-AC','TargetStabilizerACInput',{**a,'budget':0})
    add('checker-zero','supplied-triple-Mellin','TripleMellinInput',m,0)
    rows.append({'id':'missing','given':[],'question':{'interface':'supplied-triple-Mellin','inputs':['absent']},'checker_budget':1})
    return rows

def freeze():
    install('theory270-native-freeze.json',json_data({'schema':'Theory270NativeFreeze-v1','requests':deck(),
      'implementation_pins':local_pins(),'authority':'constructor-informed controls, not blind discoveries','automatic_promotions':0}))

def run():
    frozen=json.loads((ROOT/'theory270-native-freeze.json').read_text())
    assert all(file_sha(ROOT/p)==h for p,h in frozen['implementation_pins'].items())
    rows=[]
    for row in frozen['requests']:
        e=engine(row['given']);t=e.translate(row['question']);r=None
        if t['status']=='bound':r=e.search(t['goal'],reviewer='Theory270 main receiver control',evidence=row['id'],
          checker_budget=row['checker_budget'],max_steps=4,max_nodes=100,max_candidates=4)
        rows.append({**row,'translation':t,'execution':r,'status':r['status']if r else t['status'],
          'checker_calls':r['checker_calls']if r else 0,'family':row['question']['interface']})
    install('theory270-search.json',json_data({'schema':'Theory270NativeSearch-v1','rows':rows,
      'status_counts':dict(Counter(r['status']for r in rows)),'implementation_pins':local_pins(),
      'automatic_promotions':0,'freeze_sha256':file_sha(ROOT/'theory270-native-freeze.json')}))
    for row in rows:
        if row['id']in('Mellin-family','AC-fold','cycle-balanced'):
            n=row['id'];install('search-examples/t270-'+n+'-inputs.json',json_data(row['given']))
            install('search-examples/t270-'+n+'-request.json',json_data(row['question']))
            install('search-examples/t270-'+n+'-goal.json',json_data(row['translation']['goal']))
    print(dict(Counter(r['status']for r in rows)))

def profile(mode):
    # Separate OS processes; inherited disposable cache is not cleared.
    from theory269_live_search import AtlasObjectBoundSearch as Old
    given=json.loads((ROOT/'search-examples/t269-endpoint-inputs.json').read_text())
    req=json.loads((ROOT/'search-examples/t269-endpoint-request.json').read_text())
    goal=json.loads((ROOT/'search-examples/t269-endpoint-goal.json').read_text())
    start=time.perf_counter();x=(Old if mode=='eager'else AtlasObjectBoundSearch)(given=given,use_catalogue=False,config=PARENT)
    init=time.perf_counter()-start
    try:
        p=x.propose(req);r=x.run(p,goal=goal,reviewer='Theory270 lifecycle control',evidence='same supplied endpoint and goal',checker_budget=1)
        data={'mode':mode,'init_seconds':init,'native_total_seconds':time.perf_counter()-start,
          'native_status':r['status'],'translation':p['translation'],'execution':r,
          'initial_index_materialized':mode=='eager'or x.source_materialized,
          'maxrss_before_query_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          'config':PARENT,'query_results':[],'automatic_promotions':0}
        if mode!='lazy-native':
            qs=json.loads((ROOT/'theory270-independent-questions.json').read_text())['questions']
            for q in qs:data['query_results'].append({'id':q['id'],'question':q['question'],
                'result':x.source.query(q['question'],limit=4)})
        data.update(total_seconds=time.perf_counter()-start,maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        install('theory270-profile-'+mode+'.json',json_data(data));print({k:v for k,v in data.items()if k not in('query_results','translation','execution')})
    finally:x.close()

if __name__=='__main__':
    if sys.argv[1:] == ['freeze']:freeze()
    elif len(sys.argv)>1 and sys.argv[1]=='profile':profile(sys.argv[2])
    else:run()
