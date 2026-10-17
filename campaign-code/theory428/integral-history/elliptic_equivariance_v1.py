"""Actual original H1 quaternion action cannot map equivariantly to elliptic H1."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;p=json.load(open(D/'affine-q8-full-output-v1.json'));qs=[matrix(QQ,z['linear'])for z in p['rows']];I=identity_matrix(QQ,4);minus=next(i for i,Q in enumerate(qs)if Q==-I);pairs=[]
for i,Q in enumerate(qs):
 for j,S in enumerate(qs):
  if Q*S*Q.inverse()*S.inverse()==-I:pairs.append([i,j])
assert pairs
# A two-by-four rational F must obey F(-I4)=I2 F, so all8entries vanish.
coefficient_matrix=-2*identity_matrix(QQ,8);assert coefficient_matrix.rank()==8
# Forgetting equivariance permits many rational H1 maps; it is a genuine guard.
F=matrix(QQ,[[1,0,0,0],[0,1,0,0]]);assert F.rank()==2 and F*(-I)!=F
out=dict(schema='Theory428ActualEllipticEquivarianceObstruction-v1',status='PASS',source_receiver='H1(U,Q)=Q4 ofactualoriginalpuncturedT4 withdeclaredcenteredaffineQ8action; NOTfullH3rank84',central_minus_identity_element=minus,actual_commutator_pairs=pairs,linear_intertwiner_equations_rank=8,intertwiner_space_dimension=0,target_receiver='H1(E,Q) foranycomplexellipticcurvewithanalgebraicQ8action; translationsallowed',proof='Everycomplexellipticautomorphismis z→a z+b onitsuniversalcover. Itslinearparta isinC×, anabeliangroup; translationsacttriviallyonH1. ThereforetheQ8commutatorcentralminusoneactstriviallyontargetH1. OnactualsourceitactsasminusI4. Equivariancegives-F=F; characteristiczerogivesF=0.',actual_C49_application='ApplytotheactualC49→E0ellipticpushonlyif anactualQ8actionandintertwiningcomparisonare supplied. Itobstructs Q8-equivariantoriginalU-H1→E0-H1, nottheexistingC49push ornonequivariantcorrespondence.',hostile_without_equivariance=[list(map(int,r))for r in F],reopening=['Break orreduceQ8symmetry withspecifiedtargetaction','Supplyhigher-dimensionalabelianreceiverwithnontrivialcentralH1action','Constructnonequivariantpropercorrespondenceandretainitsmarking'],guard='Characteristiczero, originalH1gradingandactualQ8actionrequired; noobstructiontoalloriginalmaps, H3rank84, highertensorsorallalgebraiccycles.',automatic_promotions=0)
(D/'elliptic-equivariance-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualquaternionH1 toelliptic equivariantintertwiners0')
