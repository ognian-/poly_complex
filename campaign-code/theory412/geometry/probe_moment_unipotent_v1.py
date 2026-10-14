from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent;N=matrix(ZZ,[[0,1],[0,0]]);rows=[]
for coeff in [[1,2,3,0,0],[2,4,6,0,0],[3,6,0,0,0]]:
 As=[identity_matrix(ZZ,2)+a*N for a in coeff]
 assert all(A*B==B*A for A in As for B in As);gg=gcd(coeff)
 # Rational ranks on actual full cellular Koszul complex.
 Ds=[]
 for j in range(6):
  src=list(combinations(range(5),j));tar=list(combinations(range(5),j+1));M=zero_matrix(ZZ,2*len(tar),2*len(src))
  for c,I in enumerate(src):
   for i in range(5):
    if i not in I:
     J=tuple(sorted(I+(i,)));block=(-1)**sum(k<i for k in I)*coeff[i]*N
     for a in range(2):
      for b in range(2):M[2*tar.index(J)+a,2*c+b]=block[a,b]
  Ds.append(M)
 for j in range(5):assert Ds[j+1]*Ds[j]==0
 bt=[]
 for j in range(6):bt.append(2*binomial(5,j)-(Ds[j].rank())-(Ds[j-1].rank()if j else 0))
 full=[int((bt[j]if j<6 else 0)+(bt[j-2]if 0<=j-2<6 else 0))for j in range(8)]
 assert sum(full)==64
 tors=[int((binomial(4,j-1)if 1<=j<=5 else 0)+(binomial(4,j-3)if 3<=j<=7 else 0))for j in range(8)]
 assert sum(tors)==32
 reduction=[]
 for p in [2,3,5]:
  ranks=[M.change_ring(GF(p)).rank()for M in Ds];bb=[int(2*binomial(5,j)-ranks[j]-(ranks[j-1]if j else 0))for j in range(6)]
  total=2*sum(bb);assert total==(128 if gg%p==0 else 64)
  reduction.append({'prime':p,'fiber_total':total,'derived_Tor_required':bool(gg%p==0)})
 rows.append({'holonomy_coefficients':coeff,'gcd':int(gg),'free_integral_Betti':full,'Zmodg_summands_by_degree':tors if gg>1 else [0]*8,'ordinary_cohomology_free_total':64,'torsion_summands':32 if gg>1 else 0,'modp_checks':reduction,'all_holonomy_eigenvalues':1})
# A genuine noncommuting pair is rejected as a pi1(T5) local system.
A=identity_matrix(ZZ,2)+N;B=matrix(ZZ,[[1,0],[1,1]]);assert A*B!=B*A
out={'schema':'Theory412SameMomentUnipotentIntegralLocalSystems-v1','actual_receiver':'L=T5 x S2 in the retained exact local cotangent comparison, with explicit rank2 integral flat local systems','rows':rows,'proof':'A primitive GL5Z change of circle generators sends the coefficient row to(g,0,0,0,0), since(I+aN)(I+bN)=I+(a+b)N. The one-circle complex is Z2 --gN--> Z2, with H0=Z,H1=Z plus Z/g. Tensor with four zero-circle factors and H*(S2).','new_guard':'All holonomy eigenvalues equal1 but the nilpotent extension halves rational cohomology from128 to64; scalar spectral data do not determine Floer/local-system cochains. Atp dividingg, derivedTor recovers128 generators from integral cohomology.','noncommuting_pair_rejected':True,'remaining':'Actual ambient bubbling and Novikov continuation, brane/orientation choices and six physical insertion maps; cellular local-system output is not the global Floer adapter.','automatic_promotions':0}
(D/'moment-unipotent-integral-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS same moment integral unipotent systems, torsion and derived specialization')
