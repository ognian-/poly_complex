from sage.all import *
from itertools import combinations,permutations
from pathlib import Path
import sys,json
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory345_overlap as C
# Rational extension of exact addressed cubical differential/AW, retaining the ambient4 distinction.
def bd(deg,cc):return {j:sum(v*cc.get(i,0)for i,v in C._boundary(deg+1,{j:1}).items())for j in range(81*binomial(4,deg+1))}
def cup(p,a,q,b):
 out={}
 for j in range(81*binomial(4,p+q)):
  v,dirs=C._decode(p+q,j);z=0
  for left in combinations(dirs,p):
   right=tuple(k for k in dirs if k not in left);rv=list(v)
   for k in left:rv[k]=(rv[k]+1)%3
   sg=(-1)**sum(y<x for x in left for y in right);z+=sg*a.get(C._address(v,left),0)*b.get(C._address(tuple(rv),right),0)
  if z:out[j]=z
 return out
eta=[];seam=[];gauge=[]
for a in range(4):
 e={j:QQ(1)/3 for j in range(324)if C._decode(1,j)[1]==(a,)};c=C.seam_cochain((a,));f={j:QQ(C._decode(0,j)[0][a])/3 for j in range(81)};df=bd(0,f)
 assert all(e.get(j,0)-c.get(j,0)==df.get(j,0)for j in range(324));assert all(z==0 for z in bd(1,e).values());eta.append(e);seam.append(c);gauge.append(f)
checks=[]
for a,b in permutations(range(4),2):
 # eta_a eta_b -c_a c_b=d(f_a cup eta_b-c_a cup f_b).
 x=cup(0,gauge[a],1,eta[b]);z=cup(1,seam[a],0,gauge[b]);H={j:x.get(j,0)-z.get(j,0)for j in set(x)|set(z)};dh=bd(1,H);ee=cup(1,eta[a],1,eta[b]);cc=cup(1,seam[a],1,seam[b]);assert all(ee.get(j,0)-cc.get(j,0)==dh.get(j,0)for j in range(486));checks.append({'axes':[a,b],'cup_difference_coboundary':True})
vols=[]
for perm in permutations(range(4)):
 a=eta[perm[0]];b=seam[perm[0]]
 for i,k in enumerate(perm[1:],1):a=cup(i,a,1,eta[k]);b=cup(i,b,1,seam[k])
 va=sum(a.values());vb=sum(b.values());sg=(-1)**sum(perm[i]>perm[j]for i in range(4)for j in range(i+1,4));assert va==vb==sg;vols.append({'ordered_axes':perm,'ambient_integral':int(va)})
metrics=[]
for r in [[1,1,1,1],[1,4,1,4]]:
 G=diagonal_matrix(QQ,[QQ(z)/9 for z in r]);vol=sqrt(G.det());H=vol*G.inverse();metrics.append({'current_period_metric':list(map(list,G.rows())),'flat_tangent_metric_if_explicitly_chosen':list(map(list,G.rows())),'flat4volume':str(vol),'actual_L2_H1_Hodge_Gram_for_that_flatmetric':list(map(list,H.rows())),'variance_guard':'CurrentseammetricG isnot automaticallycochainHodgemetric: integratingconstant1forms producesvolume*inverseG.'})
out={'schema':'Theory416ActualCompactCubicalDeRhamCup-v1','status':'PASS','automatic_promotions':0,'receiver':'Actualperiodic3^4 cubical3skeleton and separately declared ambient4torus R4/Z4. Originalpunctured/openK andHeisenberginversecomparison remain distinct.','rational_cochains_eta':[{str(j):str(x)for j,x in z.items()}for z in eta],'integral_seams':seam,'explicit0gauges':[{str(j):str(x)for j,x in z.items()}for z in gauge],'identity':'Integral(dx_a) on eachpositiveaxisedge=1/3; eta_a-seam_a=d(vertex_a/3). Thisisanactualcochaincomparisoninoriginalcubicaladdresses.','cup_homotopies':checks,'ambient4cup_orientation_checks':vols,'metric_variance_checks':metrics,'complex_period_map':'For suppliedtau inupperhalfplane, x->(x0+tau*x1,x2+tau*x3) defines the markedquotientcomparison; formsdz1=eta0+tau eta1,dz2=eta2+tau eta3. Thisparametricconstructor doesnotdetermineoriginalunspecifiedtau.','hostile':'No4fundamentalchainisadjoinedto3skeleton; ambient4integralsarenotH4ofsource. CurrentmetricandL2cochainHodgeGram are dualup tovolumeandcannotbeidentifiedbycoordinates alone.','remaining':'OriginalEperiodpin, originalK/H2 and175inverse/residue80markmaps, actualcompilerisogenyandrelative18/special84/original134 comparison.'}
(D/'compact-derham-cup-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS actualcubicaleta/seamgauges 12cuphomotopies24ambientorientationsmetricvariance')
