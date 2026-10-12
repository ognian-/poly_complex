"""Bounded exact checker for the written, actual C7 x C11 construction.

The finite output never certifies an arbitrary variety or missing CM15 map.
"""
import json,sys
from fractions import Fraction

def check(q):
    required={'receiver','base','t','transport','coefficient_ring','variance','codimension'}
    if not isinstance(q,dict) or set(q)!=required:raise ValueError('exact request keys required')
    if q['receiver']!='C7xC11-relative':raise ValueError('unbound geometric receiver')
    if q['base'] not in ['Z[1/154]','Q','C','F3']:raise ValueError('base not bound to the smooth relative construction')
    if type(q['t']) is not int:raise ValueError('retained choice must be an integer')
    if q['transport'] not in ['identity','diagonal-order2-quotient']:raise ValueError('transport not geometrically bound')
    if q['coefficient_ring'] not in ['Z','Q']:raise ValueError('unreviewed coefficients')
    if q['variance']!='cohomological-pushforward' or type(q['codimension']) is not int or q['codimension']!=8:raise ValueError('dimension or variance mismatch')
    t=q['t'];z=[2+5*t,-1-3*t];degree=3*z[0]+5*z[1]
    assert degree==1
    m=1 if q['transport']=='identity' else 2
    permitted=m==1 or q['coefficient_ring']=='Q'
    return {'schema':'Theory391BoundedChowProjectorCheck-v1','automatic_promotions':0,'native_composable':False,'authority':'exact bounded coefficient/degree checker accompanying written actual-geometry proof','receiver':q['receiver'],'base':q['base'],'retained_t':t,'signed_curve_coefficients':z,'source_theta_degree':degree,'transported_polarization_degree_on_curve':m,'unnormalized_square_multiplier':m,'normalizing_coefficient':str(Fraction(1,m)) if permitted else None,'idempotent_with_requested_coefficients':permitted,'integral_Lefschetz_summand_from_this_check':m==1,'quotient_polarization_type':[1]+[2]*7 if m==2 else [1]*8,'h2_not_h14':True,'requires_written_geometry_binding':True,'original_CM15_H1_produced':False,'guard_rejection':None if permitted else 'Division by2 is not integral; the unnormalized transported correspondence squares to2Gamma.'}

def main():
    try:
        q=json.load(sys.stdin);out=check(q)
    except (ValueError,TypeError,KeyError) as e:
        json.dump({'status':'rejected','automatic_promotions':0,'reason':str(e)},sys.stdout);print();return 2
    json.dump(out,sys.stdout,sort_keys=True);print();return 0

if __name__=='__main__':raise SystemExit(main())
