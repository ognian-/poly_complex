"""Postactivation finite native controls; constructs one engine and no Source."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'apoly'))


def main():
    from theory365_interfaces import engine, SPECS
    from theory365_services import verify
    verify()  # PENDING or missing installed dependencies reject before construction.
    examples=[]
    for fixture in ('sampling','sampling-two','metric','metric-complex','variational'):
        objects=json.loads((HERE/'examples'/('t365-'+fixture+'-inputs.json')).read_text())
        goal=json.loads((HERE/'examples'/('t365-'+fixture+'-goal.json')).read_text())
        examples.append((fixture,objects[0],goal))
    controls=[]
    def hostile(label, fixture, edit):
        _,obj,goal=next(row for row in examples if row[0]==fixture)
        obj,goal=deepcopy(obj),deepcopy(goal)
        obj['id']='hostile_t365_'+str(len(controls))
        edit(obj['value'])
        goal['alternatives'][0]['inputs'][0]['object']=obj['id']
        controls.append((label,obj,goal))
    hostile('omitted independent arithmetic goal','sampling',lambda p:p.pop('expected_goal'))
    hostile('SourceCard raw-envelope cast','sampling',lambda p:p.update(input_sort='SourceCard'))
    hostile('wrong coefficient','sampling',lambda p:p['packet'].update(coefficient='R'))
    hostile('Boolean numeric operand','sampling',lambda p:p['packet'].update(alpha=True))
    hostile('float numeric operand','sampling',lambda p:p['packet'].update(g=0.5))
    hostile('65 retained sticks exceed bounded port','sampling',lambda p:p['packet'].update(v=['1/2']*65,x=['1']*65))
    hostile('boundary metric domain','metric',lambda p:p['packet'].update(epsilon_cubed='1/3'))
    hostile('changed angular branch','metric',lambda p:p['packet'].update(phase_convention='unmarked branch'))
    hostile('Boolean angular lift','metric',lambda p:p['packet'].update(theta_lift=[0,True,2]))
    hostile('changed projective deck marking','variational',lambda p:p['packet'].update(deck_marking='projective6q walk'))
    hostile('wrong arithmetic goal','variational',lambda p:p['expected_goal'].update(entropy_prefactor='3'))
    given=[row[1] for row in examples+controls]
    native=engine(given)
    assert len(native._rules)==423 and len(native._interfaces)==435
    positive=[]
    negative=[]
    for label,obj,goal in examples+controls:
        packet=native.plan(goal, max_steps=1, max_nodes=16, max_candidates=1)
        result=native.execute(packet, goal=goal, reviewer='root postactivation finite native arithmetic control',
                              evidence='literal exact input plus independent full arithmetic and object-bound goals',
                              checker_budget=1)
        assert result['automatic_promotions']==0 and result['checker_calls']==1
        if obj['id'].startswith('hostile_'):
            assert result['certificate'] is None
            assert result['events'][0]['result']['status']=='rejected'
            negative.append(dict(label=label,status=result['status'],event=result['events'][0]['result']))
        else:
            assert result['status']=='constructed'
            arithmetic=result['result']['analysis']['result']
            assert arithmetic['arithmetic']==obj['value']['expected_goal']
            assert arithmetic['automatic_promotions']==0
            assert arithmetic['analytic_proofs_executed'] is False
            assert arithmetic['original_poly_cast'] is False
            positive.append(dict(fixture=label,status=result['status'],output_sort=arithmetic['output_sort']))
    receipt=dict(schema='Theory365InstalledFiniteNativeControls-v1',status='PASS bounded native controls',
                 automatic_promotions=0,Source_backend_instances=0,native_engine_instances=1,
                 native_rules=len(native._rules),native_interfaces=len(native._interfaces),
                 positive=positive,hostile=negative,
                 dependency_pins=[dict(path=p,sha256=sha256((ROOT/p).read_bytes()).hexdigest())
                                  for p in ('theory365-runtime-dependencies.json','apoly/theory365_services.py',
                                            'apoly/theory365_interfaces.py','apoly/theory365_ports.py')],
                 limitations=['No live current5 Source/runtime seal or CLI is checked by this native-only script.',
                              'No written analytic theorem or original-poly realization is executed.'])
    target=HERE/'native-controls-v1.json'
    if target.exists():
        raise ValueError('native receipt exists; append a separately named rerun instead of overwriting')
    target.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=receipt['status'],positive=len(positive),hostile=len(negative),Source_backend_instances=0)))


if __name__=='__main__':main()
