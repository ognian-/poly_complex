from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,sys,os
os.chdir('/home/ogi-agent/github/poly_complex');D=Path('campaign-code/theory400/review-integral-root');out={'schema':'Theory400IndependentGeometricReview-v1','automatic_promotions':0}
def load(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
def record(k,v):
 out[k]=v;(D/'independent-geometric-results-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n');print(k,v,flush=True)
# Reconstruct original cycles from repository's native cell definitions, then independently test certificates.
sys.dont_write_bytecode=True;sys.path.insert(0,str(Path('apoly').resolve()));import theory348_integral as C
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]];A=matrix(QQ,[[c.get(i,0)for i in range(324)]for c in cycles]);rows=list(A.T.pivots());Ar=A.matrix_from_rows(rows);w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);P=PolynomialRing(QQ,'t');t=P.gen();r=load('campaign-code/theory400/integral-history/work2-next-wall-v1.json');x=vector(P,r['full324']);u=vector(P,[x[i]/w[i]for i in range(324)]);R=P(r['radius']);lo,hi=map(QQ,r['global_interval']);old=load('campaign-code/theory399/integral-history/work2-next-wall-v1.json');xo=vector(P,old['full324']);assert Ar*x==Ar*xo;assert vector(QQ,[q(lo)for q in x])==vector(QQ,[q(lo)for q in xo]);act=r['active_bounds'];free=set(range(324))-{i for i,sg in act}
for j,end in enumerate([lo,hi]):
 uu=vector(QQ,[q(end)for q in u]);grad=2*uu+B.T*vector(QQ,r['endpoint_multipliers'][j]);assert all(grad[i]==0 for i in free);assert all(sg*grad[i]<=0 for i,sg in act);assert max(abs(v)for v in uu)<=R(end)
for g in r['all80_energy_gaps']:
 q=P(g['gap']);assert q.degree()<=2 and q[2]<=0 and min(q(lo),q(hi))>0
for g in r['all162_exclusions']:
 q=P(g['gap']);assert q.degree()<=1 and min(q(lo),q(hi))>0
rr=load('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz');win=rr['all_secondary_results'][rr['winner_indices'][0]];n=vector(QQ,win['integer_periods']);period=A*x+n;glob=load('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz');norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)];walls=[]
for i,box in enumerate(glob['integer_boxes']):
 lower,upper=period[i]-norms[i]*R,period[i]+norms[i]*R
 for q,sg,target in[(lower,-1,min(box)-1),(upper,1,max(box)+1)]:
  if sg*q[1]>0:
   rt=(target-q[0])/q[1]
   if rt>lo:walls.append((rt,i,sg,target))
 assert set(range(ceil(min(lower(lo),lower(hi))),floor(max(upper(lo),upper(hi)))+1)).issubset(set(box))
first=min(walls);assert first==(QQ(967600)/347,0,-1,-1);assert hi==(lo+first[0])/2;assert hi<first[0]<QQ(r['uncapped_kkt_end']);assert (period[0]-norms[0]*R)(first[0])==-1
record('Work2',dict(coordinate_match=324,changed_derivatives=sum(x[i][1]!=xo[i][1]for i in range(324)),KKT_endpoints=2,concave_positive_competitor_gaps=80,linear_positive_sector_exclusions=162,box_envelopes=85,first_box_boundary=str(first[0]),first_box_row=0,new_integer_candidate=-1,cap_is_midpoint=True,metadata_error='actual_wall_type says dual multiplier feasibility boundary, but serialized global_interval end is a strict interior certificate cap',uncapped_KKT_endpoint_independent_optimality_not_rerun=True))
# Literal fans and identities among relations, read without producer reuse.
r=load('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json')
def inverse(w):return[-v for v in w[::-1]]
def red(w):
 stack=[]
 for a in w:
  if stack and stack[-1]==-a:stack.pop()
  else:stack.append(a)
 return stack
for d in r['all168disk_characteristic_maps']:
 tr=d['triangulation'];wrd=tr['boundary_word'];N=3*len(wrd);assert tr['interior_vertex']==N;assert tr['boundary_subedges']==[[a,j]for a in wrd for j in range(3)];assert tr['triangles']==[[N,j,(j+1)%N]for j in range(N)]
for s in r['all166sphere_characteristic_maps']:
 rels=r['local_Heisenberg_original_relators']if isinstance(s['component'],int)else r['torus_original_and_identification_relators'];ww=[]
 for c in s['sphere']['full_spherical_identity']:
  q=rels[c['relation']];g=c['conjugator'];ww+=g+(q if c['sign']==1 else inverse(q))+inverse(g)
 assert red(ww)==[]
valid=[]
for chi in product([-1,1],repeat=12):
 if all(prod(chi[abs(a)-1]for a in word)==1 for word in r['torus_original_and_identification_relators']):valid.append(chi)
assert len(valid)==16;heis=[]
for chi in product([-1,1],repeat=3):
 if all(prod(chi[abs(a)-1]for a in word)==1 for word in r['local_Heisenberg_original_relators']):heis.append(chi)
assert heis==[(1,1,1)]
record('characteristic_fans',dict(disk_fans=168,freely_closing_sphere_identities=166,extending_torus_characters=16,extending_Heisenberg_characters=1,global_cellular_KL_not_inferred=True))
# New AS local geometry through an independent projective formal chart at infinity.
R3=PowerSeriesRing(GF(3),'t',default_prec=16);tt=R3.gen().add_bigoh(16);uu=R3(0).add_bigoh(16)
for k in range(16):uu=tt**4+uu**3-tt**2*uu**2
assert(uu-uu**3-tt**4+tt**2*uu**2).valuation()>=16
traces={};ints={}
for a,b in product(range(3),repeat=2):
 if a==b==0:traces[(a,b)]=6;continue
 cc=GF(3)(a)+GF(3)(b*(b-1))/GF(3)(2);tp=(tt+b*uu)/(1+b*tt+cc*uu);mult=int((tp-tt).valuation());assert mult==(5 if b==0 else 2);ints[str((a,b))]=mult;traces[(a,b)]=2-mult
K=CyclotomicField(3);z=K.gen();multiplicities={str((r,s)):sum(traces[a,b]*z**(-r*a-s*b)for a,b in product(range(3),repeat=2))/9 for r,s in product(range(3),repeat=2)};assert all(v==(0 if r==0 else 1)for (r,s),v in[(eval(k),v)for k,v in multiplicities.items()])
record('AS',dict(projective_chart='u-u^3=t^4-t^2*u^2, t=Y/V, u=Z/V',formal_precision=16,local_intersections=ints,character_multiplicities=multiplicities,genus='smooth plane quartic, genus3',marked_char0_obstruction='faithful finite point stabilizer in characteristic0 is cyclic; full C3xC3 action is excluded',abstract_normalform_not_geometric_primitive_basis=True))
