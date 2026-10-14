from sage.all import *
from pathlib import Path
from itertools import product
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
A=matrix(QQ,[[c.get(i,0)for i in range(324)]for c in cycles]);rows=list(A.T.pivots());w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=A.matrix_from_rows(rows)*diagonal_matrix(w);norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
res=[]
for name in ['work2-dual-release-v1','work2-multiparameter-v1']:
 z=json.load(open('campaign-code/theory412/integral-history/'+name+'.json'));multi='multiparameter'in name
 R=PolynomialRing(QQ,names=('t','s')if multi else('s',));vars=R.gens();p=vector(R,z['periods85']if multi else z['full85_periods']);u=vector(R,z['scaled324']);rad=R(z['radius']);n=vector(ZZ,z['integer_periods']);act=dict(z['active_bounds']);free=[i for i in range(324)if i not in act]
 assert A*vector(R,[u[j]*w[j]for j in range(324)])==p-n
 points=[tuple(map(QQ,c))for c in z['corners']]if multi else[(QQ(x),)for x in z['KKT_interval']]
 duals=[vector(QQ,l)for l in z['corner_KKT_duals']]if multi else[vector(QQ,[R(l)(*c)for l in z['multipliers']])for c in points]
 for pt,lm in zip(points,duals):
  uu=vector(QQ,[f(*pt)for f in u]);grad=2*uu+B.T*lm
  assert max(map(abs,uu))<=rad(*pt) and all(grad[j]==0 for j in free) and all(sg*grad[j]<=0 for j,sg in act.items())
 boxes=[range(ceil(min((p[i]-norms[i]*rad)(*pt)for pt in points)),floor(max((p[i]+norms[i]*rad)(*pt)for pt in points))+1)for i in range(85)]
 sectors={tuple(nn)for nn in product(*boxes)if sum(nn[:81])==0};saved={tuple(a['sector']if multi else a['integer_periods'])for a in z['all_sector_duals']};assert sectors==saved and len(sectors)==81
 for row in z['all_sector_duals']:
  y=vector(QQ,row['dual']);nn=vector(ZZ,row['sector']if multi else row['integer_periods']);gap=y*(p-nn)-rad
  assert gap==R(row['gap']) and sum(abs(q)*w[i]for i,q in enumerate(A.T*y))<=1 and min(gap(*pt)for pt in points)>=0
 for row in z['all80_secondary_gaps']:
  gap=R(row['gap']);h=matrix(QQ,[[gap.derivative(v).derivative(w)for w in vars]for v in vars]);assert(-h).is_positive_semidefinite()and min(gap(*pt)for pt in points)>0
 if not multi:
  end=points[1][0];hits=[[j,sg]for j in free for sg in[-1,1]if(rad-sg*u[j])(end)==0];assert hits==[[111,1],[161,1]]
  beyond=QQ(z['beyond_wall_old_branch_failure']['parameter']);assert any(abs(f(beyond))>rad(beyond)for f in u)
 res.append({'receiver':name,'all85_periods':True,'KKT_vertices':len(points),'complete_integer_sectors':81,'secondary_concave_positive_gaps':80,'walls':[str(a[0])for a in points]if not multi else None})
(D/'independent-work2-output-v1.json').write_text(json.dumps({'schema':'Theory412IndependentWork2Review-v1','status':'PASS','automatic_promotions':0,'checks':res},indent=2)+'\n');print('PASS independent Work2 exact certificate reconstruction')
