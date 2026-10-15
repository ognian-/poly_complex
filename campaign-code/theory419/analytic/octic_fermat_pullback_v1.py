from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
Pd=PolynomialRing(QQ,'d');K=NumberField(Pd.gen()**4-2*Pd.gen()**2+2,'d');d=K.gen();assert d**8==-4
F=FunctionField(K,'x');x=F.gen();Pz=PolynomialRing(F,'z');C=F.extension(Pz.gen()**8-x**8-1,'z');z=C.gen();xx=C(x)
T=d*z**2;X=2*xx**2*(2*xx**4+d**4);Y=4*xx*(z**4+d**2*xx**2)*(2*xx**4+d**4)
# Algebraic derivative extending d/dx, with z'=x7/z7.
der=C.derivation();assert der(xx)==1 and der(z)==xx**7/z**7
omega=(T*der(X)-2*X*der(T))/Y
coeff=list(omega.list());terms=[]
for j,c in enumerate(coeff):
 if c:
  k=8-j if j else 0
  # z^j=(x8+1)/z^(8-j), so rewrite in the holomorphic plane basis.
  numerator=F(c)*(x**8+1)if j else F(c)
  assert numerator.denominator()==1
  for power,a in enumerate(numerator.numerator().list()):
   if a:
    aa=power+1;assert 1<=aa<k<=7
    terms.append(dict(coefficient=str(a),a=aa,k=k,character=[aa,k-aa,8-k]))
assert terms
# Reconstruct from named differential basis and certify equality.
recon=C(0)
for t in terms:
 a=K(sage_eval(t['coefficient'],locals={'d':d}));recon+=a*xx**(t['a']-1)/z**t['k']
assert recon==omega
out=dict(schema='Theory419FermatOcticDifferentialPullback-v1',status='PASS',receiver='Actual Theory418 degree16 quotient C0:z8=x8+1 -> E0:y2=x3+8x2+8x; affine original plane y=1; branch d4-2d2+2=0',function_field_differential=str(omega),holomorphic_terms=terms,basis='x^(a-1) dx/z^k, character(a,k-a,8-k) mod8',nonzero=True,exact_reconstruction=True,branch_guard='Other d branches permute coefficients/characters and require the original retained marking; no arbitrary branch equality is asserted',remaining=['Pair these actual source characters with graph cross-class and retained Fermat surface divisor characters','Original24 integral/Pham period normalization and prescribed target coordinates'],automatic_promotions=0,native_composable=False)
(D/'octic-fermat-pullback-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual degree16 holomorphic pullback',terms,flush=True)
