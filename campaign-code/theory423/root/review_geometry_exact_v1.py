"""Root independent checks of proposed geometry before atlas admission."""
from sage.all import *
import json,gzip,hashlib
from pathlib import Path
P=Path('campaign-code/theory423/geometry');H=Path('campaign-code/theory423/root')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
checks={}
# Reconstruct every cone separation from original catalog coordinates, rather
# than trusting the producer's recorded products or optimization status.
cat=read('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json')['generators']
new=read('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json')['new_class_rows']
sep=read(P/'orbit-cone-separator-output-v2.json')['rows']
assert len(cat)==174 and len(new)==len(sep)==132
for j,row in enumerate(sep):
 ell=row['separator'];assert row['index']==j and len(ell)==18
 pair=[sum(ZZ(a)*ZZ(b) for a,b in zip(ell,g['NS_coordinates']))for g in cat]
 target=sum(ZZ(a)*ZZ(b) for a,b in zip(ell,new[j]['class_vector']))
 assert pair==row['original_curve_pairings'] and min(pair)>=0
 assert target==row['new_class_pairing'] and target<0
checks['all132_exact_separators_reconstructed']=True
# Read the actual saved chain maps, construct the two differentials separately,
# and check the retraction identity. These are actual m2/m3 completed stalks.
Q=PolynomialRing(QQ,names=('q','t','v','b','c'));q,t,v,b,c=Q.gens();K=Q.fraction_field()
for row in read(P/'same-W-chain-overlap-output-v1.json')['rows']:
 m=row['m'];T=matrix(K,m,m,lambda i,j: 1 if i==j+1 else v if i==0 and j==m-1 else 0)
 A=q*(t*identity_matrix(K,m)-T);C=b*identity_matrix(K,m)-c*T
 d1=block_matrix([[A,C]]);d2=block_matrix([[C],[-A]])
 M={k:matrix(K,z)for k,z in row['maps'].items()}
 k1=matrix(K,[[v-t**m,b-c*t]]);k2=matrix(K,[[-(b-c*t)],[v-t**m]])
 assert d1*d2==0 and d1*M['i1']==M['i0']*k1 and d2*M['i2']==M['i1']*k2
 assert M['p0']*d1==k1*M['p1'] and M['p1']*d2==k2*M['p2']
 for j,dim in [(0,m),(1,2*m),(2,m)]:
  term=d1*M['h0'] if j==0 else d2*M['h1']+M['h0']*d1 if j==1 else M['h1']*d2
  assert term==identity_matrix(K,dim)-M['i'+str(j)]*M['p'+str(j)]
  assert M['p'+str(j)]*M['i'+str(j)]==identity_matrix(K,2 if j==1 else 1)
checks['actual_completed_chain_maps_and_changed_m4']=True
# Independent polynomial algebra for the larger Rosati exclusion.
Qab=PolynomialRing(QQ,names=('a','b'));a,b=Qab.gens();RR=PolynomialRing(Qab,'F');F=RR.gen();S=RR.quotient(F**4+9,'F');F=S.gen();V=-F**3/3
U=a*(F-V)+b*F**2
assert U*U==S(-6*a*a-9*b*b)+2*a*b*(F**3-3*F)
assert (F-V)**2==-6 and F**4==-9
assert not Qp(3,30)(QQ(1)/2).is_square() and not Qp(3,30)(QQ(1)/3).is_square()
checks['Rosati_algebra_and_Q3_square_obstructions']=True
# Inspect the complete recovered syzygy artifact: distinct original-domain
# pivots prove row independence in each disjoint multiplier block. Producer
# code independently multiplies every row; here we additionally verify that
# the serialized result retained the promised independent basis data.
manifest=read(P/'mixed-degree5-exact-output-v2.json')
path=manifest['kernel_artifact']['path'];total=0;seenblocks=set();allcols=set()
with gzip.open(path,'rt')as f:
 for line in f:
  row=json.loads(line);idx=row['column_indices'];assert not (set(idx)&allcols);allcols.update(idx);seenblocks.add(row['block']);pivots=[]
  for kr in row['kernel_basis']:
   cs=[16*t['relation_index']+t['multiplier_variable'] for t in kr]
   assert set(cs)<=set(idx) and len(set(cs))==len(cs)
   pivots.append(min(cs));total+=1
  assert len(set(pivots))==len(pivots)
assert seenblocks==set(range(128)) and total==9472 and len(allcols)==37312
checks['all128_serialized_kernel_bases_independent_pivots']=True
out=dict(schema='Theory423RootGeometryIndependentChecks-v1',status='PASS',checks=checks,qualification='Exact independent cone and chain/algebra checks; serialized mixed-basis independence complements the audited producer all-row multiplication, rather than claiming a second full kernel computation.',inputs=[pin(P/x)for x in ['orbit-cone-separator-output-v2.json','same-W-chain-overlap-output-v1.json','crystalline-fullrank-output-v1.json','mixed-degree5-exact-output-v2.json']],automatic_promotions=0)
p=H/'geometry-independent-checks-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(checks))
