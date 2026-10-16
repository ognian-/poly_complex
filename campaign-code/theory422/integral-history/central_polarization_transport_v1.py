from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory419/integral-history/central-quotient-polarization-v1.json'));r=next(x for x in old['rows']if x['central_quotient_vector']==[1,2,2]);Q=matrix(QQ,r['pullback_polarization']);M=matrix(QQ,[[0,-9],[1,0]]);A=matrix(QQ,[[4,0],[-2,2]]);B=block_matrix([[A,zero_matrix(QQ,2)],[-M,identity_matrix(QQ,2)]]);Bi=B.inverse();K=Bi.T*Q*Bi;assert all(x in ZZ for x in K.list());assert K==-K.T;assert B.det()==8 and K.det()==81
# Inherited central complexstructure, rather than an arbitrary product metric.
Jsource=block_diagonal_matrix([matrix(QQ,[[0,-3],[QQ(1)/3,0]])]*2);Jtarget=B*Jsource*Bi;assert Jtarget[:2,2:]==0 and Jtarget[2:,:2]==0 and Jtarget**2==-1
H=K*Jtarget;assert H==H.T
# Originalsourcepolarizationmay use oppositecomplexorientation: inspect definiteness explicitly.
if not all(H[:i,:i].det()>0 for i in range(1,5)):
 assert all((-H)[:i,:i].det()>0 for i in range(1,5));positive_sign=-1;positive=-H
else:positive_sign=1;positive=H
invs=matrix(ZZ,K).elementary_divisors();assert list(invs)==[1,1,9,9]
# The crossfactor entries are retained: no productpolarization substitution.
assert K[:2,2:]!=0
out=dict(schema='Theory422CentralPolarizationTransport-v1',status='PASS-EXACT-MARKED-RIEMANN-FORM',automatic_promotions=0,root_adjudicated=False,source_F_period_basis=['1','3i'],G_period_basis=['(1+3i)/2','3i'],surface_isogeny_period_matrix=[list(map(str,v))for v in B.rows()],source_pullback_form=[list(map(str,v))for v in Q.rows()],target_Riemann_form=[list(map(str,v))for v in K.rows()],target_complex_structure=[list(map(str,v))for v in Jtarget.rows()],positive_metric_sign=positive_sign,positive_metric=[list(map(str,v))for v in positive.rows()],polarization_elementary_divisors=list(map(int,invs)),type=[1,9],crossfactor_block_nonzero=True,formula='Ktarget=B^(-t)QsourceB^(-1); Jtarget=BJsourceB^(-1)',proof='Normalizedetaquotientadds(1+3i)/2toL_F. Inbasis((1+3i)/2,3i),eta∘[2] hasmatrix[[4,0],[-2,2]]. Thegraphsubtractionis−M, M=[[0,−9],[1,0]]. ThereforeBistheactualmarkeddegree8surfaceisogeny. TransportofadmittedsourceQ isintegralalternating, elementarydivisors1,1,9,9,and positiveunderthesavedcomplexorientation. Crossfactorblockisnonzero: thequotientsurfaceisproductonlyasunpolarizedvariety.',remaining='Explicitlinebundledivisor/projectiveembeddingofthispolarization, originalE²/Work2/V/K/Lmarkedcomparison andfullthreecenterbundle remain.')
(D/'central-polarization-transport-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS type1,9 nonproductRiemannform sign',positive_sign,'K',K.list())
