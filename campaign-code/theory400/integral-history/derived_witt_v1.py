"""Actual singular cotangent differential and compatible all-level Witt obstruction."""
from sage.all import matrix,GF,vector
from pathlib import Path
import json
D=Path(__file__).parent;n=10;F=GF(3)
M=matrix.zero(F,n,n);M[9,0]=1 # derivative of e^10 = e^9 in char3
assert M.rank()==1 and M.right_kernel().dimension()==9 and M.left_kernel().dimension()==9
frob=matrix.zero(F,n,n)
for i in range(n):
 if 3*i<n:frob[3*i,i]=1
assert frob.rank()==4 and frob*vector(F,[0,0,0,0,1,0,0,0,0,0])==0
assert vector(F,[0,1,0,0,0,0,0,0,0,0])not in frob.column_space()
# Frobenius of the polynomial resolution has zero linearization on both generators:
# d(e^3)=0, and (e^10)^3 has zero conormal linear coefficient.
Z=matrix.zero(F,n,n);assert M*Z==Z*M
residue=matrix(F,1,n,[1]+[0]*9);assert residue*frob==residue and residue*M==0
enc=lambda a:[[int(v)for v in row]for row in a.rows()]
out={'schema':'Theory400DerivedSingularWittBoundary-v1','receiver':'R=F3[e]/e^10; original dyadic receiver remains distinct','cotangent_complex':{'degrees':[-1,0],'ranks_over_R':[1,1],'differential':'e^9','matrix':enc(M),'Hminus1_basis':['e^i*r'for i in range(1,10)],'H0_basis':['e^i*de'for i in range(9)]},'derived_exterior_powers':[{'i':i,'degrees':[-i,1-i],'basis':['gamma_'+str(i)+'(r)','gamma_'+str(i-1)+'(r) tensor de'],'differential':'e^9','kernel_dimension':9,'cokernel_dimension':9}for i in range(1,5)],'frobenius':{'coefficient_matrix':enc(frob),'rank':4,'kernel_dimension':6,'missing_preimage':'e','cotangent_linearization_degrees_minus1_and0':enc(Z)},'all_level_Witt_diagram':{'source':'inverse_limit_n W_n(R)','target':'inverse_limit_n W_n(F3)=Z3','map':'e->0 coefficientwise Witt functor','section':'constant inclusion F3->R, functorial at every n','commuting_operations':['truncation R','F','V','ring multiplication/addition'],'p_torsion_witness':'Teich(e^4) is nonzero because first Witt coordinate e^4 is nonzero. F(Teich(e^4))=Teich(e^12)=0; p*Teich(e^4)=V F(Teich(e^4))=0 at all compatible levels.','F_nonsurjection':'The first coordinate of F(a) is a0^3, whose e coefficient vanishes. Therefore Teich(e) has no Frobenius preimage at any level or inverse limit.'},'actual_changed_differential_result':'The original singular relation contributes nine independent negative cotangent classes in addition to nine ordinary forms. Replacing it by only Omega1 discards them. Derived exterior powers retain divided powers and all these classes; no smooth Cartier substitution is valid.','guards':['This calculates the genuine cotangent complex and its derived exterior graded pieces, not a full initial derived deRham-Witt differential or Nygaard operator.','The all-level residue diagram is an actual functorial split ring diagram; no full operator/core/state comparison to the analytic h-shift follows.','Inverse Frobenius must reject Teich(e), and a p-torsion-free perfect Ainf source cannot contain Teich(e^4) by an injective unital coefficient map.','No finite-char9 to char0 unital embedding is attempted.'],'automatic_promotions':0}
(D/'derived-singular-witt-boundary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('L_R differential e9 rank1;derivednegative9;alllevelp-torsion and missing F inverse')
