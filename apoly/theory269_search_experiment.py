"""Frozen constructor-informed controls; not a blind discovery evaluation."""
from collections import Counter
from copy import deepcopy
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory269_search import engine,implementation_pins,discover

def deck():
    rows=[]
    def add(name,interface,sort,value,budget=2):
        rows.append({'id':name,'given':[{'id':'input','type':sort,'value':value}],
          'question':{'interface':interface,'inputs':['input']},'checker_budget':budget})
    for block in ['first','second']:
        add('endpoint-'+block,'endpoint-chart','EndpointChartInput',{'block':block,'chart':'slope'})
    add('endpoint-invalid','endpoint-chart','EndpointChartInput',{'block':'first','chart':'generic'})
    add('Roos-three','finite-Jordan-Roos','FiniteJordanRoosInput',{'size':3,'period':2})
    add('Roos-boolean','finite-Jordan-Roos','FiniteJordanRoosInput',{'size':True,'period':2})
    base={'source':[[-1],[1,2]],'target':[[1],[2]],'atoms':3,'peak':5,'work':20,'budget':384}
    add('AC-corrected','oriented-AC-search','OrientedACSearchInput',base)
    add('AC-online-stop','oriented-AC-search','OrientedACSearchInput',{**base,'budget':0})
    add('AC-cap-exhausted','oriented-AC-search','OrientedACSearchInput',{**base,'atoms':0})
    add('AC-boolean','oriented-AC-search','OrientedACSearchInput',{**base,'atoms':True})
    add('checker-zero','endpoint-chart','EndpointChartInput',{'block':'first','chart':'slope'},0)
    rows.append({'id':'missing','given':[],'question':{'interface':'endpoint-chart','inputs':['absent']},'checker_budget':2})
    return rows

def execute(row):
    e=engine(deepcopy(row['given']));t=e.translate(row['question']);result=None
    if t['status']=='bound':result=e.search(t['goal'],reviewer='Theory269 main exact control',evidence=row['id'],
        checker_budget=row['checker_budget'],max_steps=4,max_nodes=100,max_candidates=4)
    return {**row,'translation':t,'execution':result,'status':result['status'] if result else t['status'],
      'checker_calls':result['checker_calls'] if result else 0,'family':row['question']['interface']}

def freeze():
    install('theory269-native-freeze.json',json_data({'schema':'Theory269NativeFreeze-v1','requests':deck(),
      'implementation_pins':implementation_pins(),'scope':'known construction/hostile controls, not held-out discovery','automatic_promotions':0}))

def run():
    frozen=json.loads((ROOT/'theory269-native-freeze.json').read_text())
    assert all(file_sha(ROOT/p)==h for p,h in frozen['implementation_pins'].items())
    rows=[execute(r) for r in frozen['requests']]
    first=rows[0];e=engine(first['given'])
    discovery=discover(e,'EndpointChartCertificate')
    assert len(discovery['requests'])==1 and discovery['checker_calls']==0
    missing=discover(engine([]),'EndpointChartCertificate')
    assert missing['holes'] and not missing['requests']
    feedback=deepcopy(next(r for r in frozen['requests'] if r['id']=='AC-online-stop'))
    feedback['given'][0]['value']['budget']=384;feedback['id']='AC-feedback-more-quota'
    result={'schema':'Theory269NativeSearch-v1','rows':rows,'discovery':discovery,'missing_discovery':missing,
      'feedback':execute(feedback),'status_counts':dict(Counter(r['status'] for r in rows)),
      'checker_calls':sum(r['checker_calls'] for r in rows),'implementation_pins':implementation_pins(),
      'freeze_sha256':file_sha(ROOT/'theory269-native-freeze.json'),'automatic_promotions':0}
    install('theory269-search.json',json_data(result));print(result['status_counts'])

if __name__=='__main__':
    import sys
    freeze() if sys.argv[1:]==['freeze'] else run()
