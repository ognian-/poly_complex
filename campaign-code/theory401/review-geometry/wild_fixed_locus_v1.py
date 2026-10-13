from sage.all import *
import json,pathlib,itertools,time
P=pathlib.Path(__file__).parent;K=GF(3**6,'a');z=K.multiplicative_generator();c=z**13;M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]]);Ms=[M12,M23,M12*M23,M23*M12,M12*M23*M12]
R=PolynomialRing(K,names=('s','t'));s,t=R.gens();rows=[];seen=set();count=0
for mi,M in enumerate(Ms):
 for gi,hj in itertools.product(range(56),range(98)):
  G=diagonal_matrix(K,[z**(182*(gi//14)),z**(52*(gi%14)),1]);H=diagonal_matrix(K,[z**(52*(hj//7)),z**(104*(hj%7)),1]);N=G*M.inverse()*H*M;f=N.charpoly();fac=f.factor();count+=1
  if not any(e>1 and (N-r*identity_matrix(K,3)).right_kernel().dimension()<e for q,e in fac if q.degree()==1 for r in[-q[0]]):continue
  key=tuple(N.list());
  if key in seen:continue
  seen.add(key);ans=[]
  # Independent reversed stratification: first X!=0, then X=0,Y!=0, then X=Y=0.
  for V,closed in [(vector(R,[1,s,t]),[]),(vector(R,[s,1,t]),[s**64]),(vector(R,[s,t,1]),[s**64,t**64])]:
   W=N*V;eq=[V[i]*W[j]-V[j]*W[i]for i,j in[(0,1),(0,2),(1,2)]]+[sum(v**28 for v in V)]+closed;I=R.ideal(eq);dim=I.vector_space_dimension();red=I.radical().vector_space_dimension();ans.append((int(dim),int(red)))
  rows.append({'matrix_index':mi,'G_index':gi,'H_index':hj,'charpoly':str(f),'strata_lengths_and_reduced_lengths':ans,'total_fixed_scheme_length':sum(a for a,b in ans),'geometric_fixed_point_count':sum(b for a,b in ans),'trace':2-sum(a for a,b in ans)})
  if any(a>b for a,b in ans):break
 if rows and rows[-1]['total_fixed_scheme_length']>rows[-1]['geometric_fixed_point_count']:break
 if len(rows)>8:break
assert rows;assert any(x['total_fixed_scheme_length']>x['geometric_fixed_point_count']for x in rows)
(P/'wild-fixed-locus-v1.json').write_text(json.dumps({'schema':'Theory401GeometryWildFixedReview-v1','searched_group_products':count,'samples':rows,'conclusion':'Wild local multiplicities cannot be replaced by fixed-point counts. This independent reversed-chart attack validates that guard; it does not independently resummon all 27440 products.','automatic_promotions':0},indent=2)+'\n');print('PASS',count,rows[-1])
