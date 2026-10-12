"""New finite filtered receiver and common-event prior probes; never a prismatic producer."""
from pathlib import Path
from fractions import Fraction
import json,gzip,hashlib,datetime
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing
D=Path(__file__).resolve().parent
# Fresh literal source reads: digest whole file and retain exact addressed lines.
old=json.load(gzip.open('campaign-code/theory386/integral-history/source-exact-reads-v1.json.gz','rt'))
reads=[]
for row in old:
 spans=[]
 for s in row['spans']:
  p=Path(s['path']);data=p.read_bytes();lines=data.decode().splitlines();text='\n'.join(lines[s['start_line']-1:s['end_line']])
  spans.append(dict(path=str(p),start_line=s['start_line'],end_line=s['end_line'],purpose=s['purpose'],sha256=hashlib.sha256(data).hexdigest(),text=text,fresh_read_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),same_exact_source_version=hashlib.sha256(data).hexdigest()==s['sha256']))
 reads.append(dict(ordinal=row['ordinal'],commitment_id=row['commitment_id'],spans=spans))
(D/'source-exact-reads-v1.json.gz').write_bytes(gzip.compress(json.dumps(reads).encode(),mtime=0))
# A marked finite CW producer: two loops u,v and attaching words u^3, u v^3.
# Its cellular d2 is D1; its two-step filtration is non-split integrally.
R=PolynomialRing(ZZ,'t');t=R.gen();Dt=matrix(R,[[3,t],[0,3]])
spec=[]
for value in (0,1,3,9):
 A=matrix(ZZ,Dt(t=value));S,U,V=A.smith_form();assert U*A*V==S
 spec.append(dict(t=value,matrix=[list(r)for r in A],smith=[int(S[i,i])for i in range(2)],determinant=int(A.det()),minor_ideal_generator=int(A.list()[0].gcd(*A.list()[1:])) if False else int(__import__('functools').reduce(__import__('math').gcd,A.list()))))
assert spec[0]['smith']==[3,3] and spec[1]['smith']==[1,9]
# Explicit filtration zigzag: x has filtration0, a,b filtration1, z filtration2.
# d x=3b and d a=b+3z. Subtract3a to expose d2[x]=-9z.
Z=matrix(ZZ,[[3,1],[0,3]]);cycle=vector(ZZ,[1,-3]);assert Z*cycle==vector(ZZ,[0,-9])
# Exact derived multiplication-by3 cone on Z/9: its two cohomology groups Z/3.
# Degree -1,0,1 differential (9,-3) and (3,9), with signs chosen to square zero.
dminus=matrix(ZZ,2,1,[9,-3]);dzero=matrix(ZZ,1,2,[3,9]);assert dzero*dminus==0
ker=dzero.right_kernel_matrix();coords=ker.row_module().coordinate_vector(dminus.column(0));assert abs(coords[0])==3
assert __import__('math').gcd(*list(dzero.list()))==3
# A strictness defect is visible before localization, and is not repaired retroactively.
# F1 source=3Z, target=9Z under f=3: f(F1)=9Z=im(f) cap F1, strict;
# under f=1: f(F1)=3Z not subset9Z, not even filtered. A true nonstrict map
# uses F1 source=9Z,target=3Z, f=3: intersection=3Z, image27Z, defect Z/9.
filtered=dict(source_F1=9,target_F1=3,map=3,image_F1=27,image_intersect_F1=3,strictness_defect='Z/9',after_inverting3_defect=0)
# Two-column prior from the source Jacobian: alpha in(-1,1)^2, J=1-alpha0^2.
# Same event E={alpha0>1/2,alpha1<0}; retain event probabilities and kernels.
P=PolynomialRing(QQ,'a');a=P.gen();J=1-a*a
def integ(f,l,r):return f.integral()(r)-f.integral()(l)
massU=QQ(1)/8;normal=2*integ(J,-1,1);massJ=integ(J,QQ(1)/2,1)/normal
meanU=QQ(3)/4;meanJ=integ(a*J,QQ(1)/2,1)/integ(J,QQ(1)/2,1)
assert massJ==QQ(5)/64 and meanJ==QQ(27)/40 and meanJ!=meanU
# Actual rank-two Fermat chart on x^4+y^4+z^4=1: z=(1-x^4-y^4)^(1/4),
# its graph-volume J^2=1+(x^6+y^6)/(1-x^4-y^4)^(3/2), varies even on a small common cube.
fermat_points=[]
for x,y in [(QQ(0),QQ(0)),(QQ(1)/4,QQ(0)),(QQ(1)/4,QQ(1)/4)]:
 rem=1-x**4-y**4;assert rem>0
 fermat_points.append(dict(x=str(x),y=str(y),z_fourth=str(rem),graph_jacobian_squared={'constant':'1','numerator':str(x**6+y**6),'denominator_base':str(rem),'denominator_power':'3/2'}))
out=dict(schema='Theory387FiniteFilteredPriorSource-v1',source_read_count=len(reads),filtered_CW={'loops':['u','v'],'two_cell_words':[['u','u','u'],['u','v','v','v']],'Rees_differential':str(Dt),'specializations':spec,'filtration1_source_and_target':'first coordinate','associated_graded':['3','3'],'nonsplit_specialization':'coker D(1)=Z/9, whereas coker grD=(Z/3)^2','geometric_prismatic_guard':'This is an actual finite CW/Rees complex, with no supplied Frobenius-semilinear Nygaard comparison, perfectoid tower or solid-limit map.'},incoming_d2={'filtered_differential':[list(r)for r in Z],'filtration_source':[0,1],'filtration_target':[1,2],'zigzag_lift':list(cycle),'d2':'-9','source_E2':'Z','target_E2':'Z','target_E3':'Z/9','source_E3_kernel':0,'source20_guard':'An incoming differential contributes its cokernel at the target; the source paper sentence naming the target a kernel cannot type-check. This local CW computation does not compute the original SL2 spectral sequence.'},derived_cone={'d_minus1':[list(r)for r in dminus],'d0':[list(r)for r in dzero],'kernel_basis':[list(r)for r in ker],'image_coordinates':list(coords),'H0':'Z/3','H1':'Z/3','Euler_length':0,'both_lengths':[1,1]},filtered_localization=filtered,common_event_prior={'source_domain':'(-1,1)^2','event':'alpha0>1/2 and alpha1<0','source_jacobian':'1-alpha0^2','uniform_event_mass':str(massU),'volume_event_mass':str(massJ),'uniform_conditional_mean_alpha0':str(meanU),'volume_conditional_mean_alpha0':str(meanJ),'conditional_densities_on_event':['8/4=2','(1-alpha0^2)/(5/24)'],'rank_two_Fermat_chart':fermat_points,'original_prior_guard':'The source correlation cube and this genuine Fermat chart remain distinct from the original full Fermat prior/global recorder clock; the actual selected recorder event has mass12/49. No equality of these measures is asserted.'},automatic_promotions=0)
(D/'filtered-prior-source-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('fresh sources',len(reads),'non-split Rees Smith',[x['smith']for x in spec],'prior',massU,massJ,meanU,meanJ)
