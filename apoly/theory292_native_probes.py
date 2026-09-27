"""Authored typed construction tests and failure-preserving feedback."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory292_native import engine,RULES,projection,transfer_five,comparison
from theory291_native import engine as parent_engine
from theory292_mellin import unequal_slope,example

def examples():
    project={'carrier':'octic-e-full24','coefficient':'Q(T)','domain':'T*(T^2-4)!=0',
      'interpretation':'de-Rham-not-Betti','coordinates':[int(i==8) for i in range(24)]}
    cochain={'carrier':'two-triangles','coefficient':'Q','convention':'shifted-b','inputs':[
      {'degree':0,'values':[1,0,0,0]},{'degree':0,'values':[1,0,0,0]},
      {'degree':1,'values':[1,0,0,0,0]},{'degree':2,'values':[1,0]},{'degree':2,'values':[1,0]}]}
    comparison_input={'dimension':1,'direction':'whitney-to-aw','inputs':[
      {'degree':1,'values':[1]},{'degree':1,'values':[1]}]}
    return [example(),project,cochain,comparison_input]

def build():
    values=examples();tags=['slopes','projection','fifth','comparison'];events=[];parent=parent_engine([])
    for tag,rule,value in zip(tags,RULES,values):
        given=[{'id':tag+'-input','type':rule.inputs[0],'value':value}]
        goal={'accepted_statuses':['constructed','obstructed'],'alternatives':[{'rule':rule.name,
          'inputs':[{'object':tag+'-input'}]}],'label':rule.name,'output_type':rule.output}
        request={'interface':rule.name,'inputs':[tag+'-input']}
        for kind,v in [('inputs',given),('goal',goal),('request',request)]:install(f'search-examples/t292-{tag}-{kind}.json',json_data(v))
        e=engine(given);plan=e.plan(goal);probe=e.execute(plan,goal=goal,reviewer='Theory292 main',
          evidence='literal receiver and reviewed mathematical guard',checker_budget=1)
        assert probe['status']=='constructed',probe
        events.append({'family':tag,'input':given,'question':goal,'proposal':plan,'probe':probe,
          'parent_interface_available':rule.name in parent._interfaces,'checker_budget':1,
          'origin':'authored known receiver, not blind discovery'})
    gamma,project,cochain,comp=values
    hostiles=[('slope-zero',unequal_slope,{**gamma,'right_slope':'0'}),
      ('unscaled-sector',unequal_slope,{**gamma,'left_slope':'1/2','right_slope':'1/2','log_imag_pi':'1'}),
      ('Betti-cast',projection,{**project,'interpretation':'rational-Betti'}),
      ('wrong-rank',projection,{**project,'coordinates':[1,2]}),
      ('unshifted',transfer_five,{**cochain,'convention':'unshifted'}),
      ('sixth-arity',transfer_five,{**cochain,'inputs':cochain['inputs']+[cochain['inputs'][0]]}),
      ('wrong-direction',comparison,{**comp,'direction':'strict-magma-isomorphism'}),
      ('fourth-comparison',comparison,{**comp,'inputs':comp['inputs']*2})]
    rejected=[]
    for name,f,value in hostiles:
        try:f(value)
        except (ValueError,TypeError) as error:rejected.append({'name':name,'rejected':True,'reason':str(error)})
        else:raise AssertionError(name)
    feedback=[{'before':'de Rham coefficients cast to rational Betti/algebraic membership',
      'repair':'retain actual plane component and nonzero complement without membership conclusion','after':projection(project)},
      {'before':'erase b5 or use arity4-only service','repair':'evaluate exact fifth transfer','after':transfer_five(cochain)},
      {'before':'identify strict and coherent multiplication','repair':'retain nontrivial higher comparison map','after':comparison(comp)}]
    e=engine([])
    install('theory292-native-probes.json',json_data({'schema':'Theory292NativeProbes-v1',
      'design':{'path':'theory292-native-design.json','sha256':file_sha(ROOT/'theory292-native-design.json')},
      'events':events,'hostile_controls':rejected,'feedback':feedback,'supplied_checker_calls':4,
      'rules':len(e._rules),'interfaces':len(e._interfaces),'source_record_bindings':0,'automatic_promotions':0}))
    print({'probes':4,'hostiles':len(rejected),'feedback':3,'rules':len(e._rules),'interfaces':len(e._interfaces)})
if __name__=='__main__':build()
