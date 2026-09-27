"""Freeze inputs and fully retained question/plan/probe/feedback events."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory290_native import engine,RULES,assembly
from theory289_native import engine as parent_engine
from theory290_mellin import multiwall
from theory290_search import check_filtered_extension,solve_second_cocycle
from theory290_etp import service

def build():
    polynomial=json.loads((ROOT/'search-examples/t290-order2-polynomial.json').read_text())
    obstructed=json.loads((ROOT/'search-examples/t290-order2-obstructed.json').read_text())
    gamma={'p':2,'q':3,'walls':3,'shift':'1/2','log_real':'1/3','log_imag_pi':'1/4',
        'truncation':'2','branch':'supplied-log','coefficient':'Q'}
    values=[gamma,polynomial,obstructed,{'premise':63,'conclusion':1692,'model_class':'finite'},
        {'matrix':[[2,3]],'target':[1],'coefficient':'Z'}]
    tags=['multiwall','order2','correction','etp','assembly'];events=[]
    parent=parent_engine([])
    for tag,rule,value in zip(tags,RULES,values):
        given=[{'id':tag+'-input','type':rule.inputs[0],'value':value}]
        goal={'accepted_statuses':['constructed','obstructed'],
            'alternatives':[{'rule':rule.name,'inputs':[{'object':tag+'-input'}]}],
            'label':rule.name,'output_type':rule.output}
        request={'interface':rule.name,'inputs':[tag+'-input']}
        for kind,v in [('inputs',given),('goal',goal),('request',request)]:
            install(f'search-examples/t290-{tag}-{kind}.json',json_data(v))
        e=engine(given);plan=e.plan(goal)
        result=e.execute(plan,goal=goal,reviewer='Theory290 main',
            evidence='reviewed literal typed receiver and scoped theorem',checker_budget=1)
        assert result['status']=='constructed',result
        events.append({'family':tag,'question':tag,'input':given,'goal':goal,'proposal':plan,'probe':result,
            'parent_interface_available':rule.name in parent._interfaces,'checker_budget_cap':1,
            'first_origin':'authored known construction, not automatic discovery'})
    hostile=[]
    for label,fn,v in [('sector',multiwall,{**gamma,'log_imag_pi':'5/2'}),
            ('fractional-wall',multiwall,{**gamma,'walls':1.5}),
            ('native-source-cast',check_filtered_extension,{**polynomial,
                'source_scope':{**polynomial['source_scope'],'kind':'native-E1'}}),
            ('coefficient',assembly,{'matrix':[[2]],'target':[1],'coefficient':'Q'}),
            ('law-boolean',service,{'premise':True,'conclusion':1,'model_class':'general'})]:
        try:fn(v)
        except (ValueError,TypeError) as err:hostile.append({'label':label,'rejected':True,'error':str(err)})
        else:raise AssertionError(label)
    lost=deepcopy(polynomial)
    def zero(x):return [0,1] if len(x)==2 and all(type(t)is int for t in x) else [zero(t) for t in x]
    lost['left_correction']=zero(lost['left_correction'])
    before=solve_second_cocycle(lost);assert before['status']=='mixed-shape-obstruction'
    after=check_filtered_extension(polynomial);assert after['status']=='checked-filtered-algebra'
    assert service({'premise':63,'conclusion':1692,'model_class':'general'})['truth'] is False
    assert service({'premise':677,'conclusion':255,'model_class':'finite'})['truth'] is None
    lattice=assembly(values[-1]);assert lattice['integral_image'] and lattice['chosen_lift_denominator']==2
    feedback=[{'family':'extension','before':before,'repair':'restore actual supplied left correction',
        'after':after,'native_E1_binding':False},
        {'family':'ETP','finite':service(values[3]),'general':service({**values[3],'model_class':'general'}),
         'lesson':'scope change reverses result; no rational-cycle interpretation'},
        {'family':'Mellin','before':'strict sector endpoint rejected','repair':'supplied strict interior logarithm',
         'after':multiwall(gamma)}]
    e=engine([])
    install('theory290-native-probes.json',json_data({'schema':'Theory290NativeProbes-v1',
        'design':{'path':'theory290-native-design.json','sha256':file_sha(ROOT/'theory290-native-design.json')},
        'events':events,'hostile_controls':hostile,'feedback':feedback,
        'rules':len(e._rules),'interfaces':len(e._interfaces),'supplied_checker_calls':5,
        'source_record_bindings':0,'automatic_promotions':0}))
    print({'events':len(events),'hostiles':len(hostile),'feedback':len(feedback),'rules':len(e._rules),'interfaces':len(e._interfaces)})
if __name__=='__main__':build()
