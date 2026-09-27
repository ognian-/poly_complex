"""Exercise new supplied constructors, including partial and hard guards."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory286_native import engine,gamma,regular
from theory258_constructors import GuardError

def build():
    events=[]
    for tag in ['collision','regular']:
        given=json.loads((ROOT/f'search-examples/t286-{tag}-inputs.json').read_text())
        goal=json.loads((ROOT/f'search-examples/t286-{tag}-goal.json').read_text())
        e=engine(given);plan=e.plan(goal)
        r=e.execute(plan,goal=goal,reviewer='Theory286 main',evidence='literal bounded input; not a source binding',checker_budget=1)
        assert r['status']=='constructed'
        events.append({'kind':'supplied-native','tag':tag,'plan':plan,'result':r})
    from theory286_mellin import packet
    bad=[('branch',gamma,{**packet([(1,0,1)]),'branch':'unspecified'}),
      ('nonintegral',gamma,packet([(1,'1/2',1)])),
      ('wrong-right-order',regular,{'kind':'right-law','coefficient':'Q','degree_bound':[3],'cutoffs':[3],'a':[1],'b':[2],'order':'same'})]
    for label,fn,value in bad:
        try:fn([value])
        except GuardError as error:events.append({'kind':'hard-rejection','label':label,'reason':str(error)})
        else:raise AssertionError(label)
    from theory286_search import check_regular_defect
    partial=check_regular_defect({'kind':'polynomial','coefficient':'Q','degree_bound':[3],'cutoffs':[1],
      'terms':[{'word':[3],'coefficient':[1,1]}]})
    assert partial['status']=='partial-cutoff' and partial['residual']
    events.append({'kind':'visible-partial','result':partial})
    install('theory286-native-probes.json',json_data({'schema':'Theory286NativeProbes-v1',
       'code':{'path':'apoly/theory286_native.py','sha256':file_sha(ROOT/'apoly/theory286_native.py')},
       'events':events,'supplied_checker_calls':2,'direct_guard_checks':3,
       'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS two supplied services,three hard guards,one visible partial')

if __name__=='__main__':build()
