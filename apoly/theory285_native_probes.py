"""Record actual supplied execution and visible malformed-input rejection."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory285_native import engine

def build():
    given=json.loads((ROOT/'search-examples/t285-gamma-inputs.json').read_text())
    goal=json.loads((ROOT/'search-examples/t285-gamma-goal.json').read_text())
    e=engine(given);plan=e.plan(goal)
    result=e.execute(plan,goal=goal,reviewer='Theory285 main',
        evidence='literal occurrence-preserving Gamma quotient, not source casting',checker_budget=1)
    assert result['status']=='constructed'
    events=[{'kind':'supplied-native','plan':plan,'result':result}]
    from theory258_constructors import GuardError
    from theory285_native import gamma
    for label,change in [('wrong-coefficient',lambda d:d.update(coefficient='C')),
                         ('nonunit-slope',lambda d:d['factors'][0].update(direction=2))]:
        data=deepcopy(given[0]['value']);change(data)
        try:gamma([data])
        except GuardError as error:events.append({'kind':'hard-rejection','label':label,'input':data,'reason':str(error)})
        else:raise AssertionError(label)
    install('theory285-native-probes.json',json_data({'schema':'Theory285NativeProbes-v1',
       'code':{'path':'apoly/theory285_native.py','sha256':file_sha(ROOT/'apoly/theory285_native.py')},
       'events':events,'supplied_checker_calls':1,'direct_guard_checks':2,
       'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS supplied Gamma receiver and two hostile guards')

if __name__=='__main__':build()
