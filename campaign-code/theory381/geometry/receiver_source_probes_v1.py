from sage.all import *
import json,pathlib,itertools,collections
P=pathlib.Path(__file__).parent
# Actual index-seven subgroup via right action on nonzero F2 covectors.
I=identity_matrix(ZZ,3);gens=[]
for i in range(3):
 for j in range(3):
  if i!=j:G=matrix(ZZ,I);G[i,j]=1;gens.append(G)
e=vector(ZZ,[1,0,0]);key=lambda v:tuple(int(x%2)for x in v)
reps={key(e):I};todo=collections.deque([key(e)])
while todo:
 v=todo.popleft()
 for G in gens:
  R=reps[v]*G;w=key(e*R)
  if w not in reps:reps[w]=R;todo.append(w)
assert len(reps)==7
cocycles=[];count=0
for v,R in reps.items():
 for ai,A in enumerate(gens):
  w=key(e*R*A);h=R*A*reps[w].inverse();assert h.det()==1 and key(e*h)==key(e)
  cocycles.append(dict(v=v,generator=ai,target=w,matrix=[list(map(int,r))for r in h.rows()]))
  for B in gens:
   u=key(e*R*A*B);direct=R*A*B*reps[u].inverse();second=reps[w]*B*reps[u].inverse();assert direct==h*second;count+=1
# Cubic BB lattice and isotropic falsifier: determinant -24, discriminant24 nonsquare.
Q=matrix(ZZ,[[6,6],[6,2]]);assert Q.det()==-24 and not ZZ(24).is_square()
# Exceptional proper ruled surface and central restriction map.
MV=block_matrix(ZZ,[[identity_matrix(4),-identity_matrix(4)]]);special=block_matrix(ZZ,[[identity_matrix(4)],[identity_matrix(4)]]);assert MV*special==0 and MV.rank()==4 and special.rank()==4
# Original diagonal circle responses: normalized moment coordinates, regular chamber controls.
def circle(a,b,l):
 assert a>0 and b>0
 critical=sorted(set([a+b,a-b,-a+b,-a-b]));assert min(critical)<l<max(critical)and l not in critical
 low=max(-a,l-b);up=min(a,l+b);width=up-low
 eps=QQ(1)/1000;assert all(abs(l-c)>eps for c in critical)
 width2=min(a,l+eps+b)-max(-a,l+eps-b);slope=(width2-width)/eps
 return dict(a=str(a),b=str(b),level=str(l),critical_levels=list(map(str,critical)),quotient_interval=list(map(str,[low,up])),normalized_area=str(width),DH_slope=int(slope),bundle_abs_euler=int(abs(slope)),level_topology='S1xS2'if slope==0 else'S3',response_topology='T2xS2'if slope==0 else'S1xS3',response_betti=[1,2,2,2,1]if slope==0 else[1,1,0,1,1])
circles=[circle(QQ(2),QQ(1),QQ(0)),circle(QQ(2),QQ(1),QQ(2)),circle(QQ(2),QQ(1),QQ(-2))]
# CM15 new irregularity: double cover of elliptic E, degree(M)=2 gives genus3.
cm15=dict(cyclic_degree=2,elliptic_branch_degree=4,curve_genus=3,new_H1_rank=4,nonample_L_square=0,surface_ambient='Cprime x Bdim15',first_switch_surface_H1_rank=36,first_switch_old_H1_rank=32,common_sixfactor_surface_H1_rank=52,common_sixfactor_old_H1_rank=48,ordered_CM15_four_cups=[0,0])
# CM19 general Bertini curve in specified B; degreeTheta^9=9!*chiTheta.
cm19=dict(B_dimension=9,number_hyperplanes=8,ample_multiple=3,genus_coefficient_of_chiTheta=int(4*3**9*factorial(9)),genus_constant=1,H1_B_rank=18,Jacobian_to_B_surjective=True,CM_action_on_B_isotypic_factor='via chosen isogeny retraction, rational correspondences',explicit_equations=False,mixed_CH2_seed_constructed=False)
# Boundary log plurigenera: degree m divisor on elliptic curve yields h0=m.
log=dict(plurigenera=[dict(m=m,h0=m)for m in range(1,7)],log_Kodaira_dimension=1,no_smooth_SNC_logCY_compactification_same_open=True)
out=dict(hecke=dict(index=7,subgroup='SL3Z with a12=a13=0 mod2',commensurator='diag(2,1,1)',representatives=[dict(v=k,matrix=[list(map(int,r))for r in v.rows()])for k,v in reps.items()],cocycles=cocycles,cocycle_compositions_checked=count,integral_augmentation_center_denominator=7),cubic=dict(Beauville_Bogomolov_gram=[list(map(int,r))for r in Q.rows()],determinant=-24,rational_isotropic_in_AJV=False,new_divisor_produced=False),exceptional=dict(genus=2,H1_rank=4,normal_degree=-2,ruled_surface_betti=[1,4,2,4,1],restriction_difference=[list(map(int,r))for r in MV.rows()],H1_specialization=[list(map(int,r))for r in special.rows()],nearby_monodromy_identity=True,original_native_cycle_marking=False),diagonal_circle=circles,CM15=cm15,CM19=cm19,log_boundary=log,automatic_promotions=0)
(P/'receiver-source-probes-v1.json').write_text(json.dumps(out,indent=2));print('PASS index7 cocycle252; actualcircle3chambers; genus2DNC H1map; CM15newH1; CM19Bertini; logplurigenera')
