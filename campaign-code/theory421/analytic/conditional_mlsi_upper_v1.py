from sage.all import *
from pathlib import Path
import json
R=RealBallField(180);q=QQ(2)/5;rows=[]
for p in [QQ(9)/20,QQ(1)/2,QQ(11)/20,QQ(3)/5]:
 D=R(p)*(R(p)/q).log()+(1-p)*(R(1-p)/(1-q)).log();rev=R(q)*(R(q)/p).log()+(1-q)*(R(1-q)/(1-p)).log();ratio=(D+rev)/(2*D)
 assert ratio.lower()>QQ(1)/2
 rows.append(dict(population=str(p),conditional_entropy=str(D),reverse_reset_entropy=str(rev),source_alpha_upper=str(ratio),state='rho=diag(p/27 I27,(1-p)/27 I27); pinching term zero; actual reset E rho=diag(q/27 I27,(1-q)/27 I27)'))
best=min(rows,key=lambda r:float(R(r['source_alpha_upper'])))
assert R(best['source_alpha_upper']).upper()<1
Path(__file__).with_name('conditional-mlsi-upper-output-v1.json').write_text(json.dumps(dict(schema='Theory421ConditionalMLSIUpper-v1',status='PASS',rows=rows,best=best,result='Actual unconditional source MLSI constant lies between1/2 and the displayed certified upper<1. These diagonal faithful witnesses are PPT and do not optimize the separate NPT-constrained problem.',remaining='Sharp conditional constant, NPT stationary and boundary optimization, offdiagonal M54 reset, full spatial variations and original geometric metric remain.',automatic_promotions=0),indent=2)+'\n');print('PASS conditional finite MLSI sandwich upper',best['source_alpha_upper'])
