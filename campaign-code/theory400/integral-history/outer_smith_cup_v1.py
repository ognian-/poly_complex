from sage.all import matrix,ZZ,GF,vector
from pathlib import Path
import json,gzip,importlib.util
D=Path(__file__).parent;spec=importlib.util.spec_from_file_location('extract',D/'outer_extract_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
new=json.load(gzip.open(D/'outer-fox-and-relation-disks-v1.json.gz','rt'));old=json.load(open('campaign-code/theory398/integral-history/sl2-full-augmented-cellular-action-v1.json'));oldacts={tuple(a['g']):a for a in old['all120_actions']};B=matrix(ZZ,old['relation_matrix']);SDR=json.load(gzip.open('campaign-code/theory398/root/arithmetic-smith-transfer-operators-v1.json.gz','rt'));i1,i2,p1,p2,h,d=[matrix(ZZ,SDR[k])for k in['inclusion1','inclusion2','retraction1','retraction2','homotopy','d']]
enc=lambda A:[[int(v)for v in row]for row in A.rows()]
rels=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))['relators'];F=GF(5);BF=B.change_ring(F);H1=BF.transpose().right_kernel_matrix();H2=BF.right_kernel_matrix();assert H1.nrows()==3 and H2.nrows()==12
cups=[]
for u in H1.rows():
 for v in H1.rows():
  vals=[]
  for r in rels:
   prefix=vector(ZZ,22);val=F(0)
   for a in r['amalgam_relator']:
    j=abs(a)-1
    if a<0:prefix[j]-=1
    val+=(1 if a>0 else -1)*(u*prefix)*v[j]
    if a>0:prefix[j]+=1
   vals.append(val)
  cups.append(vector(F,vals))
Cup=matrix(F,cups).transpose();paired=H2*Cup
rows=[];failures=[]
for a in new['outer_actions']:
 x=m.extract(a['quotient_matrix']);g=tuple(a['quotient_matrix']);A1,A2=matrix(ZZ,x['C1']),matrix(ZZ,x['C2']);assert B*A2==A1*B
 O1,O2=matrix(ZZ,oldacts[g]['C1']),matrix(ZZ,oldacts[g]['C2']);delta1,delta2=A1-O1,A2-O2;f1,f2=p1*delta1*i1,p2*delta2*i2
 K=matrix(ZZ,12,3);ok=True
 for j in range(3):
  if any(v%d[j,j] for v in f2.column(j)):ok=False;break
  K[:,j]=f2.column(j)/d[j,j]
 if ok and d*K==f1 and K*d==f2:
  H=h*delta1+i2*p2*delta2*h+i2*K*p1;assert B*H==delta1 and H*B==delta2
  comparison={'integral_chain_homotopy':enc(H),'reduced_homotopy':enc(K)}
 else:
  comparison={'integral_chain_homotopy_found':False,'reduced_difference1':enc(f1),'reduced_difference2':enc(f2)};failures.append(g)
 # Cup equivariance is tested on actual mod5 H2cycles, so coboundaries vanish.
 action1=matrix(F,[H1.row_module().coordinate_vector(A1.change_ring(F).transpose()*u)for u in H1.rows()]).transpose()
 right=matrix(F,31,9)
 for i in range(3):
  for j in range(3):
   right[:,3*i+j]=sum((action1[k,i]*action1[l,j]*Cup.column(3*k+l)for k in range(3)for l in range(3)),vector(F,31))
 assert H2*(A2.change_ring(F).transpose()*Cup-right)==0,g
 rows.append({'g':g,'C1':enc(A1),'C2':enc(A2),'reduced1':enc(p1*A1*i1),'reduced2':enc(p2*A2*i2),'old_augmented_comparison':comparison,'H1mod5_action':enc(action1)})
out={'schema':'Theory400OuterSmithCup-v1','all120actions':rows,'comparison_failures':failures,'mod5_H1basis':enc(H1),'mod5_H2basis':enc(H2),'mod5_cup31by9':enc(Cup),'mod5_cup_on12cycles':enc(paired),'cup_rank':paired.rank(),'all120cup_equivariance':True,'integral_guard':'Homotopies here compare augmentations of actual outer maps to the predecessor strict augmented model. They do not make the unaugmented quotient section strict.','automatic_promotions':0};(D/'outer-smith-cup-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True,default=int)+'\n').encode(),mtime=0));print('Smith comparisons',120-len(failures),'cup rank',paired.rank(),'failures',len(failures),flush=True)
