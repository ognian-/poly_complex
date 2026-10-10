from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import sys,json,hashlib
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P
from sage.all import matrix,ZZ
# New integral left-exterior presentation with explicit signed syzygy.
masks=list(range(4))
def wedge(a,b):
 if a&b:return None,0
 parity=sum(1for i in range(2)if a>>i&1for j in range(2)if b>>j&1and i>j)
 return a|b,(-1)**parity
cols=[]
for lead,weight in [(1,2),(2,7)]:
 for b in masks:
  target,sign=wedge(lead,b);col=[0]*4
  if sign:col[target]=weight*sign
  cols.append(col)
M=matrix(ZZ,4,8,lambda i,j:cols[j][i]);D=M.smith_form()[0];smith=[int(abs(D[i,i]))for i in range(4)if D[i,i]]
assert smith==[1,1,14]
# Leftcoefficients2e1(7e2)+7e2(2e1)=0; reversing one product changes result28e12.
correct=2*7*wedge(1,2)[1]+7*2*wedge(2,1)[1];wrong=2*7*wedge(1,2)[1]+7*2*wedge(1,2)[1];assert correct==0 and wrong==28
# New thickness-sensitive uppertriangular finiteDVR specialization atp7.
def valuation(n,p):
 k=0
 while n and n%p==0:n//=p;k+=1
 return k
specials=[]
for ax,ay in [(1,2),(2,1)]:
 x,y=7**ax,7**ay;A=matrix(ZZ,[[x**4,7*x*y],[0,y**3]]);ss=A.smith_form()[0];vs=[valuation(ss[i,i],7)for i in range(2)];assert sum(vs)==4*ax+3*ay
 specials.append(dict(x_power=ax,y_power=ay,Smith_valuation=vs,total_length=sum(vs),horizontal_multiplicities=[4,3],generic_vertical_cokernel=False))
assert [z['Smith_valuation']for z in specials]==[[4,6],[3,8]]
# Oddthreshold source mechanism protects signedcoordinate identifications,
# but is nonlinear on the actualnative Work2 additive period constraints.
row=json.load(open(O/'native-closed-four-phase-receipt-v1.json'))['profiles'][0]
f={a:Q(v)for a,v in row['input_f']};maxnorm=max(abs(v)for v in f.values());z={a:v/maxnorm for a,v in f.items()}
assert all(P.periods(z)['attachment',v]==0for v in range(81))
t=Q(1,2);threshold={a:(1if v>=t else -1if v<=-t else 0)for a,v in z.items()};threshold={a:v for a,v in threshold.items()if v}
nonzero=[dict(star=v,period=str(P.periods(threshold)['attachment',v]))for v in range(81)if P.periods(threshold)['attachment',v]];assert nonzero
# Nearestinteger right-tie section: exactZ-equivariance and necessary oddness failure.
def nearest(t):t=Q(t)+Q(1,2);return t.numerator//t.denominator
for t in [Q(-7,2),Q(-1,2),Q(1,2),Q(11,3)]:
 for n in range(-5,6):assert nearest(t+n)==nearest(t)+n
assert nearest(Q(1,2))==1 and nearest(Q(-1,2))==0
# New quantitativefilling guard at actualintegerlattice2Z x7Z.
bad_delta=[Q(1),Q(0)];assert bad_delta[0].denominator==1 and bad_delta[0]%2!=0
out=dict(schema='Theory371NewExactSourceCrosslineControls-v1',status='PASS',automatic_promotions=0,integral_exterior=dict(coefficient_ring='Λ_Z(e1,e2)',map='E²→E:(u,v)↦2e1u+7e2v',Smith_nonzero=smith,free_cokernel_rank=1,kernel_rank=5,signed_syzygy=correct,reversed_one_product=wrong,guard='FieldSchreyer recipes lose the actualZ/14cokernel torsion; retain coefficients/order.'),finite_minor_specializations=dict(differential='[[x^4,7xy],[0,y^3]] overZ7[[x,y]]',specials=specials,nonsplit_offdiagonal='7xy notin(x^4,y^3)',missing='ActualA_inf/Wittcoefficient transition,filteredperfectionandstrictness tower remain unsupplied.'),threshold_hostile=dict(source='2609.16765v1 lem:signed-integrality',threshold='1/2',input_profile=0,input_norm_scaling=str(maxnorm),all81input_star_periods_zero=True,nonzero_output_star_periods=nonzero,conclusion='Oddthreshold preserves order/sign/copy coordinate constraints, not additiveWork2cycle periods. No unguarded integralpolytope transfer to native84period constraints.'),retained_nearest_integer_section=dict(section='N(t)=floor(t+1/2)',Borel=True,Z_equivariant=True,continuous=False,odd=False,half_tie_values=dict(positive=1,negative=0),proof='A continuousR→Z map isconstant andcannotbeZ-equivariant. Z-equivariance at1/2 givesN(-1/2)=N(1/2)-1, whileoddness gives=-N(1/2), forcing2N(1/2)=1. Thus bothsymmetries cannotcoexistgloballywithoutretainedties.',global_radius_invariant='BothnearestintegersgiveequalWork2radius; actualintegerproducerdiffers.'),integral_filling_hostile=dict(integer_coboundary=[1,0],integer_coboundary_lattice='2Z×7Z',in_lattice=False,guard='Integral-valued coboundaryalone doesnotgive anintegralpreimage.'),full_parents_closed=False)
(O/'new-source-crossline-controls-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',exterior_Smith=smith,threshold_bad_stars=len(nonzero),specializations=specials)))
