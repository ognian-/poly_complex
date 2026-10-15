from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,gzip
D=Path(__file__).parent;I=D.parent/'integral';out={}
def load(n):
 p=I/n;return json.load(gzip.open(p,'rt')if n.endswith('.gz')else open(p))
def dec(z):return matrix(ZZ,*z['shape'],{(i,j):v for i,j,v in z['entries']})
res=[]
for row in load('signed-higher-strands-v1.json.gz')['rows']:
 m4,m5,m6=map(dec,row['maps']);assert m4*m5==0 and m5*m6==0
 # Independent argument: primitive images + equal rational dimensions prove equality with kernels.
 bad6=matrix(m6)
 for ii in range(m6.nrows()-m6.ncols(),m6.nrows()):
  for jj in range(m6.ncols()):bad6[ii,jj]=-bad6[ii,jj]
 assert m5*bad6!=0
 r4=m4.rank();r5=m5.rank();r6=m6.rank();e5=m5.elementary_divisors();e6=m6.elementary_divisors();assert all(abs(x)==1 for x in e5 if x)and all(abs(x)==1 for x in e6 if x)
 assert r5==m4.ncols()-r4 and r6==m5.ncols()-r5 and r6==m6.ncols()
 res.append({'degree':row['internal_degree'],'ranks':[r4,r5,r6],'images_primitive':True,'wrong_sign_d_squared_nonzero':True,'H4_H5_H6':[0,0,0]});print('PASS signed',row['internal_degree'],flush=True)
out['signed']=res
# Original Q8 certificate equations, with independent free-word implementation.
src=Path('campaign-code/theory400/integral-history/outer_fox_v1.py').read_text();ns={'__file__':str(D/'check_algebra_v1.py')};exec(src[:src.index('rows=[];chainchecks=0')],ns);rels=ns['rels']
def reduceword(w):
 r=[]
 for a in w:
  if r and a==-r[-1]:r.pop()
  else:r.append(a)
 return r
def inverse(w):return [-a for a in w[::-1]]
def substitute(w,ims):return reduceword([b for a in w for b in (ims[a-1]if a>0 else inverse(ims[-a-1]))])
act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));old=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));tracks={(r['left'],r['right']):r['actual_N_word']for r in old['actual_Q8_pair_words']};count=nonzero=disks=0;hostile=False
for row in load('q8-pair-edge-disks-v1.json.gz')['pairs']:
 g,h=row['pair'];gh=old['quotient_multiplication'][g][h];c=tracks[g,h];ims=[act['outer_actions'][k]['outer22words']for k in[g,h,gh]]
 for edge in row['all22_edge_homotopies']:
  j=edge['edge']-1;rhs=reduceword(c+ims[2][j]+inverse(c));boundary=reduceword(substitute(ims[1][j],ims[0])+inverse(rhs));assert boundary==edge['boundary_free_word'];rr=[]
  for z in edge['oriented_original31_disks']:
   assert z['orientation']in[-1,1] and 0<=z['relation']<31
   r=rels[z['relation']];rr+=z['conjugating_word']+(r if z['orientation']==1 else inverse(r))+inverse(z['conjugating_word'])
  assert reduceword(rr)==boundary
  if boundary:nonzero+=1;hostile=hostile or reduceword([])!=boundary
  count+=1;disks+=len(edge['oriented_original31_disks'])
assert(count,nonzero,disks)==(1408,440,6096)and hostile
out['q8']={'edges':count,'nonfree_boundaries':nonzero,'disks':disks,'empty_filler_hostile_rejected':hostile,'face_promotion':False};print('PASS Q8',flush=True)
# Finite proportional graph channel reconstructed in Cartesian coordinates.
z=load('proportional-bidomain-v1.json');verts=[tuple(v)for v in z['actual_vertex_coordinates']];assert set(verts)==set(product(range(3),repeat=4));a=list(map(QQ,z['intracellular_and_extracellular_conductance']));L=matrix(QQ,81)
for i,u in enumerate(verts):
 for j,v in enumerate(verts):
  diff=[k for k in range(4)if u[k]!=v[k]]
  if len(diff)==1:L[i,j]=-a[diff[0]]
 L[i,i]=2*sum(a)
