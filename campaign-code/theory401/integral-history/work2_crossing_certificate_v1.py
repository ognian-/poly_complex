from pathlib import Path
from fractions import Fraction as Q
from sage.all import *
from itertools import product,combinations
import json,gzip,sys
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w);P=PolynomialRing(QQ,'t');t=P.gen();old=json.load(open('campaign-code/theory400/integral-history/work2-next-wall-v1.json'));oR=P(old['radius']);wall=QQ(967600)/347;end=QQ(2800);R=(54800-t)/940000
raw=json.load(gzip.open(D/'work2-primary-2800-v1.json.gz','rt'));allq=json.load(gzip.open(D/'work2-all2800-v1.json.gz','rt'));winner=allq['all_secondary_results'][allq['winner_indices'][0]];n=vector(QQ,winner['integer_periods']);p0=vector(QQ,raw['periods']);oldn=json.load(gzip.open('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));on=vector(QQ,oldn['all_secondary_results'][oldn['winner_indices'][0]]['integer_periods']);oldx=vector(P,[P(x)for x in old['full324']]);period=A*oldx+on;assert vector(QQ,[x(end)for x in period])==p0 and R(wall)==oR(wall)
sol=ns['M']['exact_sector']([Q(str(period[i](wall)-n[i]))for i in range(85)],[Q(str(v))for v in w],True);assert QQ(sol['radius'])==R(wall);v0=vector(QQ,[sol['primal'].get(i,0)for i in range(324)]);v1=vector(QQ,[QQ(v)*w[i]for i,v in enumerate(winner['scaled_minimizer'])]);aff=vector(P,v0)+(t-wall)/(end-wall)*vector(P,v1-v0);assert A*aff==period-n
for ep in[wall,end]:assert max(abs(aff[i](ep))/w[i]for i in range(324))<=R(ep)
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];boxes=[list(range(ceil(min((period[i]-norms[i]*R)(wall),(period[i]-norms[i]*R)(end))),floor(max((period[i]+norms[i]*R)(wall),(period[i]+norms[i]*R)(end)))+1))for i in range(85)];sectors=[list(n)for n in product(*boxes)if sum(n[:81])==0];ys=[vector(QQ,y)for y in{tuple(z['dual'])for z in raw['solved_sectors']}];cert=[]
for nn in sectors:
 for y in ys:
  gap=sum((period[i]-nn[i])*y[i]for i in range(85))-R
  if min(gap(wall),gap(end))>=0:cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap),'endpoint_min':str(min(gap(wall),gap(end)))});break
 else:raise AssertionError(('missingglobalcertificate',nn))
# Actual chosen coefficient metrics and Cayley-Menger at the new globally certified point.
x=v1;oldpoint=vector(QQ,[v(end)for v in oldx]);u=vector(QQ,[x[i]/w[i]for i in range(324)]);v=vector(QQ,[oldpoint[i]/w[i]for i in range(324)]);G=matrix(QQ,[[u*u,u*v],[u*v,v*v]]);cm=matrix(QQ,[[0,1,1,1],[1,0,u*u,v*v],[1,u*u,0,(u-v)*(u-v)],[1,v*v,(u-v)*(u-v),0]]);assert cm.det()==-4*G.det() and G.det()>0
sys.path.insert(0,'apoly');import theory345_overlap as C
verts=list(product(range(3),repeat=4));axes=list(combinations(range(4),3));st=[]
for a in verts:
 perm=[0]*324
 for vv in verts:
  ww=tuple((vv[i]+a[i])%3 for i in range(4))
  for I in axes:perm[C._address(vv,I)]=C._address(ww,I)
 st.append({'translation':a,'weight_preserving':all(w[perm[i]]==w[i]for i in range(324)),'fixes_actual_winner':all(x[perm[i]]==x[i]for i in range(324)),'fixes_new_face':{(perm[i],sg)for i,sg in winner['active_bounds']}==set(map(tuple,winner['active_bounds']))})
res={'schema':'Theory401Work2TrueIntegerSectorCrossing-v1','interval':[str(wall),str(end)],'old_radius':str(oR),'new_global_radius':str(R),'crossing_is_actual_primary_change':True,'complete_interval_sector_count':len(sectors),'interval_integer_boxes':boxes,'all_sector_lower_bounds':cert,'new_sector_primal_interpolation':list(map(str,aff)),'all85_mark_equations':True,'at2800_global_secondary':{'all81_compared':True,'unique':allq['unique'],'winner_index':winner['index'],'integer_periods':winner['integer_periods'],'full324_minimizer':list(map(str,x)),'radius':allq['primary_radius'],'energy':allq['best_energy'],'active_bounds':winner['active_bounds']},'ordered_actual_Gram':[[str(v)for v in row]for row in G.rows()],'ordered_vectors':['new global secondary winner at2800','old active13minus affine candidate at2800'],'Cayley_Menger':str(cm.det()),'Gram_determinant':str(G.det()),'all81_deck_translation_tests':st,'weighted_symmetry_group':sum(z['weight_preserving']for z in st),'actual_point_stabilizer':sum(z['fixes_actual_winner']for z in st),'active_face_stabilizer':sum(z['fixes_new_face']for z in st),'guards':['Global primary radius is certified on the entire closed interval; global secondary winner is certified at the actual point2800. The interpolation is a primary witness, not a secondary minimizer branch.','The old midpoint cap was conservative, but967600/347 is now identified as a true primary-sector change because new radius is strictly smaller to its right.','Full multiparameter stabilizer fan, secondary switch time on the tie wall, original smooth metric/state/clock and cable closed-core comparison remain separate.'],'automatic_promotions':0};(D/'work2-crossing-certificate-v1.json').write_text(json.dumps(res,indent=2)+'\n');print('DONEglobalprimaryinterval',len(sectors),'newpointwinner',winner['index'],'stabilizer',res['actual_point_stabilizer'],flush=True)
