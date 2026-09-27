"""Frozen authored questions -> typed proposals -> probes -> retained feedback."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory293_native import engine,RULES,cycle_assembly,comparison_four
from theory292_native import engine as parent_engine
from theory293_circulation import example as folded,lift
from theory293_mellin import example as heat,gamma_power

def examples():
    return [folded(),heat(),{'carrier':'Fermat-octic-T0-e-Hodge4','coefficient':'Q','basis':'A,B,C,D','coordinates':[0,0,1,'1/2']},
      {'dimension':1,'direction':'whitney-to-aw','inputs':[{'degree':1,'values':[1]} for _ in range(4)]}]

def build():
    values=examples();tags=['fold','heat','cycles','comparison'];events=[];parent=parent_engine([])
    for tag,rule,value in zip(tags,RULES,values):
        given=[{'id':tag+'-input','type':rule.inputs[0],'value':value}]
        goal={'accepted_statuses':['constructed','obstructed'],'alternatives':[{'rule':rule.name,
          'inputs':[{'object':tag+'-input'}]}],'label':rule.name,'output_type':rule.output}
        request={'interface':rule.name,'inputs':[tag+'-input']}
        for kind,v in [('inputs',given),('goal',goal),('request',request)]:install(f'search-examples/t293-{tag}-{kind}.json',json_data(v))
        e=engine(given);plan=e.plan(goal);probe=e.execute(plan,goal=goal,reviewer='Theory293 main',
          evidence='supplied guarded receiver; inner residual retained',checker_budget=1)
        assert probe['status']=='constructed',probe
        events.append({'family':tag,'input':given,'question':goal,'proposal':plan,'probe':probe,
          'parent_interface_available':rule.name in parent._interfaces,'checker_budget':1,
          'origin':'authored capability, not blind discovery'})
    fold,h,c,comp=values
    provisional=folded(True);provisional['graph']['edges'][-1]['authority']='assistant-proposed'
    hostiles=[('provisional-transport',lift,provisional),('ill-composed',lift,{**fold,'word':['q','p']}),
      ('false-tube-cast',gamma_power,{**h,'receiver':'subfactor-tube'}),('negative-power',gamma_power,{**h,'power':'-1'}),
      ('wrong-fibre',cycle_assembly,{**c,'carrier':'octic-T1'}),('unknown-Betti-input',cycle_assembly,{**c,'basis':'unknown-deRham'}),
      ('strict-magma',comparison_four,{**comp,'direction':'strict-magma-isomorphism'}),
      ('unconstructed-fifth',comparison_four,{**comp,'inputs':comp['inputs']+[comp['inputs'][0]]})]
    rejected=[]
    for name,f,value in hostiles:
        try:f(value)
        except (ValueError,TypeError) as error:rejected.append({'name':name,'rejected':True,'reason':str(error)})
        else:raise AssertionError(name)
    feedback=[{'before':lift(fold),'repair':'supply actual native vertical edge, not endpoint equality','after':lift(folded(True))},
      {'before':'arbitrary spectral measure cast to Gamma packet',
       'repair':'explicit positive multiplication operator and Gamma measure','after':gamma_power(h)},
      {'before':'set fourth comparison to zero','repair':'actual nonzero fourth Taylor component','after':comparison_four(comp)}]
    e=engine([])
    install('theory293-native-probes.json',json_data({'schema':'Theory293NativeProbes-v1',
      'design':{'path':'theory293-native-design.json','sha256':file_sha(ROOT/'theory293-native-design.json')},
      'events':events,'hostile_controls':rejected,'feedback':feedback,'supplied_checker_calls':4,
      'rules':len(e._rules),'interfaces':len(e._interfaces),'source_record_bindings':0,'automatic_promotions':0}))
    print({'probes':4,'hostiles':len(rejected),'feedback':3,'rules':len(e._rules),'interfaces':len(e._interfaces)})
if __name__=='__main__':build()
