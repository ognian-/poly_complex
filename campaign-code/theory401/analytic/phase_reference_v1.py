"""Non-diagonal unitary changes detect the original fixed-reference boundary."""
from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(220);sig=[QQ(1)/18,QQ(1)/9,QQ(1)/6];off=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];pairs=[(0,1),(0,2),(1,2)];delta=QQ(3)/10**7+QQ(3)/10**12
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for (i,j),a in zip(pairs,off):
 slope=2*R(a)*R(sig[i]/sig[j]).log();bound=2*R(delta)*abs(R(sig[i]/sig[j]).log());assert (slope+bound).upper()<0
 curvature=2*R(sig[i]-sig[j])*R(sig[i]/sig[j]).log();assert curvature.lower()>0
 rows.append({'pair':[i,j],'imaginary_antisymmetric_generator':'i(Eij-Eji)','relative_entropy_first_derivative':enc(slope),'uniform_profile_derivative_error':enc(bound),'strictly_negative_through_amplitude_cube':True,'real_symmetric_generator_entropy_first_derivative':'0','constant_profile_second_derivative':enc(curvature)})
out={'schema':'Theory401NonDiagonalUnitaryReferenceBoundary-v1','tests':[9,45],'rows':rows,'derivation':'D(UrhoU*||sigma)=Tr(rho log rho)-Tr(UrhoU* log sigma). For T=i(Eij-Eji), rho_prime has diagonal(-2rho_ij,+2rho_ij), giving D_prime=2rho_ij log(sigma_i/sigma_j). Original sigma has distinct diagonal entries, so its unitary stabilizer is exactly the diagonal torus.','conclusion':'The inherited positive diagonal spatial-phase sector is a true fixed-reference symmetry. A full non-diagonal unitary orbit changes the entropy denominator already at first order, uniformly on the actual amplitude cube. Transporting sigma as well changes the reference; treating these directions as free phase gauges is invalid.','guards':'This does not decide the quotient derivative or full non-diagonal stationarity, since production and the unchanged generator must be differentiated too. The simultaneous finite-source NPT steps are separate receiver-local computations.','next':'Compute full production/reference mixed derivatives for normalized non-diagonal spatial directions with the original generator, retaining the first-order denominator term.','automatic_promotions':0,'native_ports':0}
(D/'phase-reference-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('three non-diagonal entropy slopes certified negative')
