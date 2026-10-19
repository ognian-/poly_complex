#!/usr/bin/env python3
"""Tiny exact receiver-separation controls; advisory, with no atlas writes."""
from fractions import Fraction as Q
from pathlib import Path
import json

def det3(a):
 return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
assert 1-Q(1,2)**2==Q(3,4)
assert det3([[1,0,1],[0,1,0],[1,0,0]])==-1
controls=[
 dict(client='classical-hodge',control='C-linear availability does not certify a Q-marked target',argument='In the fixed Q-structure Q^2 inside C^2, (1,i) lies in C^2 but not Q^2. A complex linear span certificate alone has no rational-coordinate certificate.',scope='coefficient-type separator only; no claim about a particular Hodge class'),
 dict(client='categorical-kahler',control='positive diagonal data does not determine off-diagonal response',witness={'A':[[1,0],[0,1]],'B':[[1,'1/2'],['1/2',1]],'det_A':'1','det_B':'3/4'},argument='Both real symmetric matrices are positive definite and have diagonal (1,1); their off-diagonal entries differ. The named full-response identity needs off-diagonal operands.',scope='finite matrix guard; no native Kahler construction'),
 dict(client='discrete-lie',control='orbit-set collapse loses stabilizers',argument='The trivial C2 action on one point and the trivial group action on one point have identical one-point orbit sets. Their action groupoids have automorphism groups C2 and 1, so no fully faithful equivalence can identify them.',scope='groupoid guard; no claim of lattice/building realization'),
 dict(client='condensed-perfectoid',control='ordinary tensor need not commute with countable product',argument='Every element of Q tensor_Z product_n Z maps to a rational sequence with one common denominator, since a tensor is a finite sum. The sequence (1/p_n), for distinct primes p_n, has no common denominator. Thus Q tensor_Z product_n Z -> product_n Q is not surjective.',scope='algebraic hostile control only; no condensed comparison theorem'),
 dict(client='orthogonal-subfactor',control='low-degree Hankel positivity does not certify positive trace completion',moments=[1,0,1,0,0],first_Hankel_determinant=1,second_Hankel_determinant=-1,argument='The degree-one Hankel matrix is I_2, while the degree-two Hankel matrix [[1,0,1],[0,1,0],[1,0,0]] has determinant -1. The truncated positive test cannot certify a positive functional on all squares.',scope='exact finite moment guard; no subfactor existence claim')]
out={'schema':'BlindHaloGuardControls-v1','authority':'advisory independently reconstructed elementary arguments with displayed exact arithmetic','automatic_promotions':0,'controls':controls,'checks_passed':True}
Path(__file__).with_name('guard-controls-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('Five guard controls recorded; exact arithmetic passed.')
