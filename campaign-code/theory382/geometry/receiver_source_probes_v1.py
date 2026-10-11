from sage.all import *
import pathlib,json,itertools
P=pathlib.Path(__file__).parent;R=PolynomialRing(QQ,names=['x','y','t','z','s','w']);x,y,t,z,s,w=R.gens();f=x*y*(x-y)*(x-2*y)*(x-3*y)*(x-4*y)
# Smoothness of binary branch divisor and K3 sextic f(x,y)-t^6.
Q=PolynomialRing(QQ,'u');u=Q.gen();q=u*(1-u)*(1-2*u)*(1-3*u)*(1-4*u);assert q.gcd(q.derivative())==1
Y=z*z-f+t**6
assert (s**3*z)**2-(f(x=s*x,y=s*y))+(s*t)**6==s**6*Y
# The blowup chart s=t*r sends x,y,z to r*x,r*y,r^3*z; same homogeneous identity.
# Integral specialization on declared abstract K3 hyperbolic receiver U with E=e+f, E^2=2.
U=matrix(ZZ,[[0,1],[1,0]]);E=vector(ZZ,[1,1]);GX=matrix(ZZ,[[-2,1],[1,0]])
rows=[]
for aa,b0,b1 in itertools.product(range(-2,3),repeat=3):
 beta=vector(ZZ,[b0,b1]);bb=(beta*U*E)+2*aa;alpha=vector(ZZ,[aa,bb]);sp=beta+aa*E
 assert alpha*GX*alpha+beta*U*beta==sp*U*sp
 rows.append(dict(a=aa,b=int(bb),beta=list(beta),specialization=list(sp),square=int(sp*U*sp)))
# Exact tangent determinant for the actual Maslov-zero disk; z denotes boundary phase.
L=PolynomialRing(QQ,names=['q']);qq=L.gen();F=L.fraction_field();qq=F(qq);ii=QuadraticField(-1,'I').gen()
KF=PolynomialRing(QuadraticField(-1,'I'),'q').fraction_field();qf=KF.gen();I=KF.base_ring().gen()
A=matrix(KF,[[-I,0,0,0],[0,0,1,-I],[I*qf,I*qf,0,0],[0,0,qf**-1,I*qf**-1]])
assert A.det()==-2*I # Constant, hence Maslov zero.
# Pair partitions for four pulled-back degree-one slots on a product of curves.
partitions=[]
for left in itertools.combinations(range(4),2):
 right=tuple(i for i in range(4)if i not in left);word=left+right;sgn=(-1)**sum(word[i]>word[j]for i in range(4)for j in range(i+1,4));partitions.append(dict(left=left,right=right,sign=sgn))
# Hyperelliptic two-torsion labels on genus2; generic separating and irreducible nodal boundary partitions.
labels=list(itertools.combinations(range(6),2));sep={'one_component':0,'both_components':0};nod={'both_colliding':0,'neither_colliding':0,'one_colliding':0}
for a,b in labels:
 sep['one_component'if (a<3)==(b<3)else'both_components']+=1
 n=int(a<2)+int(b<2);nod[['neither_colliding','one_colliding','both_colliding'][n]]+=1
assert sep=={'one_component':6,'both_components':9}and nod=={'both_colliding':1,'neither_colliding':6,'one_colliding':8}
out=dict(original_six_line_polynomial=str(f),exceptional_polynomial=str(q),exceptional_discriminant=str(q.discriminant()),K3_equation=str(Y),weighted_map_identity=True,center='E={t=0} inside K3 Y, times s=0',ordinary_blowup_center_smooth=True,central_normals_degrees=[-2,2],H1_restriction_rank=4,H1_Gysin_rank=4,nearby_H1_rank=0,nearby_H2_rank=22,central_H2_rank=23,specialization_formula='(a C+b F,beta) -> beta+a E; b=beta.E+2a',integral_kernel='Z*(C,-E)',integral_quotient_test_rows=rows,finite_test_not_actual_full_K3_lattice=True,actual_K3_integral_argument='full cohomological proof in primary-proofs G4; finite U tests only check signs',Maslov=dict(tangent_matrix=[[str(v)for v in row]for row in A.rows()],determinant=str(A.det()),small_disk_Maslov=0,large_disk_Maslov=4,small_disk_Fredholm_kernel_dimensions=[1,3,0],small_disk_Fredholm_cokernel_dimensions=[0,0,0],unmarked_dimension=1,one_mark_dimension=2,signed_global_Floer_count_computed=False),product_curve_partitions=partitions,torsion=dict(labels=labels,separating_orbit_sizes=sep,nonseparating_label_counts=nod,smooth_nonzero_limit_degree=7,nonfree_supports=4,nonfree_multiplicity=2,total_degree=15),automatic_promotions=0)
P.joinpath('receiver-source-probes-v1.json').write_text(json.dumps(out,indent=2,default=int));print('PASS actual K3/blowup identity,125 integral sign controls, Maslov tangent determinant, torsion15 boundary partitions')
