from sage.all import *
from pathlib import Path
import sys,json,gzip
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A,Ar,rows=ns['A'],ns['Ar'],ns['rows'];p=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,x in p['PD_signed_permutation']:PD[i,j]=x
T=matrix(QQ,p['compact_period_to_dual_seam_matrix']);rhs=matrix(QQ,len(rows),4)
for i,j in enumerate(rows):
 if j>=81:rhs[i,j-81]=1
# Retained original graph; allowed conductance is an explicit changed input.
# Uniform resistance r_a on all81 edges of each dual axis gives diag(r_a/9).
cases=[]
for resist in [[1,1,1,1],[1,4,2,8],[1,2,1,3]]:
 wd=diagonal_matrix(QQ,[resist[C.decode_cell(1,j)[1][0]] for j in range(324)]);W=PD.T*wd*PD;Wi=~W;lift=Wi*Ar.T*(Ar*Wi*Ar.T).inverse()*rhs;G=lift.T*W*lift;Gdual=T.inverse().T*G*T.inverse()
 assert A*lift==block_matrix([[matrix.zero(QQ,81,4)],[identity_matrix(QQ,4)]])
 assert Gdual==diagonal_matrix(QQ,[QQ(r)/9 for r in resist])
 # Actual Cayley-Menger determinant on the marked period simplex (not graph distances).
 pts=[vector(QQ,4)]+list(identity_matrix(QQ,4).columns());cm=matrix(QQ,6)
 for i in range(1,6):cm[0,i]=cm[i,0]=1
 for i in range(5):
  for j in range(5):v=pts[i]-pts[j];cm[i+1,j+1]=v*Gdual*v
 assert cm.det()==-16*Gdual.det()
 J=block_diagonal_matrix([matrix(QQ,[[0,-1],[1,0]])]*2)
 cases.append({'dual_axis_resistances':resist,'original324_resistance_diagonal':list(map(str,W.diagonal())),'original85_phase_lift':[[str(x)for x in r]for r in lift.rows()],'compact_metric':[[str(x)for x in r]for r in Gdual.rows()],'square_tau_i_Hermitian':J.T*Gdual*J==Gdual,'period_simplex_CM_determinant':str(cm.det()),'period_simplex_squared_4volume':str(Gdual.det()/factorial(4)**2)})
# Actual old minimizer tests the price of changing conductance; phase/cup do not determine energy.
o=json.load(open('campaign-code/theory414/integral-history/work2-next-dual-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();ss=QQ(1)/10;x=vector(QQ,[P(v)(ss)*(1+QQ(i%3)/5)for i,v in enumerate(o['scaled324'])]);oldradius=P(o['radius'])(ss)
assert A*x==vector(QQ,[P(v)(ss)-n for v,n in zip(o['full85_periods'],o['integer_periods'])])
uniform_radius=max(abs(z)for z in x)
assert uniform_radius!=oldradius
out={'schema':'Theory415OriginalGraphInverseMetricFamily-v1','status':'PASS','automatic_promotions':0,'cases':cases,'analytic_family':'For axis-constant resistance r0,r1,r2,r3>0 on actual dual324 graph, the variational seam metric is diag(r_a/9). The minimum current on each axis is p_a/27 on every edge; Cauchy-Schwarz on sum of81 axis currents=3p_a proves minimality, and all divergence equations hold. Transport by the actual signed PD preserves all85 original equations.','Hermitian_criterion':'For tau=iy in the retained ordered marking, require r1=y²r0 and r3=y²r2. For Re(tau)!=0 this positive diagonal family cannot be Hermitian; general offdiagonal effective metrics remain a separate inverse problem.','fixed_original_marking_guard':'The actual original E period/marking must be supplied. Square E:y²=x³−x permits tau=i in its chosen square basis, but no undocumented change of an existing ordered basis is made.','same_phase_constraints':True,'same_integral_cup_map':True,'old_optimum_preserved':False,'old_branch_changed_weight_hostile':{'s':str(ss),'original_weighted_radius':str(oldradius),'uniform_radius_of_same_original_vector':str(uniform_radius),'same85periods':True},'remaining':'Certify a new all-sector optimal branch for the selected new conductance, or solve preservation of the old active chamber as an additional constraint. Compare actual period marking and compiler H1 before geometric identification.'}
(D/'inverse-metric-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS three exact actual324-edge inverse metrics, phase lifts, Cayley-Menger; old optimum explicitly not preserved')
