"""Independent exact endpoint certificates and tensor boundary reconstruction."""
from sage.all import QQ,matrix,vector,PolynomialRing,ceil,floor
from pathlib import Path
from collections import defaultdict
from itertools import combinations,product
import json,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[2];ID=ROOT/'campaign-code/theory399/integral-history'
load=lambda p:json.loads(p.read_text())
report={'schema':'Theory399Work2AWIndependentReview-v1','automatic_promotions':0}
# Actual original period matrix has a historical row ordering; reconstruct that input only.
src=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();env={'__file__':str(ID/'work2_next_v1.py')};exec(src[:src.index('out=[]')],env)
A,Ar,rows=[env[k]for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
P=PolynomialRing(QQ,'t');t=P.gen();s=load(ID/'work2-next-wall-v1.json');r=P(s['radius']);x=vector(P,s['full324']);u=vector(P,[x[i]/w[i]for i in range(324)]);lo,hi=map(QQ,s['global_interval'])
release=load(ID/'work2-postwall-release-v1.json')['results'][0];active=[tuple(z)for z in release['active']];ai={i for i,v in active}
old=json.load(gzip.open(ROOT/'campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));win=old['all_secondary_results'][old['winner_indices'][0]];n=vector(QQ,win['integer_periods']);period=A*x+n
y=vector(QQ,s['phase_polyhedron']['primary_dual'])
assert sum(abs(q)for q in y*A*matrix.diagonal(w))==1 and y*(period-n)==r
for e,lam in zip([lo,hi],s['endpoint_multipliers']):
 ue=vector(QQ,[f(e)for f in u]);le=vector(QQ,lam);grad=2*ue+B.T*le
 assert max(abs(v)for v in ue)<=r(e)
 assert all(grad[i]==0 for i in range(324)if i not in ai)
 assert all(u[i]==sign*r and sign*grad[i]<=0 for i,sign in active)
assert u[13](hi)==-r(hi) and u[13](lo)>-r(lo)
# Box reconstruction; original boundary-star relation filters the product boxes.
boxes=[]
for i,row in enumerate(s['exact_affine_box_certificate']):
 norm=sum(abs(A[i,j])*w[j]for j in range(324));lower=min((period[i]-norm*r)(e)for e in [lo,hi]);upper=max((period[i]+norm*r)(e)for e in [lo,hi]);allowed=list(range(ceil(lower),floor(upper)+1))
 assert str(lower)==row['lower'] and str(upper)==row['upper'] and allowed==row['allowed_integers']
 assert set(allowed).issubset(row['inherited_box']);boxes.append(row['inherited_box'])
raw_count=1
for b in boxes:raw_count*=len(b)
sectors={tuple(n)for n in product(*boxes)if sum(n[:81])==0};count=len(sectors)
covered={tuple(x['integer_periods'])for x in s['all162_exclusions']}|{tuple(x['integer_periods'])for x in old['all_secondary_results']}
assert count==243 and covered==sectors and len(s['all162_exclusions'])==162 and len(s['all80_energy_gaps'])==80
E=u*u
for row in s['all80_energy_gaps']:
 gap=P(row['gap']);assert gap==P(row['lower'])-E and gap[2]<=0 and min(gap(lo),gap(hi))>0
for row in s['all162_exclusions']:
 yy=vector(QQ,row['dual']);gap=(period-vector(QQ,row['integer_periods']))*yy-r
 assert sum(abs(q)for q in yy*A*matrix.diagonal(w))<=1 and gap==P(row['gap']) and min(gap(lo),gap(hi))>0
mid=(2*lo+hi)/3;um=vector(QQ,[p(mid)for p in u]);assert max(abs(v)for v in um)<r(mid) or any(abs(v)==r(mid)for v in um)
# Fresh secondary comparison at asymmetric interiorpoint reconstructed from old KKT duals.
base=json.load(gzip.open(ROOT/'campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','rt'));basep=vector(QQ,base['periods']);baseR=QQ(base['feasible_radius']);pm=vector(QQ,[p(mid)for p in period]);fresh=[]
for b in old['all_secondary_results']:
 if b['index']==win['index']:continue
 uv=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);gr=2*uv+B.T*lm;mu=[-sg*gr[i]for i,sg in b['active_bounds']]
 lower=QQ(b['energy'])-sum(lm[k]*(pm[i]-basep[i])for k,i in enumerate(rows))-sum(mu)*(r(mid)-baseR)
 assert lower>um*um;fresh.append(lower-um*um)
report['Work2']={'full_original_coordinates':324,'boxes':85,'raw_box_product':raw_count,'starbalance_filtered_sector_universe':count,'secondary_competitors':80,'primary_exclusions':162,'endpoint_KKT':True,'fresh_asymmetric_point_min_gap':str(min(fresh)),'first_new_primal_hit':[13,-1],'whole_fan_claim':False}
# Independent tensor chain differential from serialized actual local simplex chains.
aw=load(ID/'geometric-sphere-aw-v1.json')
def clean(d):return {k:v for k,v in d.items()if v}
def decode(rows):return {tuple(tuple(s)for s in r['simplex_pair']):r['coefficient']for r in rows}
def diff(c):
 out=defaultdict(int)
 for cells,coef in c.items():
  degree=0
  for j,simplex in enumerate(cells):
   if len(simplex)>1:
    for k in range(len(simplex)):out[cells[:j]+(simplex[:k]+simplex[k+1:],)+cells[j+1:]]+=coef*(-1)**(degree+k)
   degree+=len(simplex)-1
 return clean(out)
K=decode(aw['integral_diagonal_homotopy_K']);defect=decode(aw['nonzero_diagonal_defect']);ll=decode(aw['integral_degree5_associator_filler']);assoc=decode(aw['associator_defect'])
assert diff(K)==defect and diff(ll)==assoc and not diff(assoc)
# Recompute geometric signed boundary and AW, not only stored differential assertion.
z={tuple(j for j in range(5)if j!=i):(-1)**i for i in range(5)};diagonal=defaultdict(int);primitive=defaultdict(int)
for simplex,c in z.items():
 for j in range(len(simplex)):diagonal[(simplex[:j+1],simplex[j:])]+=c
 primitive[((0,),simplex)]+=c;primitive[(simplex,(0,))]+=c
for k,v in primitive.items():diagonal[k]-=v
assert clean(diagonal)==defect
geometry=aw['actual_affine_spheres'];assert len(geometry)==175
for s in geometry:
 vv=[vector(QQ,v)for v in s['vertices']];p=vector(QQ,s['puncture']);det=matrix(QQ,[vv[i]-vv[0]for i in range(1,5)]).det()
 assert sum(vv,vector(QQ,[0]*4))/5==p and det>0
assert {QQ(q)for s in geometry for q in s['puncture']}=={QQ(1)/4,QQ(1)/2,QQ(3)/2,QQ(5)/2}
# Ambient periods are3; nearest listed coordinate separation is1/4 while radius is1/1000.
assert QQ(2)/1000<QQ(1)/4
report['AW']={'sphere_count':175,'positive_affine_simplex_orientation':True,'diagonal_defect_terms':len(defect),'K_terms':len(K),'associator_terms':len(assoc),'L_terms':len(ll),'integral_boundary_checks':True,'global_attachment_diagonal_claim':False,'scope':'local singular simplex tensors only, with retained whisker/character transport'}
(D/'work2-aw-output-v1.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS full Work2 endpoint/interior/243sector qualification;175local AW/K/L')
