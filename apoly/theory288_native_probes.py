"""Freeze literal examples and execute exact receiver-bound probes."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory288_native import engine,contour,path
from theory258_constructors import GuardError
from test_theory288_search import request
from theory288_search import check_dual_path_defect
def build():
    examples={
      'contour':('shifted-gamma-contour-exact','ShiftedGammaContourInput','ShiftedGammaContourCertificate',
       {'N':3,'r':2,'shift':'1/2','log_real':'0','log_imag_pi':'0','truncation':'2','branch':'supplied-log','coefficient':'Q'}),
      'path':('dual-path-defect-exact','DualPathDefectInput','DualPathDefectCertificate',request(cutoff=0))}
    events=[]
    for tag,(rule,sort,result,value) in examples.items():
        given=[{'id':tag+'-input','type':sort,'value':value}]
        goal={'accepted_statuses':['constructed','obstructed'],'alternatives':[{'rule':rule,'inputs':[{'object':tag+'-input'}]}],'label':rule,'output_type':result}
        req={'interface':rule,'inputs':[tag+'-input']}
        for kind,v in [('inputs',given),('goal',goal),('request',req)]:install(f'search-examples/t288-{tag}-{kind}.json',json_data(v))
        e=engine(given);plan=e.plan(goal)
        r=e.execute(plan,goal=goal,reviewer='Theory288 main',evidence='explicit literal supplied receiver',checker_budget=1)
        assert r['status']=='constructed'
        events.append({'kind':'supplied-native','tag':tag,'plan':plan,'result':r})
    c=examples['contour'][3];p=examples['path'][3]
    for label,fn,v in [('sector',contour,{**c,'log_imag_pi':'2'}),('branch',contour,{**c,'branch':'principal'}),('coefficient',path,{**p,'coefficient':'C'})]:
        try:fn([v])
        except GuardError as err:events.append({'kind':'hard-rejection','label':label,'reason':str(err)})
        else:raise AssertionError(label)
    r=check_dual_path_defect({**p,'observer':'augmentation'});assert r['status']=='partial-receiver'
    events.append({'kind':'visible-partial','result':r})
    install('theory288-native-probes.json',json_data({'schema':'Theory288NativeProbes-v1','events':events,
      'supplied_checker_calls':2,'direct_guard_checks':3,'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS two literal services, three guards, one visible partial')
if __name__=='__main__':build()
