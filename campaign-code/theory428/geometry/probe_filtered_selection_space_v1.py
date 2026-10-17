from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;p=98;Q=Qp(3,prec=p,type='capped-rel');data=json.load(open('campaign-code/theory426/geometry/as3-precision98-output-v1.json'));Fs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['F']]);Vs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['V']]);Ts=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in json.load(open('campaign-code/theory426/geometry/as3-deck98-output-v1.json'))['T']]);targets=json.load(open('campaign-code/theory425/geometry/high-precision-FV-output-v1.json'))['rows'];old=json.load(open('campaign-code/theory426/geometry/crystalline-selection-output-v1.json'))['rows'];rows=[]
for target,N in [('A5',24),('J7',12)]:
 ti=0 if target=='A5' else 1;datum=targets[ti];prec=datum['precision'];Ft=matrix(Q,[[Q(ZZ(x)).add_bigoh(prec)for x in row]for row in datum['F']]);Vt=matrix(Q,[[Q(ZZ(x)).add_bigoh(prec)for x in row]for row in datum['V']]);d=Ft.nrows();U=identity_matrix(Q,6)
 if target=='A5':
  k=Q(-2).sqrt();k=k if ZZ(k.residue())==1 else-k;Tt=(-identity_matrix(Q,4)+(Ft+Vt)/k)/2
  Ps=matrix(Q,[v for i in [2,4,5]for v in[U.column(i),Ts*U.column(i)]]).T;Ut=identity_matrix(Q,4);Pt=matrix(Q,[v for i in[0,3]for v in[Ut.column(i),Tt*Ut.column(i)]]).T
  block=matrix(Q,4,6);block[0,0]=block[1,1]=block[2,2]=block[3,3]=1;X=Pt*block*Ps.inverse()
 else:X=identity_matrix(Q,6)
 R=PolynomialRing(ZZ,'x');K=Qq(ZZ(3)**N,prec=p,names='a',modulus=R(old[ti]['field_modulus']));a=K.gen();coeff=[];f=identity_matrix(Q,d);v=identity_matrix(Q,6)
 for i in range(N):coeff.append((3**(N-1-i)*f*X*v).change_ring(K));f=f*Ft;v=v*Vs
 columns=[]
 for j in range(N):
  c=a**j;Y=zero_matrix(K,d,6)
  for i in range(N):Y+=coeff[i]*c;c=c.frobenius()
  fil=Y[d//2:,:3];col=[]
  for x in fil.list():col.extend((list(x.polynomial())+[Q(0)]*N)[:N])
  columns.append(col)
 M=matrix(Q,columns).T;A=matrix(M);inds=list(range(M.nrows()));pivots=[]
 for j in range(N):
  opts=[(A[i,c].valuation(),i,c)for i in range(j,A.nrows())for c in range(j,N)if A[i,c]]
  if not opts:break
  val,i,c=min(opts);A.swap_rows(j,i);inds[j],inds[i]=inds[i],inds[j];A.swap_columns(j,c);pv=A[j,j];assert val<pv.precision_absolute();pivots.append(dict(valuation=int(val),absolute_precision=int(pv.precision_absolute()),original_row=inds[j]))
  for h in range(j+1,A.nrows()):
   f=A[h,j]/pv
   for c0 in range(j+1,N):A[h,c0]-=f*A[j,c0]
   A[h,j]=0
 rows.append(dict(target=target,normal_parameter_dimension=N,filtered_map_rank=len(pivots),rational_parameter_kernel_upper_bound=N-len(pivots),pivot_witnesses=pivots,source_Fil1=[0,1,2],target_Fil1=list(range(d//2)),coefficient_ring='Q3 in exact unramified power basis',input_matrices='Literal426 Fs,Vs,X and425 Ft,Vt; coefficients of c range over allQ3, not only selected normal elements.'))
 print(target,len(pivots),N,flush=True)
out=dict(schema='Theory428FilteredEntireNormalParameterFamily-v1',status='PASS-CERTIFIED-RANK',rows=rows,guard='Only the retained fixedX normal-coefficient averaging family and these proper Hodge lifts. All crystalline Hom spaces, differentX and different lifts remain open; no original95/solid map inferred.',automatic_promotions=0,root_adjudicated=False)
(D/'filtered-selection-space-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
