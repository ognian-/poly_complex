"""Full nontracial M81 modular lift of the actual killed-original Q-process."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
src=(ROOT/'campaign-code/theory407/analytic/pf_doob_v1.py').read_text();ns={'__file__':str(D/'pf_modular_v1.py')};exec(src[:src.index('cross=next')],ns)
G,pi,F,matrix,vector,QQ,embed=[ns[k] for k in ['G','pi','F','matrix','vector','QQ','embed']]
d=G.diagonal();rows=[]
for entries in [[(0,0,QQ(2)),(40,40,QQ(-3)),(1,70,QQ(5)/7)],[(20,21,QQ(3)/5),(21,20,QQ(3)/5),(80,80,QQ(4)/3)]]:
 X=matrix(F,81)
 for i,j,a in entries:X[i,j]=a
 diag=G*vector(F,X.diagonal());Y=matrix.diagonal(F,diag)
 for i in range(81):
  for j in range(81):
   if i!=j:Y[i,j]=(d[i]+d[j])*X[i,j]/2
 assert sum(pi[i]*Y[i,i] for i in range(81))==0
 # Modular covariance is checked algebraically using Delta(X)=sigma X sigma^-1;
 # its continuous imaginary powers then follow on each finite eigenspace.
 S=matrix.diagonal(pi);DX=S*X*S.inverse();DY=S*Y*S.inverse()
 YY=matrix.diagonal(F,G*vector(F,DX.diagonal()))
 for i in range(81):
  for j in range(81):
   if i!=j:YY[i,j]=(d[i]+d[j])*DX[i,j]/2
 assert YY==DY
 rows.append({'entries':[[i,j,str(a)] for i,j,a in entries],'sigma_weighted_trace_of_generator':'0','modular_Delta_intertwining_exact':True})
ratios=sorted(set(81*x for x in pi),key=embed)
out={'schema':'Theory409ActualPFModularM81Lift-v1','automatic_promotions':0,'receiver':'Actual407 Q-processG=diag(g)^-1(L81+V)diag(g)-lambda0 and original40/41 PF probabilitypi overQ(sqrt1609,sqrt10). Same geometric Rosenblatt matrix units as408.','quantum_generator':'Q(X)=(DX+XD)/2-sum_(i!=j)q_ij Eij X Eji, q_ij=-G_ij,D_ii=G_ii. It is a conservative completely positive Heisenberg generator, restricts toG on the literal diagonal, and preserves sigma_head=diag(pi). Offdiagonal Eij has eigenvalue(d_i+d_j)/2.','modular_maps':'sigma_t(Eij)=(pi_i/pi_j)^(it)Eij; Q commutes with sigma_t for every realt. On B(C81 tensor Htail), choose the same faithful Fourier-tail density omega: sigmaPF=diag(pi)tensor omega. Q tensorid and idtensoromega intertwine the full modular groups.','geometric_state':'sigmaPF(M_f)=integral f*81pi_cell dmu, not original geometricmu. The two actual density values81pi are recorded, nonconstant.','geometric_density_values':list(map(str,ratios)),'relative_cocycle':'[D sigmaPF:D sigma_uniform]_t=(81diag(pi))^(it) tensorI because the two faithful traceclass densities commute. It is an explicit modular comparison but has sharp geometric cell boundaries.','changed_checks':rows,'hostile_controls':[{'claim':'original geometricstate is unchanged','falsifier':'the two81pi_cell densities differ'},{'claim':'the old symmetric jump formula may be reused withq_ij transposed','falsifier':'nonsymmetricG requiresEij X Eji to recover row generatorG'},{'claim':'subordinatingkilling thenh-transform equalsPsi(G)','falsifier':'completed408 clock isPsi(lambda0+G)-Psi(lambda0), notPsi(G)'}],'guards':['This supplies full finite-head and retained-tail modular maps for the explicitly killed Q-process, not for the original un-killedL81 source state.','The infinite sourceAF/PF core, graphaction, smoothH1 and physicalevent/clock identifications remain.','The uniform-state M81 lift and this nontracial PF lift are separate actual generators.','No native instruction or full-source completeness is inferred.'],'native_composable':False}
(D/'pf-modular-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changed fullM81 nontracial modular maps andactual geometric density defect')
