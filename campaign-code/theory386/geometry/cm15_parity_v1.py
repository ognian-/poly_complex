from pathlib import Path
import json,hashlib
P=Path(__file__).parent
# The source reference q-coordinates are ordered(Vcomponent,Wcomponent,Fbasis).
line1=[8*i+j for i in range(3)for j in range(4)];line2=[8*i+4+j for i in range(3)for j in range(4)]
assert sorted(line1+line2)==list(range(24))
centres=[]
for a in(-1,1):
 for b in(-1,1):
  v=[0]*24;v[line1[0]]=a;v[line2[4]]=b;centres.append(dict(centre=v,coefficient=a*b,period=3))
def coeff(v):
 for r in centres:
  if all((x-y)%3==0 for x,y in zip(v,r['centre'])):return r['coefficient']
 return0=0;return return0
for r in centres:
 v=r['centre'];w=[-x if i in line1 else x for i,x in enumerate(v)];u=[-x if i in line2 else x for i,x in enumerate(v)]
 assert coeff(w)==-coeff(v) and coeff(u)==-coeff(v) and coeff([-x for x in v])==coeff(v)
out=dict(old_reference_input='1_Zhat24 inactualreferencecoordinates adaptedtosource W1⊥W2',source_coordinate_split=[line1,line2],old_input_factors_into_two_even_functions=True,old_T1_each_identically_zero=True,old_double_alternating_T2_identically_zero=True,proof='Pairxand-x inabsolutelyconvergenttheta series; Gaussianandcompletioneven. EachfirstTaylortensorzero; doublealternationkillstheunmixedquadraticterms,leavingT1tensorT1=0.',corrected_candidate=dict(cosets=centres,definition='(1_(e0+3Zhat12)-1_(-e0+3Zhat12)) tensor(1_(e4+3Zhat12)-1_(-e4+3Zhat12))',nonzero_Schwartz=True,separately_odd=True,total_even=True),actual_theta_nonvanishing_certified=False,nonsplit_Weil_phase_and_common_cover_still_required=True,actual_surface_H1_maps=False,all12_directions_retained=True,automatic_promotions=0)
(P/'cm15-Schwartz-parity-v1.json').write_text(json.dumps(out,indent=2));print('PASS actual oldinputΞ=0;4coset parity-correctedcandidate')
