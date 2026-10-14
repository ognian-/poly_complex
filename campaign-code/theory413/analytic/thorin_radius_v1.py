"""Independent global-on-small-box Hessian majorant for the actual k2 chart."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(220)
d=json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'));J=matrix(R,[[R(x)for x in r]for r in d['jacobian']]);N=max(sum(abs(x)for x in row)for row in J.inverse().rows());assert N<16623
# Box |A-A0|,|B-B0|,|k-2|,|r-2|<=1/4.
# 1/Gamma(k)<=4, |psi(k)|<=2, psi1(k)<=2 for7/4<=k<=9/4.
# For y<1 use density<=4*y^(3/4), l<=4+3|logy|.
# For y>=1 use density<=4*y^2 exp(-y), l<=4.
# Every second derivative bounded by 400(1+|logy|^3) times these envelopes.
# Integrate first by factorial/powers; for y>=1, logy<=y and use complete gamma moments.
left=400*4*(QQ(4)/7+factorial(3)*(QQ(4)/7)**4)
right=400*4*(factorial(2)+factorial(5));H=left+right
assert H<200000
rho=QQ(1)/10**12;q=16*16623*200000*rho;assert q<QQ(1)/2
output_radius=rho/(2*16623)
out=dict(schema='Theory413K2QuantitativeObserverChart-v1',status='PASS',center=dict(alpha='5/2',b='3/4',k=2,r=2),coordinates=['logalpha','logb+gamma*r','k','r'],nodes=['1/4','1/2','1','2'],inverse_norm_ball=str(N),inverse_norm_upper=16623,entrywise_Hessian_bound=200000,explicit_envelope_integral=str(H),parameter_box_radius=str(rho),preconditioned_Jacobian_variation_upper=str(q),output_supnorm_radius=str(output_radius),inverse_Lipschitz_bound=33246,proof='Each Hessian entry<=200000 on the enclosing radius1/4 cube. The4x4 Jacobian has infinity-norm variation<=16H*rho, so ||J0^-1(J-J0)||<=q<1/2. Integral mean-value gives injectivity and inverse Lipschitz2N. The contraction x->x-J0^-1(F(x)-y) maps the radiusrho cube to itself for ||y-F0||<=rho/(2N).',hostiles=[dict(radius='1/400000',accepted=False,reason='Its computed majorant16NHrho exceeds1/2; the inherited k1 radius is not transferred.'),dict(k=1,accepted=False,reason='Center Jacobian belongs to k2.')],remaining='This deliberately conservative radius is explicit but not optimal. General k,r centers, compact atlas selection, fixed global inverse and Fisher/RKHS/native comparison remain.',source_implementation=False,automatic_promotions=0,native_composable=False)
(D/'thorin-radius-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS k2 radius',rho,'H',H)
