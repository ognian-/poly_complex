from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
src=Path('campaign-code/theory409/analytic/period-transport-output-v1.json');o=json.load(open(src));C6=matrix(ZZ,o['cycle_columns']);T=matrix(ZZ,o['deck_matrix']);I6=matrix(ZZ,json.load(open('campaign-code/theory410/analytic/curve-ribbon-output-v1.json'))['intersection_matrix'])
def mat(A):return [list(map(int,r))for r in A.rows()]
def make(n):
 C=matrix(ZZ,4*n,4*(n-1))
 for i in range(4):
  for k in range(n-1):C[n*i+k,(n-1)*i+k]=1;C[n*i+k+1,(n-1)*i+k]=-1
 J=matrix(QQ,4*(n-1))
 for v in range(5):
  order=[]
  for k in range(n):
   if v<4:order.append((n*v+k,1))
   if v>0:order.append((n*(v-1)+k,-1))
  AA=matrix(QQ,[sg*C[e]for e,sg in order]);jj=matrix(QQ,len(order),lambda a,b:QQ(1)/2 if a<b else(-QQ(1)/2 if a>b else 0));J+=AA.T*jj*AA
 J=matrix(ZZ,J);assert J.det()==1
 E=matrix(ZZ,4*n,24)
 for i in range(4):
  for k in range(6):E[n*i+k%n,6*i+k]=1
 Q=matrix(ZZ,C.solve_right(E*C6));X=matrix(ZZ,I6.inverse()*Q.T*J);d=6//n
 assert Q*X==d and X.T*I6*X==d*J
 assert X*Q==sum((T**(n*k)for k in range(d)),matrix(ZZ,20))
 assert Q.smith_form()[0].diagonal()==[1]*(4*(n-1))
 K=Q.right_kernel_matrix().T;Kcup=K.T*I6*K;ks=[int(abs(x))for x in Kcup.smith_form()[0].diagonal()]
 inv=(T**n-1).right_kernel_matrix().T
 assert inv.column_module()==X.column_module()
 return {'target_sheets':n,'map':'(t,v)->(t,v^%d)'%d,'degree':d,'target_genus':2*(n-1),'push_matrix':mat(Q),'transfer_matrix':mat(X),'target_intersection':mat(J),'kernel_basis_columns':mat(K),'kernel_intersection':mat(Kcup),'kernel_polarization_type':ks[::2],'push_surjective':True,'transfer_primitive':True,'transfer_equals_saturated_deck_invariants':True},Q,X,K
rows=[];data={}
for n in [2,3]:r,Q,X,K=make(n);rows.append(r);data[n]=(Q,X,K)
Q2,X2,K2=data[2];Q3,X3,K3=data[3];assert Q3*X2==0 and Q2*X3==0
# The true primitive-six lattice is the intersection of the two norm kernels.
R=Q2.stack(Q3).right_kernel_matrix().T;Rcup=R.T*I6*R
odd=K3;joined=X2.augment(R);coords=odd.solve_right(joined);assert all(x in ZZ for x in coords.list());coords=matrix(ZZ,coords)
assert abs(coords.det())==81
E2=(identity_matrix(QQ,20)+T**2+T**4)/3
# Both rational projection denominator and finite gluing have explicit actual-cycle witnesses.
w=next(odd.column(j)for j in range(odd.ncols())if any(x.denominator()>1 for x in E2*odd.column(j)))
assert 3*E2*w in X2.column_module()
# Wrong variance is demonstrably wrong for these named cycle bases.
wrong=Q2.T
assert Q2*wrong!=3 and wrong.T*I6*wrong!=3*matrix(ZZ,rows[0]['target_intersection'])
out={'schema':'Theory412ActualCurveQuotientPolarization-v1','status':'PASS','automatic_promotions':0,'receiver':'C6:v^6=product(t-j),j=0..4, original adjacent-sheet cycle and complex orientation','original_affine_identification':'t=x+2, so product_(j=0)^4(t-j)=x(x²-1)(x²-4), with v unchanged. Positive realtranslation preserves ordered branch labels, complexorientation and the actual adjacent-sheetbasis.','source_input':{'path':str(src),'bytes':src.stat().st_size,'sha256':hashlib.sha256(src.read_bytes()).hexdigest()},'quotients':rows,'primitive_six_basis_columns':mat(R),'primitive_six_intersection':mat(Rcup),'primitive_six_polarization_type':[int(abs(x))for x in Rcup.smith_form()[0].diagonal()][::2],'odd_join_smith':[int(x)for x in coords.smith_form()[0].diagonal()],'odd_join_index':int(abs(coords.det())),'cross_transfer_pairing_zero':X2.T*I6*X3==0,'rational_projector_denominator_witness':{'original20cycle':list(map(int,w)),'projected20cycle':list(map(str,E2*w))},'hostile_wrong_transpose_rejected':True,'proof':'Edge map e6(i,k) maps to en(i,k mod n); actual local root arguments give the same right/left alternating ribbon ordering. Transfer is the intersection adjoint I6^-1 Qtranspose In. Exact norm/trace identities and primitive-image equality identify the geometric pullback lattice. Kernel polarization is its literal restricted integral cup, not an unlabelled isogenous substitute.','remaining':'Geometric identification of the four Eomega image kernel with a particular isotropic genus2 3-torsion subgroup; descent/monodromy and original higher Work2/residue marking remain. Index81 gluing is separate from index9 elliptic image.'}
(D/'quotient-polarization-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS quotient polarization',[(r['degree'],r['kernel_polarization_type'])for r in rows],out['primitive_six_polarization_type'],flush=True)
