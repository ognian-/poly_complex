"""Frozen authored questions, typed proposals, exact probes and repair feedback."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory291_native import engine,RULES,etp_law,etp_transport,transfer
from theory290_native import engine as parent_engine
from theory291_mellin import relative_shift

def build():
    gamma={'p':2,'q':3,'walls':2,'relative_shift':'1/2','log_real':'1/3','log_imag_pi':'1/4',
      'truncation':'2','branch':'supplied-log','coefficient':'Q'}
    law={'carrier':'two-triangles','coefficient':'Q','operation':'Alexander-Whitney','law_id':4512}
    etp={'carrier':'two-triangles','coefficient':'Q','operation':'Alexander-Whitney',
      'premise':4512,'conclusion':4380,'model_class':'general'}
    cochain={'carrier':'two-triangles','coefficient':'Q','convention':'shifted-b','inputs':[
      {'degree':0,'values':[1,0,0,0]},{'degree':0,'values':[0,1,0,0]},
      {'degree':2,'values':[1,0]},{'degree':2,'values':[1,0]}]}
    values=[gamma,law,etp,cochain];tags=['relative','law','interpretation','transfer'];events=[]
    parent=parent_engine([])
    for tag,rule,value in zip(tags,RULES,values):
        given=[{'id':tag+'-input','type':rule.inputs[0],'value':value}]
        goal={'accepted_statuses':['constructed','obstructed'],'alternatives':[{'rule':rule.name,
          'inputs':[{'object':tag+'-input'}]}],'label':rule.name,'output_type':rule.output}
        request={'interface':rule.name,'inputs':[tag+'-input']}
        for kind,v in [('inputs',given),('goal',goal),('request',request)]:
            install(f'search-examples/t291-{tag}-{kind}.json',json_data(v))
        e=engine(given);plan=e.plan(goal)
        probe=e.execute(plan,goal=goal,reviewer='Theory291 main',
          evidence='reviewed literal receiver with exact guards',checker_budget=1)
        assert probe['status']=='constructed',probe
        events.append({'family':tag,'input':given,'question':goal,'proposal':plan,'probe':probe,
          'parent_interface_available':rule.name in parent._interfaces,'checker_budget':1,
          'origin':'authored known mechanism, not blind discovery'})
    badco=deepcopy(cochain);badco['inputs'][0]['values']=[1]
    controls=[('sector',relative_shift,{**gamma,'log_imag_pi':'5/2'}),
      ('strict-Whitney',etp_law,{**law,'operation':'Whitney'}),
      ('finite-set',etp_transport,{**etp,'model_class':'finite'}),
      ('boolean',etp_law,{**law,'law_id':True}),('rank',transfer,badco),
      ('shift',transfer,{**cochain,'convention':'unshifted'})]
    hostile=[]
    for name,fn,value in controls:
        try:fn(value)
        except (ValueError,TypeError) as error:hostile.append({'name':name,'rejected':True,'reason':str(error)})
        else:raise AssertionError(name)
    assert transfer(cochain)['values']==['-1/540','0']
    feedback=[{'family':'ETP','before':'finite scope hard rejection','repair':'actual infinite rational AW carrier, general implication',
        'after':etp_transport(etp)},
      {'family':'coherence','before':'Whitney strict-associativity cast rejected',
        'repair':'keep higher shifted operations instead of asserting equality','after':transfer(cochain)},
      {'family':'Mellin','before':'b=0 is outside separated positive-pole receiver',
        'repair':'supply b=1/2 with strict analytic sector','after':relative_shift(gamma)}]
    e=engine([])
    install('theory291-native-probes-v2.json',json_data({'schema':'Theory291NativeProbes-v2',
      'prior_draft':{'path':'theory291-native-probes.json','sha256':file_sha(ROOT/'theory291-native-probes.json'),
        'reason':'coherence metadata-only assembly cross-reference changed after first probe; replay against final code pins'},
      'design':{'path':'theory291-native-design.json','sha256':file_sha(ROOT/'theory291-native-design.json')},
      'events':events,'hostile_controls':hostile,'feedback':feedback,'supplied_checker_calls':4,
      'rules':len(e._rules),'interfaces':len(e._interfaces),'source_record_bindings':0,'automatic_promotions':0}))
    print({'events':4,'hostiles':len(hostile),'feedback':len(feedback),'rules':len(e._rules),'interfaces':len(e._interfaces)})
if __name__=='__main__':build()
