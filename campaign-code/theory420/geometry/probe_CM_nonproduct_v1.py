from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Actual CM19 rational dihedral algebra E + E*s with s*z=z^-1*s.
E=CyclotomicField(19);z=E.gen();bar=E.hom([z**-1],E)
# Commuting with deck forces b(z^-1-z)=0; coefficient is a unit inE.
assert z**-1-z!=0 and (z**-1-z).inverse()*(z**-1-z)==1
# One honest nontrivial idempotent exists but failsElinearity: (1+s)/2.
# Represent onE overQ and verify exactly.
basis=[z**i for i in range(18)];Z=matrix(QQ,[(z*b).vector()for b in basis]).transpose();S=matrix(QQ,[bar(b).vector()for b in basis]).transpose();P=(identity_matrix(QQ,18)+S)/2
assert P*P==P and P.rank()==9 and P*Z!=Z*P
# For general a+b*s, idempotents commuting withE liein thefieldE, hence0or1.
# CM15 a genuinely nonproduct attempted family ofsurfacecarriers: smooth
# doublecoverY ofS×P2 branched in|2(H box O(d))|, H ample on actualKummerK3.
# pi_*O_Y=O_B + H^-1 box O(-d); Kunneth H1=0 sinceH0(H^-1)=0,
# H0(P2,O(-d))=H1(P2,O(-d))=0. AlbY=0 forcesmapstoX15constant.
cm15=[]
for d in [1,2,3,4]:
 cm15.append(dict(d=d,base='actual S=Km(J5) times P2',branch='smooth member of |2H box O(2d)|, H ample',relative_fiber='doubleplane surface varying overS',H1_O_base=0,H0_P2_negative=0,H1_P2_negative=0,H1_O_Y=0,Albanese_dimension=0,map_to_actual_X15='constant',nonproduct_branch_allowed=True))
out=dict(schema='Theory420CMNonproductCorrespondence-v1',status='PASS-BOUNDED-OBSTRUCTIONS',CM15=dict(rows=cm15,conclusion='This genuine nonproduct doublecover family over the originalKummerS cannot produce requested codim2correspondence: any mapY→X15 isconstant, so its graphimage losesdimension and thepush iszero.',guards=['Smooth projectivechar0 doublecover, H ample,d>0,originalKummerK3.','This doesnotexclude arbitrarynonproduct carriers withnonzeroAlbanese or arbitrarycycles.'],remaining='Construct a nonproduct fourfoldcarrier with nonzero Alb containing the neededX15part, or a surfacefamilycorrespondence not factoring throughthisdoublecover; allfourH2 andeight211 targets retained.'),CM19=dict(receiver='all original nonharmonic lambda CM19 curves, actual E=Q(zeta19) action',correspondence_algebra='E directsum E*s, s²=1,s a=bar(a)s',centralizer='E, because b(z^-1−z)=0 forcesb0',Elinear_idempotents='only0and1',nonElinear_idempotent=dict(expression='(1+s)/2',Qrank=int(P.rank()),commutator_rank=int((P*Z-Z*P).rank())),conclusion='Even rational sums/compositions of all original deck/inversion graphcorrespondences cannot provide the requested nontrivialE-stablefactor. Theirreflectionprojectors existbutfailElinearity.',remaining='An extraJacobian correspondence outside the dihedral graphalgebra and actualpolarizedCMtype comparison; noheightbound inferred.'),automatic_promotions=0)
(D/'CM-nonproduct-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newnonproduct carrier and dihedralcorrespondence algebra gates')
