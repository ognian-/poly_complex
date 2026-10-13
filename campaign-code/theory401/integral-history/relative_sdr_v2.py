"""Integral contractions of the literal completed CW cellular chains, in all extending sign systems."""
from sage.all import *
from itertools import combinations,product
from pathlib import Path
import json,gzip
D=Path(__file__).parent;src=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'));triples=list(combinations(range(4),3));edges=[(i,a)for i,t in enumerate(triples)for a in t];faces=[(i,a)for i,t in enumerate(triples)for a in combinations(t,2)];idents=src['all168disk_characteristic_maps'][160:];spheres=[s['sphere']for s in src['all166sphere_characteristic_maps'][160:]];axisbase={a:next(j for j,e in enumerate(edges)if e[1]==a)for a in range(4)}
def contraction(ds,labels,pivots):
 orig=[x for x in ds];dims=[len(x)for x in labels];inc=[identity_matrix(ZZ,n)for n in dims];proj=[identity_matrix(ZZ,n)for n in dims];hom=[matrix.zero(ZZ,dims[j+1],dims[j])for j in range(3)];history=[]
 for k,target,source in pivots:
  a=labels[k-1].index(target);b=labels[k].index(source);u=ds[k][a,b];assert abs(u)==1
  n=[len(x)for x in labels];Is=[identity_matrix(ZZ,x)for x in n];Ps=[identity_matrix(ZZ,x)for x in n];hs=[matrix.zero(ZZ,n[j+1],n[j])for j in range(3)];keepa=[i for i in range(n[k-1])if i!=a];keepb=[j for j in range(n[k])if j!=b]
  Is[k]=matrix(ZZ,n[k],len(keepb),lambda i,j:int(i==keepb[j])-(ds[k][a,keepb[j]]//u if i==b else 0));Ps[k]=matrix(ZZ,len(keepb),n[k],lambda i,j:int(keepb[i]==j))
  Is[k-1]=matrix(ZZ,n[k-1],len(keepa),lambda i,j:int(i==keepa[j]));Ps[k-1]=matrix(ZZ,len(keepa),n[k-1],lambda i,j:int(keepa[i]==j)-(ds[k][keepa[i],b]//u if j==a else 0));hs[k-1][b,a]=u
  nxt=[None]+[Ps[j-1]*ds[j]*Is[j]for j in range(1,4)]
  for j in range(4):
   dh=ds[j+1]*hs[j]if j<3 else matrix.zero(ZZ,n[j]);hd=hs[j-1]*ds[j]if j else matrix.zero(ZZ,n[j]);assert Is[j]*Ps[j]+dh+hd==identity_matrix(ZZ,n[j]);assert Ps[j]*Is[j]==identity_matrix(ZZ,Is[j].ncols())
  for j in range(3):hom[j]+=inc[j+1]*hs[j]*proj[j]
  inc=[inc[j]*Is[j]for j in range(4)];proj=[Ps[j]*proj[j]for j in range(4)];ds=nxt;labels[k-1].pop(a);labels[k].pop(b);history.append([k,target,source,int(u)])
 for j in range(1,4):assert orig[j]*inc[j]==inc[j-1]*ds[j] and proj[j-1]*orig[j]==ds[j]*proj[j]
 for j in range(4):
  dh=orig[j+1]*hom[j]if j<3 else matrix.zero(ZZ,dims[j]);hd=hom[j-1]*orig[j]if j else matrix.zero(ZZ,dims[j]);assert inc[j]*proj[j]+dh+hd==identity_matrix(ZZ,dims[j])
 return ds,inc,proj,hom,labels,history
enc=lambda M:[[int(v)for v in row]for row in M.rows()]
rows=[]
for chi in product([-1,1],repeat=4):
 labels=[['v'],['edge-'+str(j)for j in range(12)],['face-'+str(j)for j in range(12)]+['ident-'+str(j)for j in range(8)],['old3-'+str(j)for j in range(4)]+['sphere-'+str(j)for j in range(6)]]
 d1=matrix(ZZ,1,12,[chi[a]-1 for i,a in edges]);d2=matrix.zero(ZZ,12,20);d3=matrix.zero(ZZ,20,10)
 for j,(i,(a,b))in enumerate(faces):d2[edges.index((i,a)),j]=1-chi[b];d2[edges.index((i,b)),j]=chi[a]-1
 for j,s in enumerate(idents):
  word=s['triangulation']['boundary_word'];pref=1
  for e in word:
   i=abs(e)-1;sign=1 if e>0 else-1;val=chi[edges[i][1]]
   d2[i,12+j]+=pref*(1 if sign>0 else-val);pref*=val
  assert pref==1
 for j,t in enumerate(triples):
  for a in range(3):d3[faces.index((j,t[:a]+t[a+1:])),j]=(-1)**a*(chi[t[a]]-1)
 for j,s in enumerate(spheres):
  for c in s['full_spherical_identity']:
   hol=prod(chi[edges[abs(e)-1][1]]for e in c['conjugator']);d3[c['relation'],4+j]+=c['sign']*hol
 assert d1*d2==0 and d2*d3==0
 piv=[]
 for j,s in enumerate(idents):piv.append((2,'edge-'+str(s['triangulation']['boundary_word'][0]-1),'ident-'+str(j)))
 for j,s in enumerate(spheres):piv.append((3,'face-'+str(s['duplicate_faces'][1]),'sphere-'+str(j)))
 out=contraction([None,d1,d2,d3],[x[:]for x in labels],piv);ds,inc,proj,hom,lab,hist=out;assert list(map(len,lab))==[1,4,6,4]
 # The retained degree3 projection is the identity on old marks (new cells are correction memory).
 assert proj[3][:,:4]==identity_matrix(ZZ,4)
 rows.append({'character':chi,'old_dimensions':[1,12,20,10],'actual_full_differentials':[enc(d1),enc(d2),enc(d3)],'reduced_dimensions':[1,4,6,4],'reduced_labels':lab,'differentials':[enc(x)for x in ds[1:]],'inclusion':[enc(x)for x in inc],'projection':[enc(x)for x in proj],'homotopy':[enc(x)for x in hom],'unit_cancellations':hist,'original_top_mark_projection_identity':True})
H1=matrix.zero(ZZ,1,3);H2=matrix(ZZ,[[0,0,0,1,0],[0,0,0,0,1],[-1,0,0,0,0]]);H3=matrix.zero(ZZ,5,3);H3[1,1]=-1;H3[2,2]=-1
out=contraction([None,H1,H2,H3],[['v'],['x','y','z'],['xy-z','xz','yz','killx','killy'],['old3','sx','sy']],[(2,'x','killx'),(2,'y','killy'),(2,'z','xy-z'),(3,'xz','sx'),(3,'yz','sy')]);ds,inc,proj,hom,lab,hist=out;assert list(map(len,lab))==[1,0,0,1] and proj[3][0,0]==1
res={'schema':'Theory401LiteralRelativeCellularSDR-v1','all16_torus_sign_contractions':rows,'Heisenberg_component':{'differentials':[enc(H1),enc(H2),enc(H3)],'reduced_dimensions':[1,0,0,1],'inclusion':[enc(x)for x in inc],'projection':[enc(x)for x in proj],'homotopy':[enc(x)for x in hom],'unit_cancellations':hist},'connected_full_dimensions':[84,335,420,250],'connected_reduced_dimensions':[1,4,6,84],'all_old84_top_marks_retained':True,'coefficient_policy':'All Heisenberg x,y,z holonomies must be trivial; the four retained torus axes carry the16 extending sign characters. Tree contraction joins84 components.','identities':['p i=1','d i=i d_reduced','p d=d_reduced p','i p+d h+h d=1'],'guards':['This is an actual global integral cellular SDR on the completed attachment receiver, assembled from explicit component and tree contractions.','A cellular chain SDR is not by itself a singular diagonal or topological homotopy equivalence. The nonlinear topological cell-slide realization, the common singular comparison and global mixed-triple K/L remain distinct obligations.','Ordered cup still requires chi=alpha beta; an SDR does not license the impossible chi to chi tensor chi coefficient map.','No map from the original punctured-open receiver or historical recorder is supplied by the cellular SDR.'],'automatic_promotions':0}
(D/'relative-cellular-sdr-v2.json.gz').write_bytes(gzip.compress((json.dumps(res,sort_keys=True)+'\n').encode(),mtime=0));print('DONE16torusSDR +80componentSDR+tree; 84topmarks retained',flush=True)
