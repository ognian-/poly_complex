from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;spec=importlib.util.spec_from_file_location('svc','campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc);data=json.load(open('campaign-code/theory418/integral/as3-mod9-fv-v1.json'));print('source keys',list(data),flush=True)
Fs=matrix(Zmod(9),data['Fmod9']);Q=matrix(QQ,json.load(open('campaign-code/theory420/integral-history/as3-integral-cyclotomic-v1.json'))['cup_matrix'] if 'cup_matrix'in json.load(open('campaign-code/theory420/integral-history/as3-integral-cyclotomic-v1.json')) else data['cup']);Vs=Q.change_ring(Zmod(9)).inverse()*Fs.T*Q.change_ring(Zmod(9));t=svc.compute(5,2);Ft=matrix(Zmod(9),t['F']);Vt=matrix(Zmod(9),t['V']);columns=[]
for i in range(10):
 for j in range(6):
  X=zero_matrix(Zmod(9),10,6);X[i,j]=1;columns.append(list(Ft*X-X*Fs)+list(Vt*X-X*Vs))
# Matrix.list() explicit, not row iteration.
columns=[]
for i in range(10):
 for j in range(6):
  X=zero_matrix(Zmod(9),10,6);X[i,j]=1;columns.append((Ft*X-X*Fs).list()+(Vt*X-X*Vs).list())
C=matrix(ZZ,[[int(x)for x in v]for v in columns]).transpose();C3=C.change_ring(GF(3));K=C3.right_kernel_matrix();L=C3.left_kernel_matrix();ob=[]
for row in K:
 vv=vector(ZZ,list(map(int,row)));rr=C*vv;assert all(a%3==0 for a in rr);ob.append(L*vector(GF(3),[a//3 for a in rr]))
B=matrix(GF(3),ob).transpose();ker=B.right_kernel_matrix();out=dict(schema='Theory424OriginalC11TorsionHom-v1',status='PASS',actual_source='AS3 actual sixform F,V mod9',actual_target='C11 y²=x11−1 actual integral Cech F,V mod9',mod3_Hom_dimension=K.nrows(),obstruction_rank=B.rank(),liftable_mod3_dimension=ker.nrows(),mod3_basis=[list(map(int,r))for r in K],Bockstein_matrix=[list(map(int,r))for r in B],lifting_kernel=[list(map(int,r))for r in ker],F_source_mod9=[list(map(int,r))for r in Fs],V_source_mod9=[list(map(int,r))for r in Vs],F_target_mod9=t['F'],V_target_mod9=t['V'],guard='Finite coefficient3/9 Dieudonne Hom, no rationalFcompatible map and no fullintegrallift. Actual C11 slope obstruction remains. Original95/state/solid/Nygaard maps not supplied.',automatic_promotions=0)
(D/'C11-torsion-Hom-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS dimensions',K.nrows(),B.rank(),ker.nrows())
