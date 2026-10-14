from sage.all import *
from pathlib import Path
from itertools import product, combinations
import json,gzip,sys
D=Path(__file__).parent
sys.path.insert(0,'apoly')
import theory348_integral as C

def read(p):
 with gzip.open(p,'rt') if str(p).endswith('.gz') else open(p) as f:return json.load(f)
def sparse(z):
 a=matrix(ZZ,*z['shape'])
 for i,j,v in z['entries']:a[i,j]=v
 return a
out={}
# New matrices as data only; reconstruct all adjoints and saturated kernels.
q=read('campaign-code/theory412/integral-history/quotient-polarization-v1.json')
I=matrix(ZZ,read('campaign-code/theory410/analytic/curve-ribbon-output-v1.json')['intersection_matrix'])
T=matrix(ZZ,read('campaign-code/theory409/analytic/period-transport-output-v1.json')['deck_matrix'])
qs=[]
for z in q['quotients']:
 Q=matrix(ZZ,z['push_matrix']);X=matrix(ZZ,z['transfer_matrix']);J=matrix(ZZ,z['target_intersection']);d=ZZ(z['degree']);n=ZZ(z['target_sheets']);K=Q.right_kernel_matrix().T
 assert Q*X==d and X.T*I*X==d*J and I*X==Q.T*J
 assert X*Q==sum((T**(n*j) for j in range(d)),matrix(ZZ,20))
 assert X.column_module()==(T**n-1).right_kernel_matrix().row_module()
 typ=[abs(v) for v in (K.T*I*K).elementary_divisors()][::2];assert typ==z['kernel_polarization_type']
 qs.append({'degree':int(d),'type':list(map(int,typ)),'push_primitive':Q.column_module()==ZZ**Q.nrows()})
A=matrix(ZZ,q['quotients'][0]['transfer_matrix']);B=matrix(ZZ,q['primitive_six_basis_columns']);odd=matrix(ZZ,q['quotients'][1]['kernel_basis_columns']);assert abs(odd.solve_right(A.augment(B)).det())==81
assert A.T*I*B==0
out['quotients']={'checks':qs,'primitive_six_type':list(map(int,[abs(v)for v in(B.T*I*B).elementary_divisors()][::2])),'odd_index':81}
p=read('campaign-code/theory412/analytic/eplus-betti-output-v1.json');M=matrix(ZZ,p['Betti_matrix']);F=matrix(ZZ,p['combined_Betti_matrix']);J2=matrix(ZZ,[[0,1],[-1,0]])
assert -M*I.inverse()*M.T==8*J2 and M*(T**3-1)==0
sf=list(F.elementary_divisors());assert sf==[1]*8+[6,6]
L=F.column_module().basis_matrix().T;JP=block_diagonal_matrix([J2]*5);typ=[abs(v)for v in(L.T*JP*L).elementary_divisors()][::2]
XE=matrix(ZZ,I.inverse()*M.T*J2);EO=matrix(ZZ,I.inverse()*F[2:,:].T*block_diagonal_matrix([J2]*4));le=XE.column_module();lf=EO.column_module().saturation();join=le+lf
assert le==le.saturation() and join.index_in(join.saturation())==4 and(T**3+1)*lf.basis_matrix().T==0
out['mixed']={'smith':list(map(int,sf)),'polarization':list(map(int,typ)),'join_index':4,'deck_plus_minus_checked':True}
# Exact relative identities from sparse data, independent HNF/rank checks.
z=read('campaign-code/theory412/integral-history/refined-global-inverse-v1.json');ds={int(k):sparse(v)for k,v in z['relative_boundary'].items()};hs={int(k):sparse(v)for k,v in z['lower_chain_homotopy'].items()};B=sparse(z['link_inclusion_B']);P=sparse(z['global_inverse_projection_P'])
assert P*B==1 and B*P+hs[2]*ds[3]==1 and ds[3]*B==0
for k in [0,1,2]:assert ds[k+1]*hs[k]+(hs[k-1]*ds[k] if k else 0)==1
assert B.column_module()==ds[3].right_kernel_matrix().row_module()
# Rebuild d independently from the literal relative cell basis.
bs=z['relative_cell_basis_by_degree']
for k in [1,2,3]:
 d=matrix(ZZ,len(bs[k-1]),len(bs[k]));ix={tuple(a):j for j,a in enumerate(bs[k-1])}
 for j,a in enumerate(bs[k]):
  for pos,axis in enumerate(i for i,v in enumerate(a)if v>=0):
   if a[axis] in [0,1]:aa=list(a);aa[axis]=-1;d[ix[tuple(aa)],j]=(-1)**pos*(1-2*a[axis])
 assert d==ds[k]
