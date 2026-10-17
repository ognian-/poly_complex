from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();p=98;Q=Qp(3,prec=p,type='capped-rel');data=json.load(open('campaign-code/theory426/geometry/as3-precision98-output-v1.json'));Fs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['F']]);Vs=matrix(Q,[[Q(ZZ(x)).add_bigoh(p)for x in row]for row in data['V']]);targets=json.load(open('campaign-code/theory425/geometry/high-precision-FV-output-v1.json'))['rows'];old=json.load(open('campaign-code/theory426/geometry/crystalline-selection-output-v1.json'))['rows'];rows=[]
for ti,(target,N)in enumerate([('A5',24),('J7',12)]):
 datum=targets[ti];prec=datum['precision'];Ft=matrix(Q,[[Q(ZZ(x)).add_bigoh(prec)for x in row]for row in datum['F']]);d=Ft.nrows();R=PolynomialRing(ZZ,'x');K=Qq(ZZ(3)**N,prec=p,names='a',modulus=R(old[ti]['field_modulus']));a=K.gen();cd=old[ti]['selected'][0]['selected_normal_coefficient'];c=sum(K(ZZ(v))*a**j for j,v in enumerate(cd['coefficients'])).add_bigoh(cd['absolute_precision']);cc=[]
 for i in range(N):cc.append(c);c=c.frobenius()
 residues=matrix(GF(3),[[GF(3)(v.residue())for v in(list(c.polynomial())+[Q(0)]*N)[:N]]for c in cc]);assert residues.rank()==N
 fp=[identity_matrix(Q,d)];vp=[identity_matrix(Q,6)]
 for i in range(1,N):fp.append(fp[-1]*Ft);vp.append(vp[-1]*Vs)
 columns=[]
 for rr in range(d):
  for ss in range(6):
   Y=zero_matrix(K,d,6)
   for i in range(N):Y+=3**(N-1-i)*(fp[i].column(rr).column()*vp[i].row(ss).row()).change_ring(K)*cc[i]
   fil=Y[d//2:,:3];col=[]
   for v in fil.list():col.extend((list(v.polynomial())+[Q(0)]*N)[:N])
   columns.append(col)
 M=matrix(Q,columns).T;A=matrix(M);n=d*6;inds=list(range(M.nrows()));colinds=list(range(n));pivots=[]
 for j in range(n):
  opts=[(A[i,k].valuation(),i,k)for i in range(j,A.nrows())for k in range(j,n)if A[i,k]]
  if not opts:break
  val,i,k=min(opts);A.swap_rows(j,i);inds[j],inds[i]=inds[i],inds[j];A.swap_columns(j,k);colinds[j],colinds[k]=colinds[k],colinds[j];pv=A[j,j];assert val<pv.precision_absolute();pivots.append(dict(valuation=int(val),absolute_precision=int(pv.precision_absolute()),original_row=inds[j],original_column=colinds[j]))
  for h in range(j+1,A.nrows()):
   f=A[h,j]/pv
   for k0 in range(j+1,n):A[h,k0]-=f*A[j,k0]
   A[h,j]=0
 rows.append(dict(target=target,extension_degree=N,all_F_equivariant_Hom_dimension=n,certified_Hodge_constraint_rank=len(pivots),filtered_Hom_kernel_upper_bound=n-len(pivots),normal_coefficient_conjugate_rank=N,pivots=pivots,source_Fil1=[0,1,2],target_Fil1=list(range(d//2))))
 print(target,'allHomdim',n,'constraints',len(pivots),'seconds',time.time()-start,flush=True)
out=dict(schema='Theory429EntireCrystallineFilteredHom-v1',status='PASS-CERTIFIED-LOWER-RANK',rows=rows,spanning_proof='Fix one coefficient c with normal conjugates. For every rational matrixX use A(X)=sum3^(N−1−i)Ft^i X Vs^i sigma^i(c). Conjugate independence makesX↦A(X) injective. The semilinearoperatorT(Y)=Ft sigma(Y) Fs^-1 hasT^N1 by the exact scalarreturns, so Galoisdescent gives its invariantspaceQ3dimensiond*6. Hence the images of ALLmatrixunits are a basis of the full F-compatible Hom, not only a fixedX language.',guard='Specific actualsmooth lifts, chosen Hodgefiltrations, unramifiedextensionsN24/N12, characteristiczeroQ3. A fullrankconstraint matrix would exclude every filteredF-map onthese lifts; partialrank only boundsit. Other lifts/ramifiedextensions/derivedtorsion/finitePD/Nygaard/solid andoriginal95 maps remain distinct.',automatic_promotions=0,root_adjudicated=False)
(D/'full-filtered-hom-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
