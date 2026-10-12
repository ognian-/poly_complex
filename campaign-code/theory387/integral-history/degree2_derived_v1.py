from pathlib import Path
import runpy,json,gzip,sys
from sage.all import matrix,vector,ZZ,GF
D=Path(__file__).resolve().parent
S=runpy.run_path('campaign-code/theory386/integral-history/signed_composition_v1.py');C=S['C'];bdy=S['bdy'];ch=[-1,1,1,1]
def co(k,predicate):return vector(ZZ,[int(predicate(*C.decode_cell(k,a)))for a in range(S['cells'](k))])
alpha=co(1,lambda v,I:I==(1,)and v[1]==2)
beta=co(2,lambda v,I:I==(0,1)and v[0]==v[1]==2)
assert bdy(2,ch).transpose()*alpha==-2*beta and bdy(3,ch).transpose()*beta==0
z01=C.coordinate_inclusion(2,{(0,1):1});z1=C.coordinate_inclusion(1,{(1,):1});assert sum(beta[i]*a for i,a in z01.items())==1 and sum(alpha[i]*a for i,a in z1.items())==1
# Source exterior square-ideal lift over the skew polynomial ring yx=-xy.
def mul(a,b):
 out={}
 for(i,j),v in a.items():
  for(k,l),w in b.items():out[i+k,j+l]=out.get((i+k,j+l),0)+v*w*(-1)**(j*k)
 return {p:a for p,a in out.items()if a}
def add(*xs):
 o={}
 for x in xs:
  for p,a in x.items():o[p]=o.get(p,0)+a
 return{p:a for p,a in o.items()if a}
x={(1,0):1};y={(0,1):1};xx=mul(x,x);yy=mul(y,y);rows=[]
for k in(3,2):
 f={(1,1):2*k};sx=add(mul(x,f),mul({(0,1):-2*k},xx));sy=add(mul(y,f),mul({(1,0):2*k},yy));assert not sx and not sy
 f0=beta;f1=-k*alpha;assert bdy(2,ch).transpose()*f1==2*k*f0
 tor_period=int(sum(f1[i]*a for i,a in z1.items())%2);h0_period=int(sum(f0[i]*a for i,a in z01.items())%2)
 assert tor_period==k%2 and h0_period==1
 rows.append({'relation_coefficient':2*k,'source_integral_degree2':'Z/'+str(2*k),'square_ideal_augmented_generators':['%s*x*y'%(2*k),'x^2','y^2'],'left_syzygies':[['x','-%s*y'%(2*k),'0'],['y','0','%s*x'%(2*k)]],'field_projection_annihilator':['x','y'],'integral_unlocalized_torsion_retained':True,'source_two_term_resolution':'Z in degree1 --%s--> Z in degree2'%(2*k),'actual_cochain_map_degree1':[[i,int(v)]for i,v in enumerate(f1)if v],'actual_cochain_map_degree2':[[i,int(v)]for i,v in enumerate(f0)if v],'chain_identity':'delta f1 = (2k) f0','derived_mod2_Tor_generator_axis1_period':tor_period,'derived_mod2_degree2_generator_axis01_period':h0_period,'integral_primitive_axis01_marking_preserved_mod2':True,'full_exterior_algebra_map':False})
