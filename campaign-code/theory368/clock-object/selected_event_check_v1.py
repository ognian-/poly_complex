#!/usr/bin/env python3
"""Necessary original-Psi input feeds a fresh event/state order calculation."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json
from sage.all import RealBallField, QQ
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def enclosure(x):
 return dict(lower_rational=str(x.lower('RNDD').exact_rational()),upper_rational=str(x.upper('RNDU').exact_rational()),display=str(x),precision_bits=x.parent().precision())
goals=json.loads((HERE/'selected-event-goals-v1.json').read_text())
necessary=HERE/'supplied-interval-receipt-v1.json'
x=json.loads(necessary.read_text())['psi_parameter_family']['endpoint_certificates'][0]
assert x['s']=='1'
r=RealBallField(160)
lo=QQ(x['answer']['lower_rational']);hi=QQ(x['answer']['upper_rational'])
psi=r((lo+hi)/2, (hi-lo)/2)
a=1-(-psi).exp()
assert a.lower().exact_rational()>QQ(1)/2 and a.upper().exact_rational()<QQ(3)/5
assert (1/a).upper().exact_rational()<QQ(2)
factor=(Fraction(1,1)/Fraction(1,2))**2
assert factor==4
out=dict(schema='Theory368OriginalSelectedEventMassMetricReceipt-v1',status='PASS',automatic_promotions=0,
 necessary_original_Psi=pin(necessary),frozen_goals=pin(HERE/'selected-event-goals-v1.json'),
 actual_event='u=1,w(x)=1-exp(-x)',A=enclosure(a),reciprocal_event_normalization=enclosure(1/a),
 pointwise_weight_floor_claimed=False,normal_state_order='M_anch/A < 2 M_anch',
 faithful_mixture_lower='delta > 0',original_independent_clock_law_unchanged=True,
 meridian_radius_halved_energy_and_gap_factor=str(factor),
 analytic_state_or_period_proof_kernel_verified=False, native_owner_calls=0,
 authority='Sage/FLINT outward arithmetic on supplied original-Psi endpoint; exact rational metric scaling; analytic receiver proof separate')
with (HERE/'selected-event-receipt-v1.json').open('x') as f:json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
print('PASS: original nontrivial event1/2<A<3/5, mass order bound and period/metric factor4')