out['relative_inverse']={'rank':int(B.rank()),'primitive':B.column_module()==B.column_module().saturation(),'chain_homotopy_and_coordinate_boundaries':True,'point_set_inverse_claimed':False}
# New signed repair: independent kernel/image computation from literal sparse matrices.
signed=[]
for z in read('campaign-code/theory412/integral-history/signed-fourth-repair-v1.json.gz')['rows']:
 ds=list(map(sparse,z['maps']));vals=[]
 for j in range(3):
  K=ds[j].right_kernel_matrix().row_module();im=ds[j+1].column_module()if j<2 else ZZ**ds[j].ncols()*0
  if j<2:assert ds[j]*ds[j+1]==0;assert K==im
  else:assert K.rank()==0
  vals.append(int(K.rank()))
 bad=matrix(ZZ,ds[2]);nn=bad.ncols()
 for j in range(nn):bad[bad.nrows()-nn+j,j]*=-1
 assert ds[1]*bad!=0
 signed.append({'strand':z['internal_degree'],'all_H4_H5_H6_zero':True,'wrong_sign_rejected':True})
out['signed']=signed
# Actual graph quotient, testing minimizer rather than repeating its construction.
b1=matrix(ZZ,81,324);b2=matrix(ZZ,324,486);J=matrix(ZZ,4,324)
for j in range(324):
 for i,v in C.boundary(1,{j:1}).items():b1[i,j]=v
 v,axes=C.decode_cell(1,j);J[axes[0],j]=int(v[axes[0]]==2)
for j in range(486):
 for i,v in C.boundary(2,{j:1}).items():b2[i,j]=v
z=read('campaign-code/theory412/integral-history/metric-jacobian-v1.json');lift=matrix(QQ,z['actual_minimum_energy_cycle_lift']);W=diagonal_matrix(QQ,[1/(1+QQ(j%3)/5)**2 for j in range(324)]);G=lift.T*W*lift
assert b1*lift==0 and J*lift==1 and b2.T*W*lift==0 and G==matrix(QQ,z['compact_quotient_energy_metric'])
assert b2.rank()==240 and b1.rank()==80
out['metric']={'diagonal':list(map(str,G.diagonal())),'actual_boundary_orthogonality':True,'variational_not_literal_descent':True}
# AS3: solve the centralizer linearly rather than assume its advertised form.
R=matrix(QQ,[[1,-3],[1,-2]]);E=[]
for i in range(4):a=matrix(QQ,2,2);a[i//2,i%2]=1;E.append(vector(QQ,(a*R-R*a).list()))
Z=matrix(E).left_kernel_matrix();assert Z.nrows()==2
assert matrix([vector(QQ,identity_matrix(QQ,2).list()),vector(QQ,R.list())]).row_space()==Z.row_space()
S=PolynomialRing(QQ,['q','b0','b1']);qv,b0,b1=S.gens();a=(qv-1)/2*identity_matrix(S,2)+qv*R;b=b0*identity_matrix(S,2)+b1*R;conb=(b0-b1)*identity_matrix(S,2)-b1*R;U=block_matrix([[a,b],[3*conb,-identity_matrix(S,2)-a]]);H=block_diagonal_matrix([-3*J2,J2]);N=b0*b0-b0*b1+b1*b1
assert U**2+U+1==QQ(3)/4*(1-qv*qv+4*N)*identity_matrix(S,4);assert U.T*H==H*(-1-U)
assert {(i*i-i*j+j*j)%3 for i,j in product(range(3),repeat=2)}=={0,1}
for r in read('campaign-code/theory409/integral-history/as3-gluing-v1.json')['rows']:
 AA=matrix(GF(3),r['antiisometry_mod3']);assert AA.det()!=0
 # Since 2 is invertible mod3, every q residue suffices (not bounded integer search).
 for q0 in GF(3):
  a0=(q0-1)/GF(3)(2)*identity_matrix(GF(3),2)+q0*R.change_ring(GF(3));assert (((a0-1)*AA).is_zero())==(q0==0)
out['as3']={'centralizer_dimension':2,'all_six_gluing_congruences_checked':True,'norm_residues':[0,1],'required_norm_residue':2,'unrestricted_mod3_obstruction':True,'actual_curve_excluded':False}
print('PASS independent integral matrices',flush=True)
(D/'independent-integral-output-v1.json').write_text(json.dumps({'schema':'Theory412IndependentIntegralReview-v1','automatic_promotions':0,'status':'PASS','families':out},indent=2)+'\n')
