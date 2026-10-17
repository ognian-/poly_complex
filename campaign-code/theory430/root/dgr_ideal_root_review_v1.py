from sage.all import *
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory430');p=D/'review-root/dgr-appendix-saturation-output-v1.json';p0=D/'review-root/dgr-appendix-execution-output-v2.json'
r=json.load(open(p))['rows'][0];a=json.load(open(p0))['fibers'][0]
S=PolynomialRing(QQ,names=['z0','z1','z2','z3','z4','z5']);z=S.gens();I=S.ideal([S(t)for t in a['homogeneous_generators']]);Q=S(r['missing_quartic']);J=S.ideal([S(t)for t in r['corrected_generators']]);m=S.ideal(z)
assert Q not in I and all(t*Q in I for t in z)
assert J==I+S.ideal(Q) and J==I.saturation(m)[0]
assert I.hilbert_series()-J.hilbert_series()==I.hilbert_series().parent().gen()**4
assert Q+z[0]**4 not in J
out=dict(schema='Theory430RootDGRIdealReconstruction-v1',status='PASS',fiber=[1,1],checks=['quartic not in printed ideal','all six coordinate multiples belong','corrected generators equal printed plus quartic','corrected ideal equals irrelevant saturation','Hilbert difference exactlyt4','hostile quartic perturbation rejected'],authority='Exact algebraic reconstruction from retained explicit coefficients; no source-image/primality/original-marking assertion.',automatic_promotions=0)
(D/'root/dgr-ideal-root-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS six independent ideal assertions')
