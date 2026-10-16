from sage.all import *
from pathlib import Path
import json,importlib.util,time
D=Path(__file__).parent;start=time.time();base=json.load(open('campaign-code/theory424/geometry/C11-torsion-Hom-output-v2.json'));Z=Zmod(9)
Fs=matrix(Z,base['F_source_mod9']);Vs=matrix(Z,base['V_source_mod9']);Ft=matrix(Z,base['F_target_mod9']);Vt=matrix(Z,base['V_target_mod9']);rows=[]
for sg in [1,-1]:
 cols=[]
 for i in range(10):
  for j in range(6):
   X=zero_matrix(Z,10,6);X[i,j]=1;cols.append((sg*Ft*X-X*Fs).list()+(sg*Vt*X-X*Vs).list())
 C=matrix(ZZ,[[int(x)for x in c]for c in cols]).T;C3=C.change_ring(GF(3));K=C3.right_kernel_matrix();L=C3.left_kernel_matrix();Bcols=[]
 for row in K:
  rr=C*vector(ZZ,list(map(int,row)));assert all(x%3==0 for x in rr);Bcols.append(L*vector(GF(3),[x//3 for x in rr]))
 B=matrix(GF(3),Bcols).T;null=B.right_nullity();assert null==0
 # Every mod9 solution is3 times a mod3 kernel since reduction has zero image.
 rows.append(dict(sigma_eigensign=sg,mod3_Hom_dimension=K.nrows(),Bockstein_rank=B.rank(),liftable_mod3_dimension=null,Hom_mod9_order_exponent=int(K.nrows()),Hom_mod9_exponent=3,mod3_basis=[list(map(int,r))for r in K],Bockstein=[list(map(int,r))for r in B]))
R=PolynomialRing(GF(3),'i');i=R.gen();F9=GF(9,'i',modulus=i*i+1);i=F9.gen();assert i**3==-i and i**3!=i
out=dict(schema='Theory425C11UnramifiedQuadraticHom-v1',status='PASS',coefficient_ring='W2(F9)=(Z/9)[i]/(i^2+1)',sigma='i -> -i; coefficients in Z/9 fixed',rows=rows,Hom_mod9_cardinality=str(3**sum(r['Hom_mod9_order_exponent']for r in rows)),nonzero_mod3_lifts=0,proof='Write X=A+iB. Frobenius compatibility Ft sigma(X)=X Fs and Verschiebung compatibility Vt sigma^-1(X)=X Vs split into the displayed+ and− coefficient systems because sigma^-1=sigma. Each Bockstein is injective; reduction of every mod9 Hom is zero. Its exact kernel is3 times the corresponding mod3 kernel.',source_guard_correction='2609.34819 Proposition deRham polynomial rings calls the untwisted Cartier formula K-linear. OverF9 the constant i maps to i^3=-i, so it is Frobenius-semilinear. The scalar Frobenius is retained in this actual crystalline extension calculation.',hostile_frobenius_fixed_i_rejected=True,remaining='Higher coefficient extensions and torsion lengths, genuine derived or non-F-compatible comparison, original filtered/PD/Nygaard/solid/state and95 maps remain. No rational map follows.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'C11-unramified2-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS dimensions',[(r['mod3_Hom_dimension'],r['Bockstein_rank'])for r in rows],flush=True)
