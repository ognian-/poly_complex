from pathlib import Path
from fractions import Fraction as Q
import json,gzip
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory384/integral-history/work2_offdiagonal_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);M,C,cycles,cochain=[ns[k]for k in('M','C','cycles','cochain')];w=[Q(1)+Q(i%3,5)for i in range(324)];adj=C.add((cycles[40],1),(cycles[41],1));adj_norm=sum(abs(v)*w[i]for i,v in adj.items());maxstar=sum(abs(v)*w[i]for i,v in cycles[41].items());print('norms',adj_norm,maxstar,flush=True)
wall=[(Q(9,20),(adj_norm-maxstar*Q(9,20))/(adj_norm+maxstar)),(Q(227,500),(adj_norm-maxstar*Q(227,500))/(adj_norm+maxstar))];points=wall+[(Q(9,20),Q(23,50)),(Q(47,100),Q(49,100))];old=json.load(gzip.open(D/'work2-metric-v1.json.gz'));shift=old['points'][1]['global_radius']['selected_integer_periods'];rows=[]
for ix,(a,b)in enumerate(points):
 for name,n in [('zero',[0]*85),('shift',shift)]:
  if ix==2 and name=='shift'or ix==3 and name=='zero':continue
  rhs=[Q(C.evaluate(cochain(a,b),c))-v for c,v in zip(cycles,n)];r=M['exact_sector'](rhs,w,True);target=(a+b)/adj_norm if name=='zero'else(1-b)/maxstar;assert r['radius']==target,(ix,name,r['radius'],target)
  rows.append(dict(point=ix,a=str(a),b=str(b),sector=name,integer_periods=n,radius=str(r['radius']),primal=M['enc'](r['primal']),dual=list(map(str,r['dual']))));print(ix,name,r['radius'],flush=True)
for tri,name in [([0,1,2],'zero'),([0,1,3],'shift')]:
 for ix in tri:
  a,b=points[ix];R=(a+b)/adj_norm if name=='zero' else (1-b)/maxstar
  assert min((1-a)/Q(49,5),(1-b)/Q(48,5),1/Q(49,5))>=R
out=dict(schema='Theory386AdjacentWork2Triangles-v1',weight='w_i=1+(i mod3)/5',adjacent_norm=str(adj_norm),star41_norm=str(maxstar),maximum_star_norm=str(Q(49,5)),wall_equation='48*a+131*b=83',vertices=[list(map(str,p))for p in points],zero_triangle=[0,1,2],shift_triangle=[0,1,3],certificates=rows,global_lower_bound='Ifallpunctureintegerszero,star40+41forces(a+b)/(83/5). Otherwisebalanceforcesapositiveinteger;at40itcostsatleast(1-a)/(49/5),at41atleast(1-b)/(48/5),elseatleast1/(49/5). Eachofthethreelowerboundsdominatesclaimedaffineradiusatallverticesandhencethroughoutits triangle. Compactintegerscannotalterthese bounds.',all_points_proof='Exactprimalvectorsatverticeswithfixedsectorinterpolateaffinely;theactivebranchradiusisaffineandtheweightedboxconvex. Hencebothentiretriangleshavecertifiedglobalpiecewiseaffineradius.',all85_periods=True,automatic_promotions=0)
(D/'work2-adjacent-triangles-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
