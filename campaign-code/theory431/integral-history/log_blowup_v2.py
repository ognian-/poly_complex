"""Actual CM3 H3 filtration and local logarithmic blowup residue charts."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import sys,json
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
K=matrix(QQ,json.load(open(R/'campaign-code/theory429/integral-history/translation-marking-output-v1.json'))['K']);mark=json.load(open(R/'campaign-code/theory430/integral-history/cm3-marked-transport-output-v1.json'));M=matrix(QQ,mark['matrix_M']);A84=matrix(QQ,mark['full84_matrix']);F=QuadraticField(-3,'r');r=F.gen();tau=(1+r)/2;conj=F.hom([-r]);axes=list(combinations(range(4),3))
def wedge3(a,b,c):
 mat=matrix(F,[a,b,c]);return vector(F,[(-1)**i*mat.matrix_from_columns([j for j in range(4)if j!=i]).det()for i in range(4)])
def compact_fil(M):
 a=vector(F,M.row(0))+tau*vector(F,M.row(1));b=vector(F,M.row(2))+tau*vector(F,M.row(3));abar=vector(F,list(map(conj,a)));bbar=vector(F,list(map(conj,b)));H=matrix(F,[wedge3(a,b,abar),wedge3(a,b,bbar)]).T;assert H.rank()==2 and H.augment(H.apply_map(conj)).rank()==4;return H
H=compact_fil(M);Ht=compact_fil(identity_matrix(QQ,4));S=block_matrix(F,[[-K.T],[identity_matrix(QQ,80)]]);Fil=block_matrix(F,[[H, -K.T],[zero_matrix(F,80,2),identity_matrix(F,80)]]);Filt=block_matrix(F,[[Ht,-K.T],[zero_matrix(F,80,2),identity_matrix(F,80)]]);assert Fil.rank()==82 and Fil.augment(A84.T.change_ring(F)*Filt).rank()==82
# Literal original cochain representatives of the displayed filtration.
du=C.top_dual(0);L=matrix(QQ,84,324)
for i in range(4):L[i,:]=((-1)**i*vector(QQ,324,du['torus',tuple(j for j in range(4)if j!=i)])).row()
for j in range(1,81):L[j+3,:]=vector(QQ,324,du['boundary',j]).row()
Av=matrix(QQ,324,324,lambda i,j:QQ(1)/81 if i%4==j%4 else 0);W=L[:4,:]*Av;Beta=L[4:,:]-K*W;Cfil=(H.T*W).stack(Beta.change_ring(F));assert Cfil.rank()==82 and S.denominator()==3
# Two actual blowup charts z1=u,z2=uv and z1=st,z2=s.
P=PolynomialRing(QQ,('s','t'));ss,tt=P.gens();Q=P.fraction_field();u=Q(ss*tt);v=Q(1/tt);jac=matrix(Q,[[u.derivative(ss),u.derivative(tt)],[v.derivative(ss),v.derivative(tt)]]);coef=jac.det()/(u*v);assert coef==-1/(ss*tt)
# Local log2 Cech class du/u wedge dv/v has residue dv/v on exceptional P1.
# On overlap it is -ds/s wedge dt/t, hence residue -dt/t, with exact orientation.
Gysin=matrix(ZZ,1,81,[1]*81);res=matrix(ZZ,81,80,lambda i,j:int(i==j+1)-int(i==0));assert Gysin*res==0 and res.rank()==80 and res.smith_form()[0].diagonal()[:80]==[1]*80
bad=vector(ZZ,[1]+[0]*80);assert Gysin*bad!=0
out=dict(schema='Theory431OriginalCM3LogH3-v1',status='PASS',coefficient_field='Q(sqrt(-3)) with tau=(1+sqrt(-3))/2 and positive imaginary embedding',holomorphic_oneforms=[[str(x)for x in M.row(0)+tau*M.row(1)],[str(x)for x in M.row(2)+tau*M.row(3)]],compact_F2_columns=[[str(x)for x in row]for row in H],F2_84_basis=[[str(x)for x in row]for row in Fil],actual_cochain_residue_denominator=int(Beta.denominator()),cohomology_section_denominator=int(S.denominator()),actual_cochain_F2_basis=[[str(x)for x in row]for row in Cfil],F2_dimension=82,F1_dimension=84,F3_dimension=0,W3_dimension=4,W4_dimension=84,F2_intersect_W3_dimension=2,full84_cohomology_pullback_filter_square=True,residue_section='[-K^T;I80], dual to the homology projector; denominator3 retained',local_blowup=dict(charts=['z1=u,z2=u*v','z1=s*t,z2=s'],overlap='u=s*t,v=1/t',log2_Cech_form='du/u wedge dv/v = -ds/s wedge dt/t',residue='dv/v = -dt/t',complex_Tate_normalization='Each iterated circle period is normalized by (2*pi*i)^2; original real residue orientation is opposite the chosen complex orientation.',original_difference_lift='-eta_j+eta_0 has original residues e_j-e_0'),global_Gysin_rank=1,global_residue_kernel_rank=80,single_residue_hostile='sum residues1 rejected',comparison_authority='Explicit cohomology-level Hodge filtration on actual marked cochains, conditional on admitted root429 rational MHS splitting; exact local log charts and Gysin map. This is not a global filtered logarithmic chain quasi-isomorphism.',source_mechanism='2609.19341v1 lines409-574, boundary-cone and shifted filtration bookkeeping; its curve theorem is not imported as a surface theorem.',remaining='Global Cech gluing and a filtered logarithmic chain comparison, higher multiplicative log compatibility, original95/Work2/V/C49 interfaces remain.',automatic_promotions=0)
(D/'log-blowup-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualFil2 82, log charts, residue80',flush=True)
