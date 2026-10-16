from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory425/geometry/central-theta-basis-output-v1.json'));U=matrix(QQ,old['integral_symplectic_basis']);v=vector(QQ,[0,QQ(1)/2,0,0]);q=U.inverse()*v;assert q==vector(QQ,[0,-2,QQ(9)/2,0]);rows=[]
for n in [1,2,3,4]:
 size=9*n*n;maps=[]
 for eps in [0,1]:
  parity=n%2;alpha=vector(QQ,[QQ((parity+eps)%2)/(2*n),QQ(parity)/(18*n)])
  target_eps=(eps+n)%2;target_alpha=vector(QQ,[QQ((parity+target_eps)%2)/(2*n),QQ(parity)/(18*n)])
  h=vector(QQ,[QQ(9)/2,0]);g=vector(QQ,[0,-18*n]);perm=[]
  for i in range(n):
   for j in range(9*n):
    a=alpha+vector(QQ,[QQ(i)/n,QQ(j)/(9*n)]);new=a+h-target_alpha;ii=int(n*new[0])%n;jj=int(9*n*new[1])%(9*n);assert n*new[0]in ZZ and 9*n*new[1]in ZZ;assert a*g in ZZ;perm.append(ii*(9*n)+jj)
  assert sorted(perm)==list(range(size));maps.append(dict(source_twist=eps,target_twist=target_eps,permutation=perm,all_phases_one=True))
 for eps in [0,1]:
  a=maps[eps];b=maps[a['target_twist']];assert all(b['permutation'][a['permutation'][k]]==k for k in range(size))
 rows.append(dict(power=n,dimension_each_twist=size,maps=maps,endomorphism_of_each_twist=n%2==0,gluing_scalar='lambda times displayed permutation after chosen Gaussian rigidification; lambda must be retained'))
out=dict(schema='Theory426ActualConductorThetaTranslation-v1',status='PASS',receiver='Same423 central A=GxF, specified a=(Q2,0), Q2 nonzero kernel of dualeta:G→F, Theta and N',old_period_coordinates=list(map(str,v)),symplectic_AB_coordinates=list(map(str,q)),kernel_identification='Retained lattices are LambdaF=<1,3i>, LambdaG=<(1+3i)/2,3i>. dualeta is z→2z. Its unique nonzero kernel is z=3i/2 modLambdaG, because2z=3i belongsLambdaF but z doesnotbelongLambdaG. Therefore it is the actual first-stage two-torsion Q2, independent of a new elliptic-log choice.',N_characteristic='N changes the A1 semicharacter sign only: twisted alpha1=((n+epsilon)mod2)/(2n), alpha2=(n mod2)/(18n). In particular a twist changes alpha1 by1/(2n), not1/2 at arbitrarypower.',translation='In powern coordinates Z=nD*z, deltaZ=g+(n tau)h withg=(0,-18n),h=(9/2,0). theta[a;b](Z+deltaZ)=exp(-pi i h^t(n tau)h-2pi i h^t(Z+b)) exp(2pi i a^tg) theta[a+h;b](Z). Herea^tg isintegral for every displayed basis, so the normalized matrix is a permutation.',rows=rows,actual_power2='36 basis vectors indexed(i,j)inZ/2xZ/18; translation swaps i→i+1 andfixesj, with18transpositions. This is on the actualTheta², not the invalid9-dimensionalThetaendomorphism.',odd_power_guard='Foroddn translation exchanges Theta^n andTheta^n tensorN^-1. The two9n²-dimensional bases remain distinct. Applyinganodd-power9-dimensionalendomorphism would fail the Pic0class guard.',remaining='Algebraic Weierstrass section coordinates and multiplication across the twisted bases, actualgluing scalar choice/descent and originalWork2/134maps remain. This now supplies the previously missing specified conductor translation analytically.',automatic_promotions=0,root_adjudicated=False)
(D/'conductor-theta-translation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual specified conductor translation powers1,2,3,4')
