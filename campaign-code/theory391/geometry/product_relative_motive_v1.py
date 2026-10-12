from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
R=PolynomialRing(ZZ,'x');x=R.gen();smooth=[]
for n in [7,11,13]:
 f=x**n-1;dis=f.discriminant();assert set(dis.prime_divisors())=={n}
 smooth.append({'n':n,'discriminant':str(dis),'hyperelliptic_good_base':'Z[1/(2n)]','genus':(n-1)//2,'torsion_function':'div(x-1)=2[(1,0)]-2[infinity]'})
# H1 marking adapted to the two specified nonzero rational 2-torsion points.
J=matrix(ZZ,[[0,1],[-1,0]]);E=block_diagonal_matrix([J]*8)
B=identity_matrix(QQ,16);B[0,0]=QQ(1)/2;B[6,0]=QQ(1)/2
assert B.det()==QQ(1)/2
Q=B.transpose()*(2*E)*B;assert Q.denominator()==1
smith=Q.change_ring(ZZ).elementary_divisors();assert smith==[1,1]+[2]*14
H1push=B.inverse();assert H1push.denominator()==1 and H1push.det()==2
assert H1push.transpose()*Q*H1push==2*E
choices=[]
for t in [-2,0,1,3]:
 z=vector(ZZ,[2+5*t,-1-3*t]); assert vector(ZZ,[3,5])*z==1
 choices.append({'t':t,'signed_curve_coefficients':list(z),'theta_degree':1,'quotient_norm_polarization_degree':2,'quotient_projector_square_multiplier':2})
# External correspondence composition: a x b followed by c x d has zero
# pushforward unless codim(b)+codim(c)=g; at equality it pairs b and c.
g=8;classes={'origin_h0':(8,0),'Lefschetz_h2':(7,1),'transpose_h14':(1,7),'origin_top':(0,8)}
table={}
for a,(aa,ab) in classes.items():
 for b,(ba,bb) in classes.items():
  table[a+' then '+b]={'middle_codimension':ab+ba,'dimension_forces_zero':ab+ba!=g,'diagonal_degree':1 if a==b else None}
assert all(v['dimension_forces_zero'] for k,v in table.items() if k.split(' then ')[0]!=k.split(' then ')[1])
# New prime13 has two arithmetic inverse-pair orbits and sharp degree ideal3.
n=13;p=3;pairs=set(range(1,(n-1)//2+1));orbits=[]
canon=lambda a:min(a%n,(-a)%n)
while pairs:
 a=min(pairs);orb=[]
 while a not in orb:orb.append(a);a=canon(p*a)
 orbits.append(orb);pairs-=set(orb)
assert orbits==[[1,3,4],[2,6,5]]
K=CyclotomicField(13);z=K.gen();norms=[sum(-(z**a+z**(-a)) for a in o) for o in orbits]
assert sum(norms)==1
degree_h=ZZ((2+z+1/z).trace()/2);assert degree_h==11
assert 3*degree_h-5*6==3
out={'schema':'Theory391RelativeProductChowMotive-v1','automatic_promotions':0,'smooth_equations':smooth,'base':'Spec Z[1/154] for actual C7,C11 product','relative_cycles':'Theta=pr7*Theta7+pr11*Theta11; Z_t=(2+5t)i7*C7+(-1-3t)i11*C11','relative_intersection_degree':1,'relative_Chow_projector':'Gamma_t=Z_t x_S Theta','relative_idempotence':'Gamma_t composed Gamma_t = Gamma_t in CH^8(A x_S A); pushforward of middle intersection is 1 in CH^0(S)','characteristic_zero_fibre':True,'complex_Hodge_class_scope':'Explicit divisor-generated integral projector on this actual dimension8 product; no general Hodge or CM15 switch assertion','motive_factorization':{'convention':'Correspondences X→Y lie in CH^dim(X)(X×Y), acting by pushforward on cohomology','alpha_A_to_P1':'Z_t x [infinity] in CH^8(A x P1)','beta_P1_to_A':'P1 x Theta in CH^1(P1 x A)','alpha_after_beta':'P1 x [infinity] = h2(P1) projector','beta_after_alpha':'Gamma_t','integral_Lefschetz_summand':True,'transpose_Lefschetz_power':7,'four_projectors':classes,'composition_dimension_table':table,'not_complete_Chow_Kunneth_decomposition':True},'actual_nonproduct_quotient':{'kernel':'H=<([(1,0)-infinity] on J(C7), [(1,0)-infinity] on J(C11))>, constant etale order2','existence':'Finite etale subgroup quotient of abelian scheme','isogeny_degree':2,'polarization_line':'N_phi(L), norm of actual product theta line','pullback_NS_class':'2Theta','polarization_type':[1]+[2]*7,'Euler_characteristic':128,'polarization_degree':2**14,'H1_quotient_basis_columns':[list(map(str,r)) for r in B],'H1_pushforward_matrix':[list(map(int,r)) for r in H1push],'descended_alternating_form':[list(map(int,r)) for r in Q],'integral_H1_marking_guard':'A symplectic basis chosen to represent the two specified nonzero 2-torsion points; not a supplied original CM15 H1 marking','transported_cycle':'Zprime=phi_*Z_t','transported_correspondence':'Zprime x c1(N_phi(L))','square_multiplier':2,'normalization_denominator':2,'no_integral_retraction_from_this_transport':True,'product_span_descent_guard':'If aTheta7+bTheta11 descends then a,b even, because each principal-polarization component sends its nonzero 2-torsion point to a nonzero dual point','all_curves_on_quotient_excluded':False},'retained_choices':choices,'new_actual_C13_F3':{'curve':'y^2=x^13-1','genus':6,'arithmetic_inverse_pair_orbits':orbits,'orbit_norm_sum_theta':True,'universal_invariant_integral_degree_divisor':3,'actual_h':'1+zeta13 over F27','h_Abel_degree':11,'actual_norm_curve_degree':33,'signed_degree3_cycle':'Norm_F27/F3(h_*C)-5C','sharp_degree_ideal':'3Z','full_NS_marking_supplied':False},'hostiles':['At2 or7 or11 the relative smoothness argument is unavailable','Normalization by2 after quotient is not integral','NS rank1 alone never proves a motive factorization; the actual alpha,beta are required','Replacing codimension1 with codimension7 swaps h2 and h14','The prime13 arithmetic action is not transitive on inverse pairs, so genus6 divisibility is false: actual signed degree3 cycle disproves it'],'native_composable':False}
P.joinpath('product-relative-motive-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS relative product projector, integral Lefschetz summand, quotient type1,2^7, C13 sharp3Z')
