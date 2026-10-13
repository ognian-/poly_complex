from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent;old=json.load(open('campaign-code/theory399/geometry/cm11-cech-gauge-v1.json'));T=matrix(QQ,[[QQ(x)for x in r]for r in old['cech_to_MW_matrix']]);D=diagonal_matrix(QQ,[1]*5+[2]*5);TD=T*D;J=matrix(QQ,old['cup_matrix']);Jold=-D.transpose()*J*D
N=48;L=0
while 3**L<30*(N+2):L+=1
bound=N+1-2*L;prec=20;assert bound-2>=prec
M=zero_matrix(QQ,10);terms=[]
for i in range(1,11):
 r=(3*i)%11; s=QQ(0);vals=[]
 for n in range(N):
  aa=3*i+11*n; mm=2*n+1
  v=QQ(3)**(n+1)*binomial(QQ(-1)/2,n)
  for j in range(1,mm+1):v*=QQ(2*aa-11*(2*j-1))/(11*(2*j-1))
  for j in range((aa-r)//11):v*=QQ(2*(r+11*j))/(2*(r+11*j)+11)
  s+=v;vals.append(str(v.valuation(3)))
 M[r-1,i-1]=s;terms.append({'input_weight':i,'output_weight':r,'term_valuations':vals})
Q=Qp(3,prec+5);F=TD.change_ring(Q).inverse()*M.change_ring(Q)*TD.change_ring(Q);V=3*F.inverse()
minval=lambda A:min(x.valuation() for x in A.list())
assert minval(F)>=0 and minval(V)>=0;assert minval(F.transpose()*Jold*F-3*Jold)>=prec
# Independent backend on same actual curve; only this new analytic series is being validated.
R=PolynomialRing(QQ,'x');x=R.gen();C=HyperellipticCurve(x**11-1);B=C.matrix_of_frobenius(3,prec=12);exact=M.change_ring(B.base_ring());val=minval(exact-B);assert val>=10
rows=[]
for j in range(10):rows.append([{'row':i,'residue_mod_3pow20':int(F[i,j].residue(20)),'valuation':int(F[i,j].valuation())}for i in range(10)if F[i,j]])
out={'schema':'Theory401OriginalCechAllPrecisionSeries-v1','actual_curve':'C11: y²=x11−1 over Z3','Frobenius_lift':'x↦x³; y↦y³(1+3x11/y4)^(1/2) on the weak completion with y inverted.','vertical_reduction':'[x^(a−1)dx/y^(2m+1)]=product(j=1..m,(2a−11(2j−1))/(11(2j−1)))*[x^(a−1)dx/y]','horizontal_reduction':'[x^(r+11h−1)dx/y]=product(j=0..h−1,2(r+11j)/(2(r+11j)+11))*[x^(r−1)dx/y]','series':'Sum over n>=0 of 3^(n+1) binomial(−1/2,n) times both products, a=3i+11n,m=2n+1,r=3i mod11.','term_valuation_lower_bound':'n+1−floor(log3(4n+1))−floor(log3(22n+60))','rigorous_tail_bound':{'cutoff':N,'upper_log_exponent':L,'MW_tail_divisible_by_3power':bound,'original_Cech_tail_divisible_by_3power':bound-2,'precision_reported':prec},'proof_of_uniform_tail':'Each numerator/denominator progression has step prime to3, so counts of multiples of3^j differ by at most1. The continuous lower envelope n+1−2log3(30(n+2)) increases for n>=0. Basis transport loses at most2 valuations.','original_literal_basis':'Theory396 eta_j=y/x^j; TD maps it to MW; original cup=−D^t J D. This is the same exact399 marking.','F_columns':rows,'F_integral_certified_at_reported_precision':True,'V_integral_certified_at_reported_precision':True,'cup_defect_valuation':str(minval(F.transpose()*Jold*F-3*Jold)),'independent_backend_agreement_valuation':str(val),'term_audit':terms,'all_precision_authority':'Written convergent formula for the actual crystalline Frobenius in the original marked basis, using the proper-crystalline/MW comparison. Integrality and exact cup compatibility also follow from the integral proper-crystalline origin and the unit-cup basis; finite residues alone do not prove those general facts.','remaining':['Original physical coefficient/state chain map','Full formal Lie/Cartier derived fibre with negative cohomology and boundary defects','Comparison with every completed singular Witt receiver'],'automatic_promotions':0}
(P/'cech-allprecision-series-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualFrobenius series tail',bound-2,'backend agreement',val)
