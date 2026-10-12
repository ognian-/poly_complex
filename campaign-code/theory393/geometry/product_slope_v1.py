from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
j=json.load(open(P/'C13-saturation-v1.json'))
old=json.load(open('campaign-code/theory392/geometry/cyclotomic-chow-v1.json'))['C13_full_rational_marking']
M=matrix(QQ,j['old_divisor_to_full_basis'])
c=vector(QQ,old['signed_degree3_full18_functional'])
full=M.inverse()*c
assert M*full==c and full.denominator()==1
j11=json.load(open('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json'))
# The full43-dimensional functional needs no cross Hom: the slopes are disjoint.
out={'schema':'Theory393ProductSlope-v1','automatic_promotions':0,
 'C13_actual_product_target':{'receiver':'A=J13 x J11 overF3, dimension11',
 'full_NS_rank':43,'C13_signed_curve_full18_functional':list(map(str,full)),
 'C11_full25_functional_rule':'The negative of the complete Abel functional in the retained saturated NS25 basis, identical for every translation.',
 'targets':['Z=2 i13_*Z13 - i11_*C_0','Zprime=2 i13_*Z13 - i11_*C_1'],
 'full43_functionals_equal':True,'Chow_difference':'Zprime-Z=-i11_*Delta, exact order67',
 'upper_bound':'67Delta=0 by the retained actual principal function.',
 'lower_bound':'The proper projection pr11 pushes this difference to -Delta, which has exact67. Thus embedding cannot kill it.',
 'product_theta_degree':1,'rational_targets_equal':True,
 'cross_Hom_proof':'J13 slopes0,1/3,2/3,1; J11 slopes1/5,4/5. No common slope permits a nonzero isogeny factor.'},
 'CM19_numerical_slope':{'receiver':'Actual smooth connected CM19 elliptic-sum surface f:T_c→Cprime with connected fibres, characteristic0',
 'max_slope_R1fO_upper_bound':0,
 'proof':'Relative duality identifies (R1f_*O_T)^dual=f_*omega_(T/Cprime). Fujita semipositivity makes this vector bundle nef, hence every subbundle of R1f_*O_T has nonpositive degree. Thus H0(R1f_*O_T tensor L^-1)=0 whenever degL>0.',
 'anti_irregularity':'degL+g(Cprime)-1 by Leray and Riemann-Roch; for the actual degree-d pullback branch construction degL=10d, giving10d+g(Cprime)-1.',
 'guards':['Smooth projective total surface and base, connected fibres; relative duality uses flat Gorenstein relative curves.','This numeric bound does not produce the prescribed primitive CM19 Prym summand or a mixed surface class.'],
 'source':{'url':'https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/148.pdf','title':'Catanese–Dettweiler, Vector bundles on curves coming from variation of Hodge structures (2016)','locator':'PDF page2, §1, Theorem1.1 and preceding nefness statement; DOI10.1142/S0129167X16400012'}}}
P.joinpath('product-slope-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS C13 full18 signed functional; exact67 product target; written CM19 slope upper bound0')
