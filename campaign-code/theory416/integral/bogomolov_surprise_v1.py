from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;rows=[]
for r in range(5):
 n=2+r;wed=list(combinations(range(n),2));B=matrix(ZZ,1,len(wed));B[0,wed.index((0,1))]=1;K=B.right_kernel_matrix().T;Dmat=matrix(ZZ,len(wed),len(wed)-1)
 for j,p in enumerate([p for p in wed if p!=(0,1)]):Dmat[wed.index(p),j]=1
 assert B*Dmat==0 and Dmat.column_module()==K.column_module()
 rows.append({'receiver':f'H3(Z) times Z^{r}','commutator_matrix':list(map(list,B.rows())),'kernel_rank':K.ncols(),'commuting_decomposable_generators':[list(p)for p in wed if p!=(0,1)],'saturation_index':1,'B0':'0'})
out={'schema':'Theory416HeisenbergBogomolovHistoricalReopening-v1','status':'PASS','automatic_promotions':0,'source':'2609.23871v1, class2 B0=ker(beta)/commutingdecomposablelattice','rows':rows,'general_proof':'For H3timesZ^r, only [e0,e1]=z is nonzero. Everyother wedge basisvector iscommutinganddecomposableand forms anintegralbasisofker beta. Thusker beta=D_beta withoutdivision, allr>=0.','falsifier':'Changingcommutator or imposingacentralquotient changes beta; thisfamilyresultcannotbeappliedbydimensionmatching.','receiver_guard':'r0 is originalintegralHeisenberggroup. r1..4 areexplicit retainedcentral extensions, notidentified with originalcompactE² orprescribedinversegeometricmaps.','surprise':'Bogomolov obstruction vanishes ontheseintegral2stepgroups while actualO8 higherdiagonalcoherence remainsnonzeroascochain; these aredifferent obstructionfunctors.','remaining':'Test changednontrivialcentralcouplingsoractualgeometriccommutatorproducer; noB0vanishingtoFloer/geometricdiagonal implication.'}
(D/'bogomolov-surprise-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS integralB0commutingwedge saturation actualH3andcentralfamily')