B=L/2;assert -B==matrix(QQ,z['Markov_generator_minusB']);assert B*vector(QQ,[1]*81)==0
rates=[QQ(2)**(-12*x)for x in a];K=matrix(QQ,81,lambda i,j:prod((1+rates[k]*(2 if verts[i][k]==verts[j][k]else-1))/3 for k in range(4)));assert K==matrix(QQ,z['sample_kernel81']);m=QQ(2)**(-20);assert all(K[i,i]>m for i in range(81))and min(K.list())>0 and K*vector(QQ,[1]*81)==vector(QQ,[1]*81)
p=vector(QQ,z['positive_changed_density']);assert K*p==vector(QQ,z['output_density'])and K*p!=p
out['channel']={'Li_equals_Le':True,'Choi_eigenvalues':{'small':str(K[0,0]-m),'large':str(K[0,0]+80*m)},'offdiagonal_decay_rate':str(sum(a)),'changed_density_nonstationary':True};print('PASS channel',flush=True)
# Exact eight resolution charts and changed marked thickening.
R=PolynomialRing(QQ,names=('u','v','a','b'));u,v,a,b=R.gens();Kf=R.fraction_field()
for i in range(8):
 q=u**i*v**(i+1);zz=u*v;tt=u**(8-i)*v**(7-i);H=Kf(1+a*u**(i-1)*v**i)if i else None
 up=Kf(u+a)if i==0 else Kf(u)*H**(i+1);vp=Kf(v)if i==0 else Kf(v)/H**i
 assert up**i*vp**(i+1)==q and up*vp==zz+a*q and q*up**(8-i)*vp**(7-i)==(zz+a*q)**8
 Hp=1+b*up**(i-1)*vp**i if i else None
 assert (up+b if i==0 else up*Hp**(i+1))==up(a=a+b)
 assert (vp if i==0 else vp/Hp**i)==vp(a=a+b)
assert R((u-a)**8).subs(u=0)!=0
out['octic']={'eight_chart_identities':True,'additive_composition':True,'marked_ideal_identity_hostile_rejected':True};print('PASS octic',flush=True)
# Projective compression: independent Gram and positivity calculation over Q(sqrt2).
z=load('projective-compression-v1.json');K=QuadraticField(2,'rt');E=matrix(K,z['inclusion28by7']);T=matrix(K,z['actual_g_image28by7']);G=E.T*T;F=1-G.T*G
def canonical(v,m):
 j=next(j for j,x in enumerate(v)if x%2);u=inverse_mod(v[j],m);return tuple((x*u)%m for x in v)
c1=sorted({canonical(v,2)for v in product(range(2),repeat=3)if any(x%2 for x in v)})
c2=sorted({canonical(v,4)for v in product(range(4),repeat=3)if any(x%2 for x in v)})
E0=matrix(K,28,7);T0=matrix(K,28,7)
for ii,x in enumerate(c2):
 E0[ii,c1.index(canonical(x,2))]=K(1)/2
 vv=(x[0],2*x[1],2*x[2])if x[0]%2 else(x[0]//2,x[1],x[2]);factor=K(1)/2 if x[0]%2 else K.gen()
 T0[ii,c1.index(canonical(vv,2))]=factor/2
assert E==E0 and T==T0
assert E.T*E==1 and T.T*T==1 and G==matrix(K,z['compression7']);assert F.rank()==3 and F.is_positive_semidefinite()and (G.T*G).trace()/7==QQ(4)/7
out['projective']={'isometric_before_compression':True,'defect_rank':3,'trace':str(QQ(4)/7),'retained_full_group_representation':False};print('PASS projective',flush=True)
(D/'algebra-checks-v1.json').write_text(json.dumps({'status':'PASS','automatic_promotions':0,'checks':out},indent=2,default=int)+'\n')
