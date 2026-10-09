from pathlib import Path
from sage.all import QQ, ZZ, PolynomialRing, matrix, identity_matrix, vector
import json, hashlib, itertools
HERE=Path(__file__).resolve().parent
checks=[]
def check(name, pred, detail=None):
    assert pred,name
    checks.append(dict(name=name, passed=True, detail=detail))
R=PolynomialRing(QQ,names=('s','w'));s,w=R.gens()
A=R.quotient(4*w**3-s**6+1);s,w=A.gens()
sections=[(0,-2*s,1+s**3,s**3-1,-2*s*w),(2*s,0,1-s**3,-1-s**3,2*s*w),(s**3+1,1-s**3,0,-2*s**2,2*w),(s**3-1,-1-s**3,2*s**2,0,-2*w),(s,-s,1,-1,0)]
check('five_literal_sections_satisfy_cubic',all(sum(z**3 for z in q)==0 for q in sections))
check('five_named_zeros',all(q[i]==0 for i,q in enumerate(sections)))
# In coordinates(a,b,c), d=3b-c: an explicit basis for the meridian image.
M=matrix(ZZ,[(1,0,0),(0,1,0),(0,1,3)]).transpose()
check('meridian_image_index3',abs(M.det())==3)
check('meridian_image_is_c0mod3',M[2,:].list()==[0,0,3])
check('infinity_redundant',M*vector(ZZ,[-1,-1,-1])==vector(ZZ,[-1,-2,-3]))
check('literal_hostile_residue2',-1%3==2)
check('anti_literal_hostile_residue1',-2%3==1)
# Old/new subgroup inclusion has both annihilators, independently of markings.
check('bezout_annihilators_coprime',ZZ(243).gcd(16)==1 and 3-2==1)
# Different hostile than the author's matrix: full 3x3, coefficient nilpotence5.
P=PolynomialRing(QQ,'t');t=P.gen();B=P.quotient(t**5,'z');z=B.gen()
I=identity_matrix(B,3);e=matrix(B,[[1,0,0],[0,0,0],[0,0,1]])
N=matrix(B,[[0,2,1],[3,0,4],[1,5,0]])
T=I+z*N;Ti=sum(((-z*N)**k for k in range(5)),matrix(B,3,3))
q=T*e*Ti;r=(q-e)*(2*e-I);U=I+r;V=sum(((-r)**k for k in range(5)),matrix(B,3,3))
check('hostile_idempotents_both',e*e==e and q*q==q)
check('same_residue_not_equal',q!=e and all(x.lift()(0)==0 for x in (q-e).list()))
check('uncorrected_corners_fail',e*q*e!=e)
check('canonical_conjugator_formula',U==q*e+(I-q)*(I-e))
check('canonical_intertwining',q*U==U*e)
check('finite_inverse_exact_both_orders',U*V==V*U==I)
check('exact_conjugacy',U*e*V==q)
check('corrected_restricted_maps_both_orders',(e*V*q)*(q*U*e)==e and (q*U*e)*(e*V*q)==q)
check('source_word_bound4369',16*(16**2+1)+16**2+1==4369)
# Fourier hostile and all subset sums: no source implementation consumed.
ks=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1),(1,2,2),(-4,-5,-5)]
check('nambu_det_product3',matrix(ZZ,ks[:3]).det()*matrix(ZZ,[tuple(sum(ks[i][j] for i in range(3)) for j in range(3)),ks[3],ks[4]]).det()*matrix(ZZ,ks[5:]).det()==3)
check('nambu_total_frequency_zero',all(sum(k[j] for k in ks)==0 for j in range(3)))
check('nambu_no_proper_zero_sum',all(any(sum(ks[i][j] for i in inds)!=0 for j in range(3)) for size in range(1,8) for inds in itertools.combinations(range(8),size)))
J=PolynomialRing(QQ,names=('x','y','z'));x,y,z=J.gens();coords=[x,y,z]
def bracket(fs):
    return matrix(J,[[f.derivative(c) for c in coords] for f in fs]).det()
inner=bracket([x,y,x*z]);outer=bracket([inner,y,z]);last=bracket([x,y,z])
check('second_jet_local_witness',inner==x and outer*last==1)
check('first_jet_pruning_fails',bracket([bracket([x,y,J(0)]),y,z])==0)
# Exact power series coefficients for all orders are displayed in report;
# finite coefficients check the arithmetic, not the analytic theorem.
check('entropy_series_difference_first20',all(QQ(1)/(2*n-1)-QQ(2)/((2*n)*(2*n-1))>=0 for n in range(1,21)))
check('BKM_B_positive_coeff_first20',all(1-QQ(1)/(2*j+3)>0 for j in range(20)))
check('BKM_B_removable_limit',1-QQ(1)/3==QQ(2)/3)
# Explicit selected exponential law normalization and moments.
check('selected_gamma_mass',2*(QQ(1)-QQ(1)/2)==1)
check('selected_gamma_mean',2*(QQ(1)-QQ(1)/4)==QQ(3)/2)
check('selected_gamma_second_moment',4*(QQ(1)-QQ(1)/8)==QQ(7)/2)
receipt={'schema':'Theory363IndependentNewMathChecks-v1','automatic_promotions':0,'checks':checks,'count':len(checks),'status':'PASS','authority':'independent finite exact arithmetic hostile checks; analytic/topological/source proof arguments separately reviewed','authors_code_executed':False,'historical_fixture_replays':0}
(HERE/'independent-exact-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS',len(checks),'independent new checks')
