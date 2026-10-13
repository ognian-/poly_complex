"""First actual signed contact crossing and prescribed domain comparison."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json,itertools,hashlib
D=Path(__file__).parent;R=RealIntervalField(230);pi=R.pi();cross=(17-1/(2*pi)).sqrt();enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
reps=[(a,b)for a,b in itertools.product(range(-5,6),repeat=2)if a*a+b*b==17];assert len(reps)==8
rows=[]
for n in [QQ(4),QQ(81)/20,QQ(41)/10]:
 q=n*n+1/(2*pi);assert q.upper()<17
 gap=4*pi*pi*n*n*(17-q);lowgap=2*pi*n*n
 rows.append({'n':str(n),'toral_ratio':enc(q),'upper17_gap':enc(gap),'lower16_gap':enc(lowgap),'signed_cluster_rank':2})
out={'schema':'Theory399ContactFirstCrossingAndTransfer-v1','tests':[12,59,52,64],'operator':'ActualfixedHeisenbergquotient realinterpolation A(n)=n²Ah+n⁴Av; n=4 actualdegree256cover.',
 'first_crossing':enc(cross),'equation':'n*=sqrt(17-1/(2pi)); signedm=±1,k=0 eigenvalue2pi n²+4pi²n⁴ meets4pi²n²*17.',
 'multiplicity':{'signed_central':2,'toral':8,'combined_at_crossing':10,'toral_labels':reps},
 'proof':'For4<=n<n*, toralratio liesin(16,17); nointeger torallevel inbetween. Othercentralm=±1,k>=1 areaboveby>=4pi n², and|m|>=2 higherstill. At n* the8 sumoftwosquareslabels join; a ranktwo isolatedeigenvaluecluster cannotcontinue throughthis crossing as anisolatedcluster. Jointlabelledsubspaces remainseparate.',
 'common_domain':'On everycompactpositiveninterval theellipticform/operator domains areequivalent; no sourceRobin simple-eigenvalue theorem applies at ranktwo orrankten crossing.',
 'cover_square':'D4(x,y,z)=(4x,4y,16z) with actual256preimages. Normalizedtransfer T satisfiesTJ=id and T preservesintegral. J maps horizontalderivatives withfactor4, central withfactor16, so A(1)J=J(16Ah+256Av). TensorPFidentity andAdW retain theseequalities and conjugatedstate.',
 'force_comparison':'For a suppliedpotentialf, horizontalgradient ofJf scales4 andvertical16. Itsvectorforcing/traction andanisotropicDirichletenergy thereforechange according tothose factors. An unchangedoriginalforce would requirethe actualforceintertwiner, not onlyTJ=id; originalstripforce(0,x) is not aHeisenbergvector bynotation.',
 'changed_checks':rows,'collapse_guard':'Parameternear4 changes neithercompactdimension noruniformmetricclass; sourceheatcoefficient/shortgeodesic collapse assumptions are notasserted. Firstcrossing is a precise stoppoint forisolated-cluster derivativeclaims.',
 'automatic_promotions':0,'native_composition':False}
(D/'contact-crossing-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('firstcrossing',cross,'multiplicity10')
