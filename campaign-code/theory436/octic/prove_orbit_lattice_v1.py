"""Actual orbit lattice and relative saturation certificate, source-normalized."""
from sage.all import ZZ, QQ, matrix, vector, prod
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json, time
import orbit_core_v1 as core

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];started=time.time()
K,L,R,x,F,z,c,s,D,PS=core.setup()
chS,v0S=core.terms('S');chA,v0A=core.terms('Z_c')
wS,vS=core.orbit('S');wA,vA=core.orbit('Z_c')
GS=matrix(ZZ,core.gram(vS,chS));GA=matrix(ZZ,core.gram(vA,chA))
assert len(wS)==16 and len(wA)==128 and GS.rank()==8 and GA.rank()==36
assert set(GS.list())=={-1024,0,1024}
# Pick actual positive-or-negative representatives of the eight orthogonal lines.
selected=[]
for i in range(len(wS)):
    if all(GS[i,j]==0 for j in selected):selected.append(i)
assert len(selected)==8 and GS.matrix_from_rows_and_columns(selected,selected)==1024*matrix.identity(ZZ,8)
Scoords=matrix(ZZ,[[GS[i,j]//1024 for j in selected]for i in range(len(wS))])
assert Scoords*GS.matrix_from_rows_and_columns(selected,selected)*Scoords.transpose()==GS
assert all(sum(abs(a)for a in row)==1 for row in Scoords.rows())
MA=matrix(ZZ,[core.flatten(v)/1024 for v in vA]);HA,UA=MA.hermite_form(transformation=True,include_zero_rows=False)
assert UA*MA==HA and HA.rank()==36
LA=HA.row_module();coordsA=matrix(ZZ,[LA.coordinate_vector(v)for v in MA.rows()]);assert coordsA*HA==MA
print('PASS source-normalized full orbit and integral Aoki basis',flush=True)
ixA={a:i for i,a in enumerate(chA)}
MS=matrix(ZZ,len(vS),len(chA)*8)
for j,a in enumerate(chS):
    for k in range(8):MS.set_column(8*ixA[a]+k,matrix(ZZ,[core.flatten(v)/1024 for v in vS]).column(8*j+k))
assert all(row in LA for row in MS.rows())
embedS=matrix(ZZ,[LA.coordinate_vector(MS.row(i))for i in selected]);assert embedS*HA==MS.matrix_from_rows(selected)
outside=[8*i+j for i,a in enumerate(chA)if a not in chS for j in range(8)]
inside=[8*i+j for i,a in enumerate(chA)if a in chS for j in range(8)]
kernel=HA.matrix_from_columns(outside).left_kernel().basis_matrix()
assert kernel.nrows()==8 and kernel*HA.matrix_from_columns(outside)==0
E=kernel.row_module();Smod=embedS.row_module();assert E==Smod
transition=matrix(ZZ,[E.coordinate_vector(v)for v in embedS.rows()]);assert abs(transition.det())==1
# This is the integral intersection in the explicitly generated Aoki lattice;
# no Betti-lattice identification or ambient saturation is used.
other=HA.matrix_from_columns(inside).left_kernel().basis_matrix()
glue=matrix(ZZ,list(embedS.rows())+list(other.rows()))
glue_index=abs(glue.det());assert glue.rank()==36
GAbasis=matrix(ZZ,UA*GA*UA.transpose())
assert coordsA*GAbasis*coordsA.transpose()==GA
Gother=other*GAbasis*other.transpose()
assert embedS*GAbasis*other.transpose()==0
assert GAbasis.det()*glue_index**2==(1024**8)*Gother.det()
print('PASS exact integral intersection; index1 in Aoki subspace',flush=True)
# Actual four residuals in the Chow relation are explicit members of this orbit.
rowsA={tuple(v):i for i,v in enumerate(vA)};roots=[c,-c,z*z*c,-z*z*c];root_rows=[]
x0,x1,x2,x3,x4,x5=x;A=x0*x1;B=x3*x4
for cc in roots:
    tt=cc*cc/s
    P=2048*cc*cc*tt*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4+cc*A*x2**2+cc*cc*A*A)*(x5**4+cc*B*x5**2+cc*cc*B*B)
    vec=vector(L,[P.monomial_coefficient(prod(q**(a-1)for q,a in zip(x,alpha)))for alpha in chA])
    j=rowsA[tuple(vec)];root_rows.append(j)
assert MS.row(0)==-sum((MA.row(j)for j in root_rows),vector(ZZ,MA.ncols()))
# Full cycles plus h^2 are h^2 orthogonal-summed with primitive orbit modules.
fullS=matrix.block_diagonal(matrix(ZZ,[[8]]),1024*matrix.identity(ZZ,8))
fullA=matrix.block_diagonal(matrix(ZZ,[[8]]),GAbasis)
pins=[]
for path in ['orbit_core_v1.py','prove_orbit_lattice_v1.py']:
    p=HERE/path;raw=p.read_bytes();pins.append({'path':str(p.relative_to(ROOT)),'sha256':sha256(raw).hexdigest(),'bytes':len(raw)})
out={
 'schema':'Theory436OcticActualOrbitLattice-v1','status':'PASS','automatic_promotions':0,'atlas_mutations':0,
 'receiver':core.RECEIVER,'field_model':core.FIELD_MODEL,'Omega':core.OMEGA,
 'source_formula':'primitive intersection = -coeff_socle(P_delta*P_mu)/8^7, P_delta is sum of interleaved CI determinants; S has P_S=-4Q_S',
 'projective_diagonal_group_order':32768,
 'S':{'distinct_primitive_classes':16,'rank':8,'characters':chS,'phases':wS,'basis_orbit_indices':selected,'basis_phases':[wS[i]for i in selected],'all_orbit_coordinates':core.as_int_rows(Scoords),'Gram':core.as_int_rows(1024*matrix.identity(ZZ,8)),'smith':[1024]*8,'determinant':str(1024**8),'gram_histogram':{str(k):v for k,v in Counter(GS.list()).items()},'actual_cycle_basis':'g_w^*[S]-16h^2; eight chosen opposite-pair representatives'},
 'Aoki':{'distinct_primitive_classes':128,'rank':36,'characters':chA,'phases':wA,'primitive_seed':'[Z_c]-2h^2','orbit_matrix_divisor':1024,'coefficient_basis':'c^j*zeta8^k, j=0,1 then k=0,1,2,3 for each ordered character','orbit_coefficient_matrix':core.as_int_rows(MA),'integral_basis_coefficients':core.as_int_rows(HA),'integral_basis_in_orbit_generators':core.as_int_rows(UA),'orbit_in_integral_basis':core.as_int_rows(coordsA),'Gram':core.as_int_rows(GAbasis),'smith':list(map(int,GAbasis.elementary_divisors())),'determinant':str(GAbasis.det()),'four_residual_orbit_indices':root_rows,'four_residual_phases':[wA[i]for i in root_rows]},
 'relative_saturation':{'S_basis_in_Aoki_basis':core.as_int_rows(embedS),'outside_character_columns':outside,'saturated_integer_kernel_basis':core.as_int_rows(kernel),'S_to_kernel_unimodular_matrix':core.as_int_rows(transition),'inclusion_smith':[1]*8,'index':1,'theorem':'L_S = L_A intersect (L_S tensor Q); L_S is primitive in the explicit actual Aoki residual orbit lattice L_A, and in Z*h^2 + L_A.','orthogonal_complement_rank':28,'orthogonal_complement_basis_in_Aoki':core.as_int_rows(other),'orthogonal_complement_Gram':core.as_int_rows(Gother),'orthogonal_complement_smith':list(map(int,Gother.elementary_divisors())),'orthogonal_sum_index_in_Aoki':str(glue_index)},
 'with_hyperplane':{'S_plus_h_rank':9,'S_plus_h_Gram':core.as_int_rows(fullS),'S_plus_h_smith':list(map(int,fullS.elementary_divisors())),'Aoki_plus_h_rank':37,'Aoki_plus_h_smith':list(map(int,fullA.elementary_divisors()))},
 'proof_certificates':['U_A M_A = H_A','C_A H_A = M_A','S_basis_in_Aoki H_A = selected S coefficient rows','integer kernel of all outside-character columns equals S image via unimodular transition','Gram reconstructed on all128 generators from basis','S primitive is minus the four actual residual primitive classes'],
 'nonclaims':['Ambient primitive saturation in H4(X,Z) is unknown','128 counts distinct primitive classes; no count of distinct surface schemes is inferred','No original24 marking of unpermuted S','No new algebraicity theorem for Aoki standard characters','Written/source-computational result is not native composition or a Lean proof'],
 'dependencies':pins,'elapsed_seconds':time.time()-started,
}
p=HERE/'orbit-lattice-output-v1.json'
with p.open('x')as fh:json.dump(out,fh,indent=2);fh.write('\n')
print(json.dumps({'status':'PASS','S_rank':8,'Aoki_rank':36,'S_relative_index':1,'Aoki_det':str(GAbasis.det()),'orthogonal_gluing_index':str(glue_index),'output':str(p)}),flush=True)
