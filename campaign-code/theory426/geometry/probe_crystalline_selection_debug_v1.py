from sage.all import *
from pathlib import Path
import json,itertools,time
D=Path(__file__).parent;start=time.time();p=98;Q=Qp(3,prec=p,type='capped-rel');data=json.load(open(D/'as3-precision98-output-v1.json'));Fs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['F']]);Vs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['V']]);Ts=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in json.load(open(D/'as3-deck98-output-v1.json'))['T']]);targets=json.load(open('campaign-code/theory425/geometry/high-precision-FV-output-v1.json'))['rows'];rows=[]
def finite(x):
 return dict(coefficients=[str(ZZ(c.lift()))for c in x.polynomial().list()],absolute_precision=int(x.precision_absolute()),valuation=int(x.valuation())if x else None)
def smith(M):
 A=matrix(M);vals=[]
 for j in range(min(A.nrows(),A.ncols())):
  options=[(A[i,k].valuation(),i,k)for i in range(j,A.nrows())for k in range(j,A.ncols())if A[i,k]]
  if not options:break
  val,i,k=min(options);A.swap_rows(j,i);A.swap_columns(j,k);pivot=A[j,j];assert val<pivot.precision_absolute();vals.append(int(val))
  for i in range(j+1,A.nrows()):
   c=A[i,j]/pivot
   for k in range(j+1,A.ncols()):A[i,k]-=c*A[j,k]
   A[i,j]=0
 return vals
for target,N in [('A5',24),('J7',12)]:
 datum=targets[0 if target=='A5' else 1];prec=datum['precision'];Ft=matrix(Q,[[Q(ZZ(x)).add_bigoh(prec)for x in row]for row in datum['F']]);Vt=matrix(Q,[[Q(ZZ(x)).add_bigoh(prec)for x in row]for row in datum['V']]);d=Ft.nrows();U=identity_matrix(Q,6)
 if target=='A5':
  k=Q(-2).sqrt();k=k if ZZ(k.residue())==1 else -k;Tt=(-identity_matrix(Q,4)+(Ft+Vt)/k)/2
  Ps=matrix(Q,[v for i in [2,4,5]for v in [U.column(i),Ts*U.column(i)]]).T;Ut=identity_matrix(Q,4);Pt=matrix(Q,[v for i in [0,3]for v in [Ut.column(i),Tt*Ut.column(i)]]).T
  assert Ps.det().valuation()==0 and Pt.det().valuation()==0
  block=matrix(Q,4,6);block[0,0]=block[1,1]=block[2,2]=block[3,3]=1;X=Pt*block*Ps.inverse();assert Tt*X==X*Ts
  ncoeff=ZZ(123459507382)
 else:X=identity_matrix(Q,6);ncoeff=None
 kk=GF(ZZ(3)**N,'b');b=kk.gen()
 if ncoeff is None:
  for n in range(1,100):
   ncoeff=ZZ((n*123456789101+n*n*2718281)%(3**N));cc=sum((kk(c)*b**i for i,c in enumerate(ncoeff.digits(3))),kk(0));normal=matrix(GF(3),[list((cc**(3**j))._vector_())for j in range(N)]).rank()==N
   if normal:break
 else:cc=sum((kk(c)*b**i for i,c in enumerate(ncoeff.digits(3))),kk(0));normal=matrix(GF(3),[list((cc**(3**j))._vector_())for j in range(N)]).rank()==N
 assert normal
 K=Qq(ZZ(3)**N,prec=p,names='a',modulus=kk.modulus().change_ring(ZZ));a=K.gen();c=K.teichmuller(sum((K(ZZ(z))*a**i for i,z in enumerate(ncoeff.digits(3))),K(0)))
 # Exact original normal c0, then one changed congruent normal input c0+3.
 coeff=[];f=identity_matrix(Q,d);v=identity_matrix(Q,6)
 for i in range(N):coeff.append((3**(N-1-i)*f*X*v).change_ring(K));f=f*Ft;v=v*Vs
 chosen=[]
 for perturb in [0,3]:
  ci=c+perturb;Y=sum((coeff[i]*ci.frobenius(i)for i in range(N)),zero_matrix(K,d,6));FY=Y.apply_map(lambda z:z.frobenius());defect=Ft.change_ring(K)*FY-Y*Fs.change_ring(K);print('defect',target,[str(z.valuation()) for z in defect.list()],flush=True);print('returns',min(z.valuation()for z in (Fs**N-3**(N//2)*identity_matrix(Q,6)).list()),min(z.valuation()for z in (Ft**N-3**(N//2)*identity_matrix(Q,d)).list()),'Frob-return', (ci.frobenius(N)-ci).valuation(),flush=True);assert not any(defect.list())
  vdefect=Vt.change_ring(K)*Y-Y.apply_map(lambda z:z.frobenius())*Vs.change_ring(K);assert not any(vdefect.list())
  vals=smith(Y);assert len(vals)==d
  if target=='A5':assert Tt.change_ring(K)*Y==Y*Ts.change_ring(K)
  chosen.append(dict(c_perturbation=perturb,selected_normal_coefficient=finite(ci),matrix=[[finite(x)for x in row]for row in Y],Smith_valuations=vals,cokernel_length=sum(vals),actual_rank=d,F_compatibility=True,V_compatibility=True,O_compatibility=target=='A5',minimum_defect_precision=min(int(z.precision_absolute())for z in defect.list()),rational_kernel_rank=6-d,saturated_kernel=True))
  print(target,perturb,vals,time.time()-start,flush=True)
 # c=0 is a rank-loss hostile, despite fullrank X.
 assert sum((coeff[i]*K(0)for i in range(N)),zero_matrix(K,d,6))==0
 rows.append(dict(target=target,extension_degree=N,field_modulus=str(kk.modulus()),normal_residue_integer=str(ncoeff),source_precision=98,target_precision=prec,selected=chosen,zero_coefficient_rank_loss=True,X=[[str(ZZ(x.lift()))for x in row]for row in X]))
out=dict(schema='Theory426ActualCrystallineNormalSelection-v1',status='PASS',rows=rows,proof='Use the literal AS3 F,V and actual deck, actual A5/J7 target operators, and the retained O-bases for A5. The normal coefficient residue is checked to have a full conjugate basis. The exact Teichmuller coefficient defines the original averaging formula, whose finite evaluation and changed c0+3 both have all maximal pivots nonzero below their certified precision. Valuation Gaussian elimination uses only integral unimodular row/column operations over the unramified DVR; recorded pivot valuations therefore determine the actual Smith invariants and finite cokernel length. Kernel of a map to a free module is saturated. Exact F/V identities follow from the inherited scalar-return formula; congruence checks validate the implementation.',guard='Actual finite-precision certificates for exact crystalline maps over named unramified extensions. No algebraic correspondence, Hodge-filtered lift, polarized similitude or original95/Work2 map is supplied. The supplied A5 cyclotomic action remains selfadjoint and the inherited polarization obstruction remains.',seconds=time.time()-start,automatic_promotions=0,root_adjudicated=False)
(D/'crystalline-selection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
