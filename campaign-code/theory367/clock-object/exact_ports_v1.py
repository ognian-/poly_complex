#!/usr/bin/env python3
"""Rational finite checker proposals; root alone may bind typed native ports."""
from fractions import Fraction as F
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent
U=F(964,961)

def graph_bounds(r):
    r=F(r)
    if not 0<r<F(1,3):raise ValueError('actual noncritical graph requires 0<r<1/3')
    c2=3*r*r/(1-3*r)**2;D=1+c2/2
    return r,c2,D

def normal_order_bound(r,branch='anchored',weight_min=1,weight_max=1):
    r,c2,D=graph_bounds(r);weight_min,weight_max=map(F,(weight_min,weight_max))
    if branch not in ['anchored','uniform']:raise ValueError('literal branch choice required')
    if not 0<weight_min<=weight_max:raise ValueError('positive global selection bounds required')
    factor=3 if branch=='anchored' else 1
    M=factor*U*D*F(11,7)**3*weight_max/weight_min
    return {'input_r':str(r),'branch':branch,'branch_factor':factor,'cube_J_upper':str(U),
      'original_graph_mu_upper':str(D),'pi_upper':'22/7','square_three_phase_upper':'(11/7)^3',
      'selection_min':str(weight_min),'selection_max':str(weight_max),'order_M':str(M),
      'reference':'original weighted graph canonical crossed trace tau=omega composed E',
      'fixed_algebra':'C[C3^4], all81 displacement coefficients retained',
      'ancilla':'Any separately supplied normal state eta; output omega tensor eta',
      'analytic_state_existence_proof_separate':True,'automatic_promotions':0}

def invariant_ceiling(r):
    r,c2,D=graph_bounds(r);delta=r*r/((1+3*r)**2*(1+c2));mean2=c2*c2/4
    if mean2>=1:raise ValueError('mean bound does not certify positive weighted trial variance')
    ceiling=9*(1-delta)/(1-mean2)
    return {'r':str(r),'C_squared':str(c2),'D':str(D),'delta_r':str(delta),
      'weighted_mean_square_upper':str(mean2),'lambda_inv_lower':str(9/(D*(1+c2))),
      'lambda_inv_trial_upper':str(ceiling),'old_upper':str(9*D),
      'strict_below_flat_9':delta>mean2,'improves_old_upper':ceiling<9*D,
      'trial':'e^(6pi i theta1) minus its ORIGINAL weighted mean',
      'eigenpair_claim':False,'entropy_optimality_claim':False,'automatic_promotions':0}

def cosine_nonlumpability(r):
    r,c2,D=graph_bounds(r)
    first=1-r*r/((1+3*r)**2+3*r*r)
    second=1-r*r/((1-r)**2+3*r*r)
    assert first>second
    return {'r':str(r),'same_scalar_coordinate':'cos(2pi theta1)=1 at both points',
      'point_A':['0','0','0'],'point_B':['0','1/6','1/6'],
      'positive_geometric_generator_A':str(first),'positive_geometric_generator_B':str(second),
      'difference':str(first-second),'autonomous_scalar_heat_rejected':True,
      'fullmetric_tensors_retained':True,'automatic_promotions':0}

def compressed_shift_control():
    # Untwisted circle, frequencies{-1,0,1}; source truncation is UCP, not multiplicative.
    shift=[[0,0,0],[1,0,0],[0,1,0]]
    adj=[[shift[j][i] for j in range(3)] for i in range(3)]
    prod=[[sum(shift[i][k]*adj[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert prod==[[0,0,0],[0,1,0],[0,0,1]]
    return {'finite_frequencies':[-1,0,1],'T1':shift,'Tminus1':adj,'product':prod,
      'uncompressed_product':'1','compression_multiplicative':False,'source_receiver':'operator system, not finite quotient algebra'}

def main():
    rows=[]
    for r in [F(1,27),F(1,8)]:
        rows.append({'normal_anchored':normal_order_bound(r),'normal_uniform':normal_order_bound(r,'uniform'),
          'normal_anchored_Gaussian_wedge':normal_order_bound(r,'anchored',F(2,9),F(5,18)),
          'invariant_spectrum':invariant_ceiling(r),'cosine_hostile':cosine_nonlumpability(r)})
        assert rows[-1]['invariant_spectrum']['strict_below_flat_9']
    assert not invariant_ceiling(F(1,6))['strict_below_flat_9']
    failures=[]
    for r in [0,F(1,3),-1]:
        try:graph_bounds(r)
        except ValueError:failures.append(str(r))
        else:raise AssertionError('invalid graph accepted')
    for arg in [('missing',1,1),('uniform',0,1),('uniform',2,1)]:
        try:normal_order_bound(F(1,8),*arg)
        except ValueError:failures.append(list(map(str,arg)))
        else:raise AssertionError('invalid branch/selection guard accepted')
    out={'schema':'Theory367ClockFiniteRationalPortReceipt-v1','automatic_promotions':0,'rows':rows,
      'truncation_product_hostile':compressed_shift_control(),
      'shared_clock_phase_hostile':{'actual_joint_mass':'1/2','independent_product_mass':'1/4',
       'event':'U>1/2 and cos Arg z1>0','independent_clock_copy_required':True},
      'forced_energy_coercivity':{'mu_1_over_10':'1/10','mu_1':'1','mu_10':'1','correct_common_floor':'min(mu,1)'},
      'hard_rejections':failures,'actual_semantic_ports_registered':0,
      'proposal_status':'Finite checked rational implementation ready for root review; analytic proofs separate'}
    (HERE/'exact-port-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS exact normal-order bounds, strict invariant spectral ceilings, fullmetric cosine and finite-compression product hostiles')
    for row in rows:print(row['invariant_spectrum']['r'],row['normal_anchored']['order_M'],row['invariant_spectrum']['lambda_inv_trial_upper'])
if __name__=='__main__':main()
