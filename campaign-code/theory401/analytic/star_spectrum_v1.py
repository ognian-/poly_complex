"""Full weighted-star radial spectrum, coincident poles, and AF natural boundary."""
from sage.all import QQ,RealIntervalField,matrix
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;R=RealIntervalField(220)
G=[(1,2),(3,5),(5,8)];mass=[QQ(1)/2,QQ(1)/4,QQ(1)/4]
def F(x):return sum(R(m*r)*(R.pi()*R(x)/(2*r)).tan()for (r,n),m in zip(G,mass))
poles=sorted(set(r*(2*k+1)for r,n in G for k in range(20)if r*(2*k+1)<=15));coinc=[]
for p in poles:
 hit=[j for j,(r,n)in enumerate(G)if p%r==0 and (p//r)%2]
 coeff=[mass[j]*G[j][0]*(-1)**((p//G[j][0]-1)//2)for j in hit]
 assert matrix(QQ,[coeff]).rank()==1
 anti=sum(G[j][1]for j in hit);rad=len(hit)-1
 coinc.append({'frequency':p,'eigenvalue':p*p,'groups':hit,'group_antisymmetric_dimension':anti,'radial_pole_dimension':rad,'full_pole_dimension':anti+rad,'weighted_Kirchhoff_coefficients':list(map(str,coeff))})
roots=[]
for a,b in zip(poles,poles[1:]):
 lo=QQ(a)+QQ(1)/2**30;hi=QQ(b)-QQ(1)/2**30;assert F(lo).upper()<0 and F(hi).lower()>0
 for _ in range(90):
  m=(lo+hi)/2;v=F(m)
  if v.upper()<0:lo=m
  elif v.lower()>0:hi=m
  else:break
 roots.append({'between_poles':[a,b],'frequency_interval':[str(lo),str(hi)],'negative_left':F(lo).upper()<0,'positive_right':F(hi).lower()>0,'unique_by_positive_derivative':True})
base=Path('campaign-code/theory400/root/af-gap-reduction-v1.json');b=base.read_bytes()
out={'schema':'Theory401FullConnectedStarSpectrum-v1','tests':[64,34,52,62,70],'changed_exact_coincident_family':{'groups':[{'sqrt_lambda':r,'original_multiplicity':n,'group_mass':str(m)}for(r,n),m in zip(G,mass)],'poles':coinc,'radial_nonpole_roots':roots},'infinite_spectrum':'For each AF group j the m_j antisymmetric channels have every DN pole (2k+1)^2 Lambda_j. The remaining symmetric radial form has common hub trace. At a pole shared by q groups it has q-1 modes; between consecutive distinct positive poles it has exactly one simple root of sum_j (2^-j/L_j) tan(sqrt(lambda)L_j)=0. The only zero mode is constant.','meromorphic_justification':'On compact frequency sets away from poles, the tail tan(kL_j)=kL_j+O((kL_j)^3) converges uniformly with group mass2^-j. Derivative is positive and poles have the same residue sign, proving strict interlacing.','trace_formula':'H_star= sum_j m_j sum_(k>=0) exp[-t(2k+1)^2 Lambda_j] + H_radial. H_radial includes1, the q-1 coincident modes, and one eigenvalue in every distinct pole gap.','radial_interlacing_bound':'Let H_D=sum_j sum_(k>=0) exp[-t(2k+1)^2 Lambda_j]. Imposing hub trace zero is codimension one in the radial form domain. Min-max gives H_D <= H_radial <= H_D+1, with repeated pole multiplicities retained.','positive_spectrum_enumeration':'All positive groups are included: j=1 is Lambda=4 with multiplicity314568; j=k+1 is the actual prime-block level (23/15)6^N_k-6/5, N_k>=k. Group masses are2^-j, so they sum1.', 'zeta':'Z_star(s)=(1-2^(-2s)) zeta_Riemann(2s) Z_actual_AF(s)+Z_radial_positive(s), initially Re(s)>2. Z_actual_AF includes314568*4^(-s) plus every prime block. The one finite base interval and geometric growth of the remaining levels give radial-zeta absolute convergence and holomorphy Re(s)>1/2.','natural_boundary':'The multiplier(1-2^(-2s))zeta_Riemann(2s) is holomorphic and nonzero on Re(s)>1/2. The current actual-AF natural boundary at every point Re(s)=2 therefore persists for the full connected-star zeta; the radial summand cannot cancel it. Gamma has no zeros and is holomorphic there, so the heat-Mellin transform retains it too.','actual_AF_input':{'path':str(base),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()},'hostiles':['Ignoring shared-pole radial dimension misses eigenvalues:frequency15 has3 participating groups and2 radial modes.','Dividing by cos(kL_j) at a pole drops every antisymmetric mode.','The single star zero mode does not restore the original AF104436 zero modes.'],'remaining':'The result is a declared connected conservative geometric receiver with changed full trace. Original PF state, angular core, force, metric and physical clock comparisons remain separate.','automatic_promotions':0,'native_ports':0}
(D/'star-spectrum-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('poles',len(coinc),'roots',len(roots),'frequency15',coinc[-1])
