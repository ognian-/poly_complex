from sage.all import *
from pathlib import Path
import json,hashlib
P=Path(__file__).parent
# Literal2540 is a parameter torsor, not a cell count.
p=json.load(open('campaign-code/theory361/period-frontier/retained-complement-maps.json'));A=matrix(ZZ,p['adapted_unimodular_cohomology_frame']);Ai=A.inverse();bounds=[0,10,40,60,84]
block=lambda i:next(b for b in range(4)if i<bounds[b+1])
allowed=[(i,j)for i in range(84)for j in range(84)if block(i)>block(j)];assert len(allowed)==2540
N=matrix(ZZ,84,84,{(i,j):(-1)**(i+j)*(1+(i+2*j)%3)for i,j in allowed});M=matrix(ZZ,84,84,{(i,j):(-1)**j*(1+(2*i+j)%2)for i,j in allowed})
assert N**4==0 and M**4==0
T=1+N;U=1+M;Ti=1-N+N**2-N**3;Ui=1-M+M**2-M**3;assert T*Ti==1 and U*Ui==1
Es=[diagonal_matrix(ZZ,[int(bounds[b]<=i<bounds[b+1])for i in range(84)])for b in range(4)]
Ps=[Ai*Ti*E*T*A for E in Es];Qs=[Ai*Ui*E*U*A for E in Es];C=Ai*Ui*T*A
assert all(C*x==y*C for x,y in zip(Ps,Qs));assert sum(Ps)==1 and all(x*x==x for x in Ps)
# Actual composition includesNM, and hence is not addition of coordinates.
assert T*U==1+N+M+N*M and N*M!=0
comm=T*U*Ti*Ui;assert comm!=1
out={'schema':'Theory389ActualFullTorsor-v1','automatic_promotions':0,'literal_receiver_correction':'2540 counts all normalized integral complement parameters on nativeH3=Z84, with blocks10,30,20,24; it is not a2540-cell mapping fibre','parameter_count':2540,'dense_nonzero_parameters_each':2540,'all_dense_projector_and_conjugacy_equations_checked':True,'nilpotence_index_bound':4,'composition':'Theta(N)Theta(M)=Theta(N+M+NM)','inverse':'I-N+N²-N³','actual_parallel_intertwiner':'C=A^-1 U^-1 T A; CP_b(T)=P_b(U)C','noncommutative_torsor':True,'commutator_rank':int((comm-1).rank()),'commutator_smith':list(map(int,(comm-1).elementary_divisors())),'dense_N':[list(map(int,r))for r in N],'dense_M':[list(map(int,r))for r in M],'native_intertwiner':[list(map(int,r))for r in C],'native_projectors':[list([list(map(int,r))for r in x])for x in Ps],'new_obstruction':'The torsor lives in cohomology degree3; zero differential gives homotopy equality=map equality. A nontrivial1215-cell ghost inducing identity oncohomology cannot be recovered from these projectors. A chain-level lift/derivedcomparison is separate data.','opposite_left_formal_Lie_comparison':'Source Cartier fibre is a derived two-term object with Fp-algebra andopposite-left action; no natural faithful map from thiscohomology torsor follows. Source tau truncation/connecting morphism must be supplied.','integer_MHS_or_geometric_sections':False}
(P/'actual-full2540-torsor-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Actual algebraic target and graph, retaining characteristic2 and all line markings.
d=json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json'));F=GF(4,'a');a=F.gen();lines=[matrix(F,[[F(str(x))for x in r]for r in m])for m in d['lines']]
J=matrix(ZZ,d['gram']);ids=d['basis_line_indices'];allgram=matrix(ZZ,27,27,lambda i,j:-1 if i==j else int(lines[i].stack(lines[j]).rank()==3));coords=allgram.matrix_from_columns(ids)*J.inverse();assert coords.denominator()==1
B=matrix(F,[[1,1,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]);assert B*B==1
images=[(m*B.transpose()).echelon_form()for m in lines]
R=PolynomialRing(F,'y',4);y=R.gens();target=y[0]**3+y[0]**2*y[1]+y[0]*y[1]**2+y[2]**3+y[3]**3
Q=PolynomialRing(F,'s,t');s,t=Q.gens()
for m in images:assert R.hom([s*m[0,j]+t*m[1,j]for j in range(4)],Q)(target)==0
# Mark target in a genuinely permuted list of actual lines, independently retainbasis.
order=list(reversed(range(27)));targetlines=[images[i]for i in order];TG=matrix(ZZ,27,27,lambda i,j:-1 if i==j else int(targetlines[i].stack(targetlines[j]).rank()==3));tids=[order.index(i)for i in ids];TJ=TG.matrix_from_rows_and_columns(tids,tids);assert TJ==J
# Isomorphism action isidentity undertransportedbasis; exhibit a nontrivialfixedtarget automorphism too.
S=matrix(F,[[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]]);lookup={tuple(m.list()):i for i,m in enumerate(lines)};perm=[lookup[tuple((m*S.transpose()).echelon_form().list())]for m in lines];Act=matrix(ZZ,[coords[perm[i]]for i in ids]);assert Act*J*Act.transpose()==J and abs(Act.det())==1
fro=matrix(ZZ,d['frobenius']);assert Act*fro==fro*Act
out={'schema':'Theory389HermitianActualGraph-v1','automatic_promotions':0,'source':'Hermitian cubicx0³+x1³+x2³+x3³=0 overF2','target_polynomial':str(target),'proper_correspondence':'Graph ofy=B S x, a projective linearF2isomorphism; B maps to written non-Fermat target andS swaps x0,x1','coordinate_map':[list(map(str,r))for r in B*S],'target_line_basis_indices':tids,'target_gram':[list(map(int,r))for r in TJ],'marked_graph_action':[list(map(int,r))for r in Act],'all27_target_containments_checked':True,'all_Picard_intersections_and_Frobenius_square_checked':True,'determinant':int(Act.det()),'discriminant':int(J.det()),'characteristic_and_dimension':[2,2],'original_characteristic3_K3_or_CM11_target_identification':False,'source_mechanism':'2610.01731 excess line intersections andfull-span pairing used on actualq2Hermitian source; new graphaction computed geometrically rather than metricinference.'}
(P/'Hermitian-actual-graph-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full2540dense torsor; actualHermitian target graph')
