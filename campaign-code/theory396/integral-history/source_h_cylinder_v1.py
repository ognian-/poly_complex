from pathlib import Path
from sage.all import *
import json
D=Path(__file__).parent
# Actualhconditional36cellpartitionrefiningthe6cellsourcebinary/ternaryfiltration.
N=36;I=identity_matrix(QQ,N);E0=matrix(QQ,N,N,lambda i,j:QQ(1)/36);E2=matrix(QQ,N,N,lambda i,j:QQ(1)/18 if i//18==j//18 else 0);E6=matrix(QQ,N,N,lambda i,j:QQ(1)/6 if i//6==j//6 else 0);E12=matrix(QQ,N,N,lambda i,j:QQ(1)/3 if i//3==j//3 else 0)
Ps=[E0,E2,E6,E12,I];lams=[4,8,30,54];L=sum((a*(Ps[i+1]-Ps[i])for i,a in enumerate(lams)),zero_matrix(QQ,N));assert L==L.transpose()and L*vector(QQ,[1]*N)==0
for P in Ps:
 assert P*P==P and P==P.transpose()
 for Q in Ps:assert P*Q==Q*P
assert sorted(L.eigenvalues())==[0]+[4]+[8]*4+[30]*6+[54]*24
f=vector(QQ,[(-1)**i for i in range(N)]);norm=f*f/N;energy=f*L*f/N;assert norm==1
out=dict(schema='Theory396ActualSourceHCylinderForm-v1',test=67,actual_state_map='Mapthe36diagonalcylindercoordinates tostepfunctions onH=(h+1)/2 bins[i/36,(i+1)/36), conditionalontheoriginalz/u eventE. Sinceh isconditionallyuniform, weightedcountinginnerproduct1/36 isexactlythephysicalsourceL2innerproduct.',expectation_matrices=[list(map(list,P.rows()))for P in Ps],source_operator=list(map(list,L.rows())),eigenvalues={'0':1,'4':1,'8':4,'30':6,'54':24},changed_vector=list(map(int,f)),norm=str(norm),source_energy=str(energy),actual_comparison='Thetwoorderedbinary/ternaryblocksare nowactualconditionalexpectationsonaregisteredsourcehsubalgebra. ThisusesonlytheactualdiagonalpartofthelabelledAFtower; rootownsitsnoncommutativeexpectationsandbasecenters.',core_obstruction='Nonconstantindicatorfunctions havejumpdiscontinuitiesanddistributionalderivativesatthebinfaces; theydonotbelongtotheordinaryunweightedH1corein h. AnL2stateisometrydoesnotintertwinetheoriginalsmoothforcegeneratororDirichletform.',noncommutative_hostile='ThereisnounitalinjectivealgebrahomomorphismM2->commutativeLinf(H): applyingitto[E12,E21]=E11-E22contradictsinjectivity. ThefulloffdiagonalAFstatecannotbeidentifiedwithscalarhobservableswithoutamatrixvaluedancilla.',source_hypotheses='InspectedFarsiFormula31usesnonemptybranchsetsandconditionalcylindermasses. BothbinaryandternarybranchingshereareactualuniformPFtailchoices. Noarbitraryhigherchaincomplexisrelabeledakgraph,norfourcolour875-startidentificationclaimed.',automatic_promotions=0)
(D/'source-h-cylinder-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n');print('actual36h-cylinders spectralmultiplicities1,1,4,6,24energy',energy)
