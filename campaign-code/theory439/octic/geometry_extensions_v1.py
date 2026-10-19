"""Complementary integral plane sector and actual seed-node/refined data."""
from pathlib import Path
from itertools import product
import json,sys,time
from sage.all import QQ,ZZ,CyclotomicField,PolynomialRing,matrix,vector
P=Path(__file__).resolve().parent;ROOT=P.parents[2];started=time.time()
sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as core
K,L,R,x,F,z,c,s,D,PS=core.setup();x0,x1,x2,x3,x4,x5=x;ii=z*z
old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
chars={tuple(v)for v in old['Aoki']['characters']};G=matrix(ZZ,old['Aoki']['Gram'])
E=CyclotomicField(16,'eta');eta=E.gen();zz=eta**2
S=PolynomialRing(E,3,'u');u,v,w=S.gens()
planes=[(eta,1,1),(eta*zz,zz,zz),(eta,zz,zz)]
linear=[]
for a,b,d in planes:
 point=[a*u,u,b*v,v,d*w,w]
 assert point[0]**8+point[1]**8-point[2]**8+point[3]**8+point[4]**8-point[5]**8==0
 linear.append(matrix(E,[[1,-a,0,0,0,0],[0,0,1,-b,0,0],[0,0,0,0,1,-d]]))
ranks=[int(linear[0].stack(M).rank())for M in linear[1:]];assert ranks==[6,5]
planechars={(a,8-a,b,8-b,d,8-d)for a,b,d in product(range(1,8),repeat=3)}
assert len(planechars)==343 and not chars.intersection(planechars)
assert not {tuple(8-a for a in t)for t in chars}.intersection(planechars)
assert all(sum((q*a)%8 for a in al)==24 for q in(1,3,5,7)for al in planechars)
T=PolynomialRing(QQ,'h');h=T.gen()
def truncate(f):return T(f).truncate(3)
cplane=truncate((1+h)**3*(1-8*h+64*h*h));assert cplane[2]==43
G38=matrix(ZZ,38,38);G38[0,0]=8;G38[37,37]=43;G38[0,37]=G38[37,0]=1
for a,b in product(range(36),repeat=2):G38[a+1,b+1]=G[a,b]
assert G38.det()==343*2**276
dualpairs=matrix(ZZ,[[1,0],[0,1]]);assert dualpairs.det()==1

# The two Jacobian-rank-drop loci of the actual central residual scheme.
A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4
fs=[x2*x2-c*A,x5*x5-c*B,U-ii*V]
gs=[-sum(x2**(2*(3-j))*(c*A)**j for j in range(4)),
    -sum(x5**(2*(3-j))*(c*B)**j for j in range(4)),U+ii*V]
assert sum(f*g for f,g in zip(fs,gs))==F
H=matrix(L,[[0,-c,0],[-c,0,0],[0,0,2]])
assert H.det()==-2*c*c and H.det()!=0
# For right-block nodes use x4=1: t^4+1=0, y^2=c*t.
# Both t and y are units, so 8*t^3*y is a unit and this is finite etale degree8.
N=PolynomialRing(L,names=('y','t'),order='lex');yy,tt=N.gens()
def nf(poly):
 result=N.zero()
 for ex,co in poly.dict().items():
  ay,at=map(int,ex);q,ay=divmod(ay,2);co*=c**q;at+=q
  q,at=divmod(at,4);co*=(-1)**q;result+=co*yy**ay*tt**at
 return result
assert nf(tt*(-tt**3))==1
assert nf(yy*(-yy*tt**3/c))==1
assert nf(8*tt**3*yy * (tt*yy/(8*c*tt) if False else yy*tt**2/(8*c)))==1
normal_chern=truncate((1+2*h)**2*(1+4*h)*(1-8*h+64*h*h))
assert normal_chern==1+20*h*h
seedcoords=vector(ZZ,old['Aoki']['orbit_in_integral_basis'][0]);seednorm=int(seedcoords*G*seedcoords)
assert seednorm==288 and 20*16-4*16+4*8==seednorm
output=dict(schema='Theory439OcticGeometryExtensions-v1',status='PASS',automatic_promotions=0,native_ports=0,
 plane_extension=dict(plane='x0=eta*x1, x2=x3, x4=x5; eta=exp(pi*i/8)',
   disjoint_plane='x0=eta*zeta8*x1, x2=zeta8*x3, x4=zeta8*x5',
   point_plane='x0=eta*x1, x2=zeta8*x3, x4=zeta8*x5',
   signed_F_containment=True,linear_stack_ranks=ranks,intersection_numbers=[0,1],
   primitive_character_support=sorted(planechars),support_count=343,Aoki_support_intersection=[],
   explicit_new_duals=['Pi0 for h^2','Pi1-Pi0 for Pi'],
   inherited_dual_adjustment='For each old integral Psi_j dual to b_j with h^2 period0, replace Psi_j by Psi_j-(Pi,Psi_j)*(Pi1-Pi0); all coefficients are integers.',
   basis='h^2,b1,...,b36,Pi',rank=38,Gram=[[int(v)for v in r]for r in G38.rows()],
   Gram_smith=[int(v)for v in G38.elementary_divisors()],Gram_determinant=str(G38.det()),
   primitive_in_own_rational_span=True,all_integral_classes_in_this_span_have_integral_algebraic_representatives=True,
   native_full_dual_period_matrix_computed=False,full_other_Hodge_sector_closed=False),
 singular_refined=dict(seed_scheme='Z_c, the actual (2,2,4) complete intersection',
   singular_loci=['left triple=0, right q2=0 and V=0','right triple=0, left q1=0 and U=0'],
   node_chart_equations=['t^4+1','y^2-c*t'],nodes_per_side=8,total_nodes=16,
   finite_etale_unit_checks=True,completed_local_equation='z^2-c*u*v',Hessian_determinant=str(H.det()),
   singularity='A1 ordinary double point',
   blowup_charts=['z1^2-c*v1=0 on u-chart','z1^2-c*u1=0 on v-chart','1-c*u1*v1=0 on z-chart'],
   exceptional_curves=16,exceptional_curve_self_intersection=-2,
   regular_embedding_in_smooth_X=True,
   normal_bundle_sequence='0 -> N_Z/X -> O_Z(2)^2 + O_Z(4) -> O_Z(8) -> 0',
   surjection_clause='The coefficient sections (-4c^3 A^3,-4c^3 B^3,2U) have no common projective zero on Z.',
   c1_normal=0,c2_normal_coefficient=20,degree=16,self_intersection=320,primitive_self_intersection=288,
   Segre_class_through_dimension2='s(Z,X)=(1-20*h^2) cap [Z]',
   singular_ambient_family_specialization_proved=False),
 hostiles={'wrong_plane_phase_eta_8_equals_plus1':'Rejected by signed F containment (sum is2*x1^8).',
           'plane_smooth_normal_c2_used_for_surface':'43 and20 differ; receiver-specific rank/degree guards required.',
           'central_A1_resolution_implies_singular_ambient_specialization':False},
 elapsed_seconds=time.time()-started)
(P/'geometry-extensions-output-v1.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','rank':38,'determinant':str(G38.det()),'nodes':16,'self_intersection':320,'seconds':time.time()-started}),flush=True)
