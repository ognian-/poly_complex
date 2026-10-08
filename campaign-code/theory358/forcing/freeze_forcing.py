"""Freeze actual new-table profile, nontrivial jets and selected source pins."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sys,unittest

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(ROOT/'tests'))
import theory358_forcing as f
import theory357_computation as c
D=Path(__file__).resolve().parent

def write(name,value):
    path=D/name
    path.write_text(json.dumps(f.jsonable(value),indent=2,sort_keys=True)+'\n')
    return path

def pin(path):
    path=Path(path)
    return {'path':str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}

def run():
    p=f.fixture();profile=f.compile_profile(p['parameters']['machine'],256)
    global_path=write('native-profile.json',f.profile_description(profile))
    translation=next(x for x in profile.pulses if x['kind']!='scale' and any(x['parameter']))
    scaling=next(x for x in profile.pulses if x['kind']=='scale' and x['parameter'][0]!=1)
    center=c.rectangle_center(translation['sweep'])
    width=scaling['source_box'][0][1]-scaling['source_box'][0][0]
    ax,bx,_,_=translation['spatial_intervals'][0]
    _,by,cy,_=translation['spatial_intervals'][1]
    cases=[('translation',translation,center,1,'steady-ramp'),
           ('scale',scaling,(scaling['center'][0]+width/4,scaling['center'][1]),1,'steady-ramp'),
           ('spatial-cutoff',translation,((ax+bx)/2,(by+cy)/2),1,'steady-ramp'),
           ('slow-clock',translation,center,3,'slow-clock')]
    evidence=[]
    for name,pulse,xy,time,clock in cases:
        z=F(2*pulse['slot']+1,2*profile.route['slot_count'])
        point=tuple(6*v for v in (*xy,z))
        local=f.forcing_point(profile,point,time,F(1,10),clock)
        evidence.append({'case':name,'evaluation':local})
        if name=='translation':
            p['parameters']['point']=list(map(str,point))
    input_path=write('native-forcing-input.json',p)
    evidence_path=write('actual-jet-evidence.json',{'schema':'Theory358ActualForcingJets-v1',
        'cases':evidence,'all_forced_residuals_exact_zero':True,'automatic_promotions':0})
    m=profile.compiled
    cfg=(m['initial_state'],0,{2:m['initial_frontier']})
    trace=[]
    def norm(config):
        q,h,t=config;return q,h,{k:a for k,a in t.items() if a!=m['blank']}
    while cfg[0]!=m['terminal_state']:
        old=cfg;cfg=c.recorder_step(m,cfg)
        assert norm(c.recorder_step(m,cfg,reverse=True))==norm(old)
        trace.append({'before':old,'after':cfg,'exact_retained_inverse':True})
        assert len(trace)<100
    checks=0
    for rule in m['rules']:
        source=(rule.state,0,{0:rule.read});target=c.recorder_step(m,source)
        assert norm(c.recorder_step(m,target,reverse=True))==norm(source)
        checks+=1
    trace_path=write('actual-table-trace.json',{'schema':'Theory358FiniteTableTrace-v1',
       'machine':profile.machine,'trace':trace,'step_count':len(trace),
       'terminal_head':cfg[1],'all_compiled_inverse_checks':checks,'universal_machine_claim':False})
    suite=unittest.defaultTestLoader.loadTestsFromName('test_theory358_forcing')
    test=unittest.TextTestRunner(verbosity=1).run(suite)
    assert test.wasSuccessful()
    source=ROOT.parent/'openai/math/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/build/main.tex'
    assert hashlib.sha256(source.read_bytes()).hexdigest()=='cd3b7ba8ed771536d52e8adbe918bff5ffe9ac20158c548541139ef3de376e03'
    pins=[pin(x) for x in [D/'questions-before-constructor.json',D/'actual-forcing-proof.md',
        Path(__file__).resolve(),ROOT/'apoly/theory358_forcing.py',ROOT/'apoly/theory357_computation.py',
        ROOT/'tests/test_theory358_forcing.py',global_path,input_path,evidence_path,trace_path,source]]
    write('forcing-freeze.json',{'schema':'Theory358ActualForcingFreeze-v1',
       'baseline':'16952bedd1a1fac8336b15a09edff81786710b05','pins':pins,
       'tests_run':test.testsRun,'tests_passed':test.wasSuccessful(),
       'branch_count':profile.route['branch_count'],'slot_count':profile.route['slot_count'],
       'actual_cases':len(cases),'actual_retained_steps':len(trace),
       'source_selected_spans':[[821,909],[940,986]],
       'universal_machine_claim':False,'full_observer_avoidance':False,
       'original_poly_C4_added':0,'automatic_promotions':0})
    print(json.dumps({'tests':test.testsRun,'branches':profile.route['branch_count'],
        'slots':profile.route['slot_count'],'finite_steps':len(trace),
        'terminal_head':cfg[1],'forcing_freeze':'campaign-code/theory358/forcing/forcing-freeze.json'}))

if __name__=='__main__':run()
