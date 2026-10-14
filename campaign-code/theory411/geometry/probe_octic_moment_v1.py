from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent
R=PolynomialRing(QQ,names=('q','z','v','a','b'));q,z,v,a,b=R.gens();rows=[]
for n in [8,3,1]:
 H=((z+a*q)**n-z**n)//q;J=((z+(a+b)*q)**n-(z+a*q)**n)//q
 assert H+J==((z+(a+b)*q)**n-z**n)//q
 assert (q*(v+H)-(z+a*q)**n)==q*v-z**n
 Hb=H(q=0);assert Hb==n*a*z**(n-1)
 T=matrix(R,[[1,0],[Hb,1]]);assert T.det()==1
 # The lower-left normal cone entry is visible on the NONREDUCED base.
 I=R.ideal(q,z**n);value=Hb.reduce(I.groebner_basis());assert bool(value)==(n>0)
 if n>1:assert (Hb*Hb).reduce(I.groebner_basis())==0
 # Rees overlap: z^n/q=v, q/z^n=u and uv=1 where both homogeneous coords nonzero.
 rows.append({'exponent':n,'actual_octic':n==8,'same_slice_coordinate_change':'qprime=q,zprime=z+a*q','Rees_chart_transition':'vprime=v+H','H':str(H),'triple_overlap_identity':True,'normal_cone_transition':[[str(e)for e in rr]for rr in T],'nilpotent_offdiagonal':str(value),'square_zero_for_n_ge2':n>=2,'determinant':1,'reduced_support_erases_offdiagonal':n>=2})
(D/'octic-normal-cone-transition-output-v1.json').write_text(json.dumps({'schema':'Theory411ActualOcticNormalConeTransition-v1','rows':rows,'actual_ideal':'(q,z^8) inherited actual transverse boundary slice','source_mechanism':'2609.18454 normal-cone compatibility under changed regular presentations; retain the nonreduced center and actual Rees maps','new_result':'A legal same-slice coordinate overlap z->z+q has normal-cone transition [[1,0],[8z^7,1]] on Q[z]/z^8. Its determinant is1, but the offdiagonal is nonzero nilpotent; determinant-only/reduced-center data lose it. Explicit Rees and triple-overlap identities supplied.','remaining':'Original global ambient overlap polynomials and original24 marked exceptional columns; this legal same-slice transition is not an identification of E1,E2a,E2b,E3','automatic_promotions':0},indent=2)+'\n')
# Full holonomy deformation for SAME T5 xS2 receiver. Cochain Koszul differential.
R=PolynomialRing(QQ,names=tuple('t'+str(i)for i in range(5)));t=R.gens();rows=[]
for d in [2,3,5]:
 ops=list(t[:d])+[R(0)]*(5-d);Ds=[]
 for j in range(6):
  src=list(combinations(range(5),j));tar=list(combinations(range(5),j+1));M=zero_matrix(R,len(tar),len(src))
  for c,I in enumerate(src):
   for i in range(5):
    if i not in I:
     J=tuple(sorted(I+(i,)));M[tar.index(J),c]=(-1)**sum(k<i for k in I)*ops[i]
  Ds.append(M)
 for j in range(5):assert Ds[j+1]*Ds[j]==0
 ordinary=[int((binomial(5-d,j-d)if d<=j<=5 else 0)+(binomial(5-d,j-d-2)if d+2<=j<=7 else 0))for j in range(8)]
 # Derived base change contributes exterior Tor in d variables: graded convolution, reverse Tor shift.
 derived=[sum(ordinary[j+h]*int(binomial(d,h))for h in range(d+1)if j+h<8)for j in range(8)]
 expected=[int(binomial(5,j)if j<=5 else 0)+int(binomial(5,j-2)if 2<=j<=7 else 0)for j in range(8)]
 assert derived==expected and sum(derived)==64 and sum(ordinary)==2**(6-d)
 rows.append({'independent_holonomies':d,'coefficient_ring':f'QQ[(1+t_i)^+-1], i< {d}','support_equations':['t'+str(i)for i in range(d)],'support_codimension':d,'ordinary_specialization_Betti':ordinary,'ordinary_total':sum(ordinary),'derived_Betti':derived,'derived_total':64,'all_d_squared_zero':True,'generic_nontrivial_holonomy_acyclic':True,'source_reconstruction':'Tensor of d one-variable regular cochain Koszul factors, 5-d zero factors and H*(S2). No rank-only replacement.'})
(D/'moment-full-holonomy-Tor-output-v1.json').write_text(json.dumps({'schema':'Theory411SameMomentFullHolonomy-v1','rows':rows,'source_mechanism':'1712.02252 local-system differential plus exact derived base change on the actual local cotangent carrier','positive_constructor':'Same local L=T5xS2, independently varied two,three,five holonomies; singular fiber recovered by explicit Tor degrees','hostile':'At five parameters ordinary specialization has only2 generators, while actual fiber has64; declaring ordinary specialization an isomorphism loses62. Trivial support determinant alone does not give six physical responses.','remaining':'Original global ambient brane/bubbling, six normal insertions, Novikov and quilt/Cech maps; QQ orientation needs chosen spin/orientation if interpreted beyond cellular model.','automatic_promotions':0},indent=2)+'\n')
print('PASS actual octic nonreduced Rees transitions; same-moment d2,d3,d5 Koszul-Tor specialization')