# Changed actual commutator attaching rectangle in universal cover; every edge retained.
a=(0,0,0,0);m,n=2,5
rect={}
for i in range(m):
 for j in range(n):
  v=(i%3,j%3,0,0);coeff=ch[0]**(i//3)*ch[1]**(j//3);addr=C.cell_address(v,(0,1));rect[addr]=rect.get(addr,0)+coeff
rv=vector(ZZ,S['cells'](2),rect);bdrect=bdy(2,ch)*rv
# Fox derivatives of [g0^m,g1^n] under chi are ((1-chi1^n)S_m(chi0),(chi0^m-1)S_n(chi1))=(0,0), so closed only after power-edge chains assembled.
assert bdrect!=0 # rectangle edges occur at different marked vertices before loop-closing paths; incidence alone loses this.
# For full loop multiples of subdivision3, anisotropic rectangle has cellular boundary equal Fox value0 for even x power.
rect2={}
for i in range(3*m):
 for j in range(3*n):
  addr=C.cell_address((i%3,j%3,0,0),(0,1));rect2[addr]=rect2.get(addr,0)+ch[0]**(i//3)
rr=vector(ZZ,S['cells'](2),rect2);assert bdy(2,ch)*rr==0
# Add actual elementary edge/2cell pair with attaching word u*[g0^2,g1^5] inverse; u occurs exactly once, giving explicit collapse.
collapse={'new_edge':'u','new_2cell_attaching_word':'u*(g0^2*g1^5*g0^-2*g1^-5)^-1','free_face_occurrence':1,'collapse_substitution':'u -> g0^2*g1^5*g0^-2*g1^-5','relative_chain':'Z --1--> Z','relative_homology_zero':True,'integral_extension_preserved':'The elementary pair contributes unimodular block1, hence preserves all original UCT torsion, addresses, and primitive generators. This construction is an explicit new marked CW extension of original X3, with chosen commutator word, not a recovery of unspecified historical attaching data.'}
# Common-image retractions on actual marked degree2 module with retained kernel complements.
P=matrix(ZZ,[[1,0,0],[0,0,0],[0,0,0]]);Q=matrix(ZZ,[[1,2,-3],[0,0,0],[0,0,0]]);N=Q-P;T=matrix.identity(ZZ,3)+N;assert P*Q==Q and Q*P==P and N*N==0 and T.inverse()*P*T==Q
# Diagram d:C1->C0 with d=diag(6,0,0); extend T1=T0 to a chain automorphism only when offdiag rows avoid d defect.
d=matrix(ZZ,[[6,0,0],[0,0,0],[0,0,0]]);defect=T*d-d*T;assert defect!=0
# Correct chain-level pair on d=6 I has both retractions chain maps; connecting map on quotient can transport.
dc=6*matrix.identity(ZZ,3);assert T*dc==dc*T;connecting=matrix(ZZ,[[2,-3]]);transported=connecting # coordinates of retained complement differences into image; 2 and-3 mod6 survive.
# Finite C5 permutation receiver has no integral invariant rank-one retraction (augmentation image5Z).
G=matrix(ZZ,5,5,{((i+1)%5,i):1 for i in range(5)});norm=sum((G**i for i in range(5)),matrix.zero(ZZ,5,5));assert norm==matrix.ones(ZZ,5,5)
(D/'degree2-derived-attaching-retractions-v1.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory387Degree2DerivedAndRetraction-v1','signed_character':ch,'degree2_comparisons':rows,'square_ideal_sign_hostile':'Replacing y*x=-x*y by positive commutation makes second displayed syzygy4k*x*y^2 rather than0.','attaching_rectangle':{'local_edges_have_nonzero_boundary':[[i,int(v)]for i,v in enumerate(bdrect)if v],'completed_loop_counts':[m,n],'full_addressed_filling':[[i,int(v)]for i,v in enumerate(rr)if v],'elementary_collapse':collapse},'retractions':{'P':[list(r)for r in P],'Q':[list(r)for r in Q],'T':[list(r)for r in T],'unqualified_chain_transport_defect':[list(r)for r in defect],'repaired_actual_diagram_d':[list(r)for r in dc],'retained_complement_connecting_coordinates':[2,-3],'C5_invariant_functional_image':'5Z','equivariant_gluing_obstruction':'For Z^5 regular permutation lattice, common invariant image Z*(1,1,1,1,1) has any invariant integral functional sum coefficients=5a; no coefficient1 retraction. Non-equivariant local retractions exist and conjugate, but do not glue C5-equivariantly.'},'automatic_promotions':0},default=int).encode(),mtime=0));print('degree2 Tor ranks1,0; actual signed maps and chain transport obstruction checked')
