#!/usr/bin/env python3
"""Changed actual receivers and hostile guards for finite K3 adapter."""
from copy import deepcopy
from pathlib import Path
import json
from integral_quotient_checker_v1 import run, Rejected
HERE=Path(__file__).resolve().parent
valid=[]
for name in ('base','changed','negative','cm-coordinate'):
 req=json.loads((HERE/'requests'/f'{name}.json').read_text());out=run(req)
 (HERE/'outputs'/f'{name}.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 valid.append(dict(name=name,status=out['status'],parameter=req['a'],mode=req['mode']))
base=json.loads((HERE/'requests/base.json').read_text())
controls=[('colliding_branch',{'a':'1'}),('zero_branch',{'a':'0'}),
 ('CM_rank_extrapolation',{'a':'3'}),('integer_j_not_sufficient',{'a':'1/3'}),
 ('order_two_not_order_four',{'generator_power':2}),('boolean_generator',{'generator_power':True}),
 ('omit_ambient_gluing',{'include_ambient_gluing':False}),
 ('wrong_lattice_scaling',{'expected_source_gram':[[0,2,0,0],[2,0,0,0],[0,0,0,6],[0,0,6,0]]}),
 ('automatic_promotion',{'automatic_promotions':1}),('boolean_promotion',{'automatic_promotions':False}),
 ('float_parameter',{'a':2.0}),('unknown_field',{'assume_rank18':True}),
 ('coordinate_mode_claims_lattice',{'mode':'fixed-resolution','expected_source_gram':[[0]*4]*4})]
hostile=[]
for name,updates in controls:
 req=deepcopy(base);req.update(updates)
 (HERE/'requests'/f'hostile-{name}.json').write_text(json.dumps(req,indent=2)+'\n')
 try: run(req)
 except Rejected as e:hostile.append(dict(name=name,rejected=True,reason=str(e)))
 else:raise AssertionError('Hostile accepted:'+name)
result=dict(schema='Theory437K3AdapterValidation-v1',status='PASS',valid=valid,hostile=hostile,
 authority='Finite adapter validation only; not independent mathematical proof review.',automatic_promotions=0)
(HERE/'validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status='PASS',changed_and_base_valid=len(valid),hostile_rejected=len(hostile))))
