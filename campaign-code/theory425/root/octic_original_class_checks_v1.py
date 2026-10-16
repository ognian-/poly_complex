"""Independent exact arithmetic companion to the written class obstruction.

This verifies necessary numerical inputs. It does not prove the inherited
geometric projector, Hodge classification, or normal-bundle argument.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

D=Path(__file__).resolve().parent
saved=json.loads((D/'octic-original-class-obstruction-output-v1.json').read_text())
numerator=[1,8,20,16];inverse=[1,-8,64]
chern=[sum(numerator[j]*inverse[k-j] for j in range(k+1))for k in range(3)]
assert chern==saved['normal_chern_coefficients']==[1,0,20]
z2=16*chern[2];primitive=z2-4*16+4*8
assert z2==saved['self_intersection']==320
assert primitive==saved['primitive_square']==288
assert primitive-32==saved['unselected_primitive_square']==256
assert primitive-Q(32*32,96)==Q(saved['outside_k1_plane_square'])==Q(832,3)
# Coordinate equations, not an inference from positive norms.
A=(1,0,0,0);v0=(1,0,1,-1);v1=(0,1,1,1)
r,s=A[0],A[1]
assert tuple(r*x+s*y for x,y in zip(v0,v1))!=A
# The retained compatible v0 and v1 satisfy their own span equations.
for r,s in [(1,0),(0,1),(2,-3)]:
    vec=tuple(r*x+s*y for x,y in zip(v0,v1))
    assert vec[2]==vec[0]+vec[1] and vec[3]==-vec[0]+vec[1]
print(json.dumps(dict(status='PASS',arithmetic_only=True,original_A_rejected=True,compatible_controls=3,automatic_promotions=0)))
