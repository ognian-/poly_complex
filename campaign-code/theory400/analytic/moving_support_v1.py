"""Nonreducing moving supports with an explicit uniform conditional entropy tail."""
from sage.all import QQ,RealBallField,RealIntervalField,matrix
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(220);R=RealIntervalField(180);enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for j in [1,2,5,9]:
 d=2**j;rate=j*j
 for t in [QQ(1)/100,QQ(1)/4]:
  q=(-B(rate*t)).exp();a=(1+(d-1)*q)/d;b=(1-q)/d
  conditional=a*(d*a).log()+(d-1)*b*(d*b).log();prod=rate*QQ(d-1)/d*q*(a/b).log()
  angle=B(j*t);escape=angle.sin()**2;assert R(escape).lower()>0 and R(prod).lower()>0
  rows.append({'block':j,'time':str(t),'conditional_entropy':enc(conditional),'stationary_trace_relative_entropy':enc(conditional+B(2).log()),'production':enc(prod),'mass_outside_initial_corner':enc(escape),'relative_entropy_to_fixed_initial_corner':'infinite','moving_support_rank':d,'ambient_rank':2*d})
X=matrix(QQ,[[0,1],[1,0]]);P=matrix(QQ,[[1,0],[0,0]]);comm=X*P-P*X;assert comm!=0
out={'schema':'Theory400MovingSupportEntropy-v1','tests':[35,34,62],'rows':rows,'commutator_without_i':[[str(x)for x in row]for row in comm.rows()],
 'receiver':'Product overj>=1 ofM_(2^j) tensorM2 with centralweights2^-j; same original scalar critical-log cusp factor may be tensored independently. State normalized matrixtrace, unchanged in time.',
 'generator':'j²(I-E_diagonal) on firstfactor and Hamiltonianj sigma_x onsecond. These commute, soT_t=pinching_t tensorAd(exp(-itj sigma_x)) is a timehomogeneous tracepreserving QMS. It is not the original symmetric PF generator.',
 'initial':'Pure uniform firstfactor vector tensor|0><0|. P_j(t)=I tensorU_j(t)|0><0|U_j(t)* is moving and [H_j,P_j(0)]!=0. Relative reference E(rho_t)=I/d tensorU|0><0|U* moves with the support.',
 'tail':'D_cond,j<=jlog2, D_trace,j<= (j+1)log2, hence tailsafterN boundedby(N+2)2^-Nlog2 and(N+3)2^-Nlog2, uniformlyt>=0. Tonelli forpositivepinching production and unitaryinvariance giveintegrated equality andnoinitialatom.',
 'hostile':'Keeping initial corner reference fixed makesD infinite whenever sin(jt)!=0. Ignoring commutator changes thegenerator. Replacing the original PF generator by this Hamiltonianextension is not an originalreceiver solution.',
 'remaining':'OriginalPF nonreducing support withunchanged symmetric generator andconditionalexpectation; genuine state/core map tothisreceiver remainsopen.',
 'tails':[{'N':N,'conditional':enc(B(QQ(N+2)/2**N)*B(2).log()),'trace':enc(B(QQ(N+3)/2**N)*B(2).log())}for N in [4,8,16,32]],'automatic_promotions':0,'native_ports':0}
(D/'moving-support-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('moving support',len(rows),'noncommuting projector, exact summable tails')
