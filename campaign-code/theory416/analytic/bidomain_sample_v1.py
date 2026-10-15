"""Certified actual heat entries at much shorter original-coordinate sampled clocks."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;B=matrix(QQ,json.load(open('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'))['bidomain_matrix']);R=RealBallField(180);I=identity_matrix(R,81);C=12*I-B.change_ring(R)
# Completed variational input:0<=B<=Le<=12I, hence0<=12I-B<=12I.
powers=[I]
for k in range(1,61):powers.append(powers[-1]*C/k)
rows=[]
for t in [QQ(1)/20,QQ(1)/10,QQ(1)/5,QQ(1),QQ(3)]:
 approx=sum((R(t)**k*powers[k]for k in range(61)),matrix(R,81))*(-12*R(t)).exp()
 if 12*t>=62:raise ValueError('Taylor ratio guard')
 error=(-12*R(t)).exp()*R(12*t)**61/factorial(61)/(1-R(12*t)/62)
 low=min(x.lower()for x in approx.list())-error.upper();high=min(x.upper()for x in approx.list())+error.upper()
 ij=min(((i,j)for i in range(81)for j in range(81)),key=lambda z:approx[z[0],z[1]].center())
 if t==QQ(1)/20:assert high<0
 else:assert low>0
 rows.append({'time':str(t),'entry_min_interval':[str(QQ(low)),str(QQ(high))],'display':str(R(low).union(R(high))),'witness_entry':list(ij),'spectral_remainder_upper':str(error),'coordinate_kernel_positive':bool(low>0),'Doeblin_uniform_floor':str(QQ(81*low))if low>0 else None,'sampled_entropy_factor_upper':str(QQ(1-81*low))if low>0 else None})
out={'schema':'Theory416OriginalBidomainSampledClock-v1','status':'PASS','receiver':'Same original415 noncommuting81vertex B, same coordinate cone and uniform state.','cases':rows,'positive_sample_lag':'1/10','negative_time':'1/20','proof':'Outward Arb matrix polynomial plus spectral norm Taylor remainder using0<=B<=12I. Every entry interval encloses exact exp(-tB). Positivity at tau implies all integer sampled iterates by matrix multiplication.','state_PF_obstruction':'K_tau is symmetric strictly positive and has unique stationary uniform state. The requested faithful40/41 PF head pi is unequal, so identity-label state-preserving intertwining is impossible. A nontrivial map must be supplied.','clock_guard':'This advances the actual discrete sample lag from3 to1/10, not all-time coordinate-Markov positivity or instantaneous production. No assertion that every real t>=1/10 is positive is inferred from isolated samples.','automatic_promotions':0,'native_composable':False}
(D/'bidomain-sample-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual original heat:negative1/20, positive samples1/10,1/5,1,3')
