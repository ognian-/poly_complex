from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];pd=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,z in pd['PD_signed_permutation']:PD[i,j]=z
res=[QQ(1)+QQ(1)/2*int(j==0)+QQ(2)/3*int(j==82)for j in range(324)];W=PD.T*diagonal_matrix(res)*PD;Wi=W.inverse();rhs=matrix(QQ,len(rows),4)
for i,j in enumerate(rows):
 if j>=81:rhs[i,j-81]=1
lift=Wi*Ar.T*(Ar*Wi*Ar.T).inverse()*rhs;G=lift.T*W*lift;assert A*lift==block_matrix([[matrix.zero(QQ,81,4)],[identity_matrix(QQ,4)]])
T=matrix(ZZ,pd['compact_period_to_dual_seam_matrix']);seam=T.inverse().T*G*T.inverse();off=[(i,j,str(seam[i,j]))for i in range(4)for j in range(i+1,4)if seam[i,j]];assert off
assert G.is_positive_definite() and seam.is_positive_definite()
out={'schema':'Theory417ActualNonuniformCompactSeamMetric-v1','status':'PASS','automatic_promotions':0,'receiver':'Actual original324 cochains,81zeroresidueplus4unitcompactperiods, exactPD todual1chains.','changed_resistance_edges':[[0,'3/2'],[82,'5/3']],'all_other_resistances':'1','compact_period_metric':[[str(z)for z in row]for row in G],'dual_seam_metric':[[str(z)for z in row]for row in seam],'offdiagonal_entries':off,'positive_definite':True,'original85period_equations':True,'actual_optimizer_columns':[[str(z)for z in row]for row in lift],'variance':'This is the dual1current metric with actualPD andT, not a declaredtangentmetric or a geometricdeRhamGram. The previousdiag(r)/9 closedform doesnotapplyto thisnontranslationinvariantnetwork.','remaining':'Identifyoriginalcomplexperiod/cup/residue maps and compare actualgeometricHodge metric; a chosenpositivequadraticform alone doesnot supplythat comparison.'}
(D/'work2-nonuniform-metric-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualnondiagonalcompactmetric',off,flush=True)
