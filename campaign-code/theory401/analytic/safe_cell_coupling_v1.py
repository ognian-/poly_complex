"""Uniform safe-cell errors for retained original-law perpetuity arithmetic."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(220);enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for n,eta,digits in [(8,QQ(1)/1000,64),(32,QQ(1)/100000,96),(256,QQ(1)/10**9,160)]:
 # Require every true coordinate in[2eta,1-2eta], midpoint distance<eta,
 # so line segments lie in[eta,1-eta]. Union bad mass<=12n eta.
 M=3**digits;a=-R(1-eta).log();b=-R(eta).log();K=3*b/(4*a*a);CV=3/(4*eta*a*a);CW=3*b/(2*eta*a**3)
 L=n*(n+1)*K/(5*eta)+n*(CV+CW);bound=L/(2*M);assert QQ(1)/(2*M)<eta
 rows.append({'terms':n,'safe_eta':str(eta),'ternary_digits_each_uniform':digits,'bad_coordinate_probability_bound':str(12*n*eta),'uniform_midpoint_input_error':str(QQ(1)/(2*M)),'sum_coordinate_Lipschitz_bound':enc(L),'finite_perpetuity_midpoint_error_bound':enc(bound)})
out={'schema':'Theory401OriginalLawSafeCellCoupling-v1','tests':[8,11,14,30,49,65],'rows':rows,'formula':'On[eta,1-eta]^(3N), Kmax=3b/(4a²), C_V=3/(4eta a²), C_W=3b/(2eta a³), a=-log(1-eta), b=-log eta. The coordinateLipschitzsum for X_N is <=N(N+1)Kmax/(5eta)+N(C_V+C_W).','coupling':'Couple true independent uniforms to ternarymidpoints ofmesh1/M. Outside a bad set ofprobability<=12Neta all truecoordinates liein[2eta,1-2eta], midpointsegments stayin[eta,1-eta], and |X_N-X_N,grid|<=L/(2M). Add outwardlog/root arithmeticwidth separately.','whole_law_probability':'For anydelta>0, P(|X-X_N,grid|>delta+L/(2M)+arithmetic_width)<=C(10/11)^N delta^(-1/4)+12Neta. Clampprobabilitybound at1. This is a coupling/probabilitycertificate, not a total-variationorW1claim.','two_source_legs':'For eachdampedStein factorh_c, sup|h_c|<=B_c=A_c+1/(ec), Lipschitz<=1+cA_c+1/e. A good-eventinputerror e and badprobabilityp give expectationerror <=Lip e+2B_c p. On independentlegs the producterror <=B_c(e_1+e_2), with eachlegownerrorbudget; sharedprimitiveaddresses invalidatethefactorization.','guards':'Originalphysicalevent/force/time andnativegrammar remain separate. ThedenominatorlogW requires the retained safecell; uniform first moments donot existfor thewholelaw.','automatic_promotions':0,'native_ports':0}
(D/'safe-cell-coupling-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['terms'],r['bad_coordinate_probability_bound'])for r in rows])
