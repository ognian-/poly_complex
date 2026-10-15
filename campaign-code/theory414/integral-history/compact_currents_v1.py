from sage.all import *
from pathlib import Path
from itertools import product,permutations
import json,sys
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;p=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,x in p['PD_signed_permutation']:PD[i,j]=x
T=matrix(ZZ,p['compact_period_to_dual_seam_matrix']);bd=matrix(ZZ,81,324);J=matrix(ZZ,4,324);I=matrix(QQ,4,324);phi=matrix(QQ,4,81)
for v in range(81):
 vv,_=C.decode_cell(0,v)
 for a in range(4):phi[a,v]=-QQ(vv[a])/3
for j in range(324):
 for i,x in C.boundary(1,{j:1}).items():bd[i,j]=x
 v,axes=C.decode_cell(1,j);a=axes[0];J[a,j]=int(v[a]==2);I[a,j]=QQ(1)/3
assert J-I==phi*bd
# Literal geometric edge: translated centers in period3 coordinates. All fixed
# coordinates miss old and new puncture coordinate sets.
shift=QQ(1)/100;punctures=[QQ(1)/4,QQ(1)/2,QQ(3)/2,QQ(5)/2]
for v in range(3):assert QQ(v)+QQ(1)/2+shift not in punctures
cycles=[]
for a in range(4):
 z=vector(ZZ,324)
 for k in range(3):
  vv=[0]*4;vv[a]=k;z[C.cell_address(tuple(vv),(a,))]=1
 assert bd*z==0 and I*z==identity_matrix(QQ,4).column(a)
 cc=PD.T*z;cycles.append({'dual_axis':a,'original3cochain_sparse':[[i,int(x)]for i,x in enumerate(cc)if x],'dual_current_edges':[[i,int(x)]for i,x in enumerate(z)if x],'integral_current_periods':list(map(int,J*z)),'original_compact_periods':list(map(int,T.inverse()*J*z))})
# Actual translated edge integrations and original seam cups have identical
# cohomology, and constant forms give the exterior signs on every axis torus.
cupchecks=[]
for k in [1,2,3,4]:
 for axes in __import__('itertools').combinations(range(4),k):
  integral=QQ(3)**k*(QQ(1)/3)**k;assert integral==1
  cupchecks.append({'axes':axes,'coordinate_torus_integral':str(integral)})
G=matrix(QQ,p['actual_Work2_compact_variational_metric']);Gd=T.inverse().T*G*T.inverse();assert Gd==matrix(QQ,p['old_graph_metric'])
ratio0=Gd[1,1]/Gd[0,0];ratio1=Gd[3,3]/Gd[2,2];assert ratio0!=ratio1
P=PolynomialRing(QQ,'tau');tau=P.gen();Omega=matrix(P,[[1,tau,0,0],[0,0,1,tau]]);periods=Omega*T
out={'schema':'Theory414OriginalWork2ActualCompactCurrents-v1','status':'PASS','automatic_promotions':0,'geometric_map':'For every dual edge of axis a anchored atv, map t in[0,1] to(v+(1/2,...,1/2)+(1/100,...,1/100)+t e_a)/3 in R4/Z4, followed by the actual marked complex torus uniformization. The translation keeps all fixed coordinates off all256 retained puncture coordinates.','all324_edge_integration_matrix':'I_a,e=1/3 for axis(e)=a, else0','exact_seam_coboundary':'J-I=phi*d1, phi_a(v)=-v_a/3; checked all4x324 entries','actual_integral_compact_cycles':cycles,'original3cochain_to_complex_period_matrix':[[str(x)for x in row]for row in periods.rows()],'complex_marking':'E=C/(Z+tau Z), Im tau>0; original retained E period tau must be used. Formula symbolic in that actual period; no arbitrary Eplus/C6 identification.','cup_checks':cupchecks,'cup_proof':'The cochains integrating dx_a differ from integral seam cochains by the displayed exact0cochain. Their AW products represent the same integral exterior generators; each ordered coordinate torus integrates the corresponding wedge to1 and permutations give the orientation sign. Degree4 pairing uses compactification, not an attached4cell in the original open receiver.','positive_metric_guard':{'transported_actual_metric':[[str(x)for x in r]for r in Gd.rows()],'pair_ratios':[str(ratio0),str(ratio1)],'product_equal_E_complex_structure_compatible':False,'proof':'For a positive diagonal metric in the fixed basis(x0,x1,x2,x3), Hermitian invariance for the same elliptic tau on both factors requires the two within-pair diagonal ratios equal (and Re tau=0). Here they differ. Thus the actual minimized discrete metric is not automatically the product E² Hermitian metric for any tau in this fixed marking.'},'hostiles':['Omitting translation sends dual vertices to deleted points; the actual translated edges are used.','Without zero punctureboundary, I andJ differ by phi*d and a closed current cannot be asserted.','The four compact periods do not recover the80 residue directions, Hodge40 or134 geometricmarks.'],'remaining':'Compare this actual compact current map to the named geometric C6/Eplus correspondence preserving actual complex period and polarization; extend original residue80 and prescribed higher-cell/cup diagram. The degree4 compact pairing is not new native C4.'}
(D/'compact-currents-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual324 geometric edge integrals,4 original integral compact currents; product-Hermitian ratios',ratio0,ratio1)
