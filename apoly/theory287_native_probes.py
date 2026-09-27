"""Strict native probes, visible partials, no source-record casts."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory287_native import engine,contour,path
from theory258_constructors import GuardError
from theory287_search import check_path_defect
def build():
    events=[]
    for tag in ['contour','path']:
        given=json.loads((ROOT/f'search-examples/t287-{tag}-inputs.json').read_text())
        goal=json.loads((ROOT/f'search-examples/t287-{tag}-goal.json').read_text())
        e=engine(given);plan=e.plan(goal)
        r=e.execute(plan,goal=goal,reviewer='Theory287 main',evidence='literal supplied bounded input',checker_budget=1)
        assert r['status']=='constructed'
        events.append({'kind':'supplied-native','tag':tag,'plan':plan,'result':r})
    c=json.loads((ROOT/'search-examples/t287-contour-inputs.json').read_text())[0]['value']
    p=json.loads((ROOT/'search-examples/t287-path-inputs.json').read_text())[0]['value']
    for label,fn,value in [('sector',contour,{**c,'log_imag_pi':'4'}),('branch',contour,{**c,'branch':'principal'}),
                           ('coefficient',path,{**p,'coefficient':'C'})]:
        try:fn([value])
        except GuardError as error:events.append({'kind':'hard-rejection','label':label,'reason':str(error)})
        else:raise AssertionError(label)
    partial=check_path_defect({**p,'cutoff':0})
    assert partial['status']=='partial-receiver'
    events.append({'kind':'visible-partial','result':partial})
    install('theory287-native-probes.json',json_data({'schema':'Theory287NativeProbes-v1',
       'code':{'path':'apoly/theory287_native.py','sha256':file_sha(ROOT/'apoly/theory287_native.py')},
       'events':events,'supplied_checker_calls':2,'direct_guard_checks':3,
       'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS two supplied services,three guards,one partial')
if __name__=='__main__':build()
