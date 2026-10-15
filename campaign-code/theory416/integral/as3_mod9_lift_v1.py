from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(ZZ,names=('y','v'));y,v=R.gens();f=v**3-v-y**4+y**2
# Canonical remainder in v, monic cubic.
def rem(p):return R(p).reduce([f])
c=rem(v**7-v**5-y**10+y**8);phiv=v**3+3*c;res=rem(phiv**3-phiv-y**12+y**6);assert all(z%9==0 for z in res.coefficients())
# The two mod3 deck formulas do not define the same polynomial-curve lift overZ/9.
ares=rem((v+1)**3-(v+1)-y**4+y**2);bres=rem((v+y-1)**3-(v+y-1)-(y+1)**4+(y+1)**2)
assert all(z%3==0 for z in ares.coefficients()+bres.coefficients())
assert any(z%9 for z in ares.coefficients())and any(z%9 for z in bres.coefficients())
# Hensel correction since derivative in v is -1 mod3: A9(v)=v+1+residual/3*3.
a9=v+1+ares;b9=v+y-1+bres
assert all(z%9==0 for z in rem(a9**3-a9-y**4+y**2).coefficients())
assert all(z%9==0 for z in rem(b9**3-b9-(y+1)**4+(y+1)**2).coefficients())
out={'schema':'Theory416ActualAS3AffineMod9Lifts-v1','status':'PASS','automatic_promotions':0,'actual_Z3_curve':'V³W−VW³−Y⁴+Y²W²=0, smoothproper at3 becauseits specialplanequarticissmooth.','Frobenius_affine_y':'y³','Frobenius_affine_v_mod9':str(rem(phiv)),'Frobenius_residual_divisible9':True,'A_naive_mod9_residual':str(ares),'B_naive_mod9_residual':str(bres),'A_corrected_v_mod9':str(rem(a9)),'B_corrected_y_mod9':'y+1','B_corrected_v_mod9':str(rem(b9)),'method':'Actualaffine Hensel correction uses f_v=-1mod3; exact polynomialremainders proveeachmapmod9.','hostile':'Naivecharacteristic3deckformulas have nonzero3multiple defectsmod9. Reusingthemod3matrixascoordinate lift fails.','remaining':'Glue affine/polechartlifts, computeintegralcohomology basis andF/Vmatriceswithcup/quotientmarks. Henselliftaloneisnot globaldeRhamcrystallinematrixororder3decklift.'}
(D/'as3-mod9-lift-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualAS3affineFrobeniusanddeckHenselliftsmod9; naivehostile')
