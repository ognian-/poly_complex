from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;data=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));V=[matrix(QQ,x)for x in data['full_lattice_vertices']];u=identity_matrix(QQ,3);u[0,1]=64;v=identity_matrix(QQ,3);v[1,0]=64
S=[]
for i in range(3):
 for j in range(i,3):
  M=zero_matrix(QQ,3);M[i,j]=1;M[j,i]=1;S.append(M)
Sk=[]
for i in range(3):
 for j in range(i+1,3):
  M=zero_matrix(QQ,3);M[i,j]=1;M[j,i]=-1;Sk.append(M)
rows=[]
for k,B in enumerate(V):
 C=[B.inverse()*g*B for g in [u,v]];assert all(M in MatrixSpace(ZZ,3)for M in C)
 A=matrix(QQ,[list((M.T*H*M-H).list())for H in S for M in []])if False else matrix(QQ,[list((C[0].T*H*C[0]-H).list())+list((C[1].T*H*C[1]-H).list())for H in S]).T
 K=A.right_kernel_matrix();assert K.nrows()==1;H=sum((K[0,j]*S[j]for j in range(6)),zero_matrix(QQ,3));assert H.rank()==1
 expected=B.T*diagonal_matrix(QQ,[0,0,1])*B;assert matrix(QQ,[H.list(),expected.list()]).rank()==1
 Ask=matrix(QQ,[list((C[0].T*H*C[0]-H).list())+list((C[1].T*H*C[1]-H).list())for H in Sk]).T
 assert Ask.right_kernel_matrix().nrows()==1
 rows.append(dict(vertex=k,coefficient_matrices=[list(map(list,M.rows()))for M in C],real_symmetric_invariant_dimension=1,imaginary_skew_invariant_dimension=1,positive_semidefinite_Gram_ray_dimension=1,possible_positive_Gram_rank=1))
out=dict(schema='Theory421OriginalBuildingUnitaryMapObstruction-v2',status='PASS',automatic_promotions=0,actual_receiver='Entire original depth6 finitebuilding coefficient carrier with orderedrank3 lattice modules; complexified fibres tested against actualunitary boundary orbitcompletion.',vertices=len(V),rows=rows,proof='Congruence64 upper/lower shears fix everyoriginalobject. If fibre mapT intertwines their coefficientactions withunitaries, H=T* T obeys C*HC=H. The real-symmetric invariant space is the rayline H=lambda B^t diag(0,0,1)B. Complex Hermitian invariants also admit i times the preservedSL2alternatingblock, which is indefinite whennonzero; positivity eliminates it. Thus positiveGram matrices have rank<=1. Equivalently ||T(I+nN)x||² constant forcesTN=0; bothshearskill firsttwoambientdirections. Thus no injective rank3 fibrewise intertwiner into actualL2boundary oranyunitaryHilbert target. This doesnotexclude globalnonlocal maps orchangedcoefficientreceivers.',surviving_fibre='Thirdcoordinate quotient, at mostrank1, undertheoriginaltwo compact shear generators. Extending it toactualnoncompactGL3boundary/fullstate/clock stillrequires aproducer.',hostile='Discarding either stabilizer would enlargepossibleGramspace; a positive-definiteGram isrejected exactly at everyoriginalvertex.',remaining='Nonlocal/nonlinear originalbuilding→boundary comparison, changedcoefficientaction orrank1quotient withactualPFstate,energy,clock andM6/M81/M162marks remain. No broadno-map statement.')
(D/'building-unitary-map-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',len(V),'originalfibres rank<=1')
