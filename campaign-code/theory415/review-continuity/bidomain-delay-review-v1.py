"""Independent scalar and short-time control; no root or primary replay."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from math import factorial, comb
from itertools import product
import json,sys
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p='campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'
j=json.loads((R/p).read_text()); B=[[Q(v) for v in r]for r in j['bidomain_matrix']]
assert len(B)==81 and all(len(r)==81 for r in B)
assert all(B[i][k]==B[k][i]for i in range(81)for k in range(81))
assert all(sum(r)==0 for r in B)
b=B[0][4];assert b>0
# Compare the named actual boundary with an independently addressed product graph.
sys.path.insert(0,str(R/'apoly'));import theory345_overlap as actual
vertices=list(product(range(3),repeat=4)); index={v:i for i,v in enumerate(vertices)}
for i,v in enumerate(vertices):
 for axis in range(4):
  w=list(v);w[axis]=(w[axis]+1)%3
  expected={i:-1,index[tuple(w)]:1}
  assert actual.boundary(1,{4*i+axis:1})==expected
# Tensor sum of four K3 Laplacians gives exact gap and norm.
spectrum={3*k:comb(4,k)*2**k for k in range(5)}
assert sum(spectrum.values())==81
# Changed scalar time 10/3 gives exponent5, distinct from all primary cases.
t=Q(10,3); exponent=Q(3,2)*t
S=sum(exponent**k/Q(factorial(k))for k in range(13));assert S>80
alpha_bound=80/S; floor=(1-alpha_bound)/81
assert 0<alpha_bound<1 and floor>0
# Min-energy choice y=x yields 0<=B<=Le<=12I.
# PSD scalar remainder bound e^-x-1+x <=x^2/2 gives norm remainder<=72t^2.
t0=b/144; hostile_bound=-t0*b+72*t0*t0
assert hostile_bound==-b*b/288 and hostile_bound<0
out=dict(schema='Theory415IndependentBidomainDelayReviewChecks-v1',status='PASS',pins=[pin(p),pin('apoly/theory345_overlap.py'),pin('campaign-code/theory415/root/bidomain-delay/derivation-v1.md'),pin('campaign-code/theory415/root/bidomain-delay/probe-output-v1.json'),pin(str(Path(__file__).relative_to(R)))],actual_boundary_edges_checked=324,independent_product_graph_spectrum=spectrum,actual_B_symmetry_and_constant_kernel_checked=True,changed_time=str(t),changed_exponent=str(exponent),rational_exp_lower=str(S),strict_entropy_contraction_upper=str(alpha_bound),strict_entry_lower=str(floor),positive_offdiagonal=str(b),explicit_short_time=str(t0),strict_negative_heat_entry_upper=str(hostile_bound),short_time_remainder_justification='0 <= B <= Le <= 12 I; scalar Taylor remainder gives ||e^-tB-I+tB|| <= 72 t^2',independent_matrix_exponential_computed=False,minimum_energy_identity_is_reviewed_input=True,all_time_Markov=False,instantaneous_entropy=False,physical_clock_comparison=False,new_whole_binding_closures=0,protected_source_credit=0,automatic_promotions=0)
(O/'bidomain-delay-review-checks-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k]for k in ('status','changed_time','strict_entropy_contraction_upper','strict_entry_lower','explicit_short_time','strict_negative_heat_entry_upper')},indent=2))
