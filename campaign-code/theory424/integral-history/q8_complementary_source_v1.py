from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open(D/'q8-integral-projection-v1.json'));S=matrix(ZZ,p['unimodular_split_basis']);X=S[:,:4];T=S[:,4:];P=matrix(ZZ,p['projection_numerator']);Q=S.inverse()[4:,:]
old=json.load(open('campaign-code/theory423/integral-history/q8-primitive-detector-v1.json'));A={int(k):matrix(ZZ,v)for k,v in old['actions'].items()};B={int(k):matrix(ZZ,v)for k,v in p['complement_actions'].items()}
basis=[]
for i in range(4):
 for j in range(4):
  M=matrix(ZZ,4);M[i,j]=1;basis.append(M)
C=matrix(ZZ,[[ (B[g]*M-M*A[g])[i,j]for M in basis]for g in A for i in range(4)for j in range(4)]);h=C.right_kernel_matrix().row(0);H=matrix(ZZ,4,h);assert H!=0 and all(B[g]*H==H*A[g]for g in A)
rows=[]
for c in [0,1,2]:
 E=X+c*T*H;F=P;AA=identity_matrix(ZZ,8)-E*F;G=AA;XX=E;Y=F
 assert AA*XX==0 and G*E==0 and Y*E==1 and Y*AA==0 and F*G==0 and F*XX==1
 assert AA*G+E*Y==1 and G*AA+XX*F==1
 Aug=block_matrix([[AA,E],[F,zero_matrix(ZZ,4)]]);Inv=block_matrix([[G,XX],[Y,zero_matrix(ZZ,4)]]);assert Aug*Inv==1 and Inv*Aug==1 and abs(Aug.det())==1
 rows.append(dict(choice=c,inclusion=[list(map(int,r))for r in E],kernel_projection=[list(map(int,r))for r in E*P],image_projection=[list(map(int,r))for r in AA],augmented_determinant=int(Aug.det()),all_eight_source_identities=True))
assert rows[0]['kernel_projection']!=rows[1]['kernel_projection']
# 2*complement projection fails P2: quotient retains (Z/2)^4.
AA=2*(1-X*P);Aug=block_matrix([[AA,X],[P,zero_matrix(ZZ,4)]]);assert abs(Aug.det())==16
out=dict(schema='Theory424ActualQ8ComplementaryProjectors-v1',status='PASS',source='2610.01948 Lemma existenceGXY, exact Z-module conditions checked locally',receiver='actual original rank8 Q8 lattice with explicit primitive summand and integral complement',changed_retained_splitting=rows,intertwiner=[list(map(int,r))for r in H],hostile_nonprimitive_image_augmented_determinant=16,hostile_integral_inverse_rejected=True,conclusion='An actual source-derived family of integral complementary projectors and invertible augmented systems. Different retained equivariant sections give different projectors; no choice is discarded.',remaining='Original arithmetic geometric4-cell and period maps, compiler/Chern comparison and functorial canonical splitting remain.',automatic_promotions=0)
(D/'q8-complementary-source-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual source complementary Q8 projectors,3choices,det16hostile',flush=True)
