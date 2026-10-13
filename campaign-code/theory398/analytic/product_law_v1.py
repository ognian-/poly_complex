from pathlib import Path
import json,sys
from fractions import Fraction
from sage.all import QQ,RealIntervalField,matrix
sys.path.insert(0,str(Path('campaign-code/theory395/analytic').resolve()))
from law_tools_v1 import law,enc
D=Path(__file__).parent;R=RealIntervalField(190);rows=[]
for theta in [QQ(1)/2,QQ(3)/2]:
 cs=[theta/3,2*theta/3];ls=[law(c)for c in cs];G=matrix(R,2,2)
 for i in range(2):
  for j in range(2):
   L,k,sec=law(cs[i]+cs[j]);G[i,j]=theta**2*L*((k-ls[i][1])*(k-ls[j][1])+sec)
 assert G.det().lower()>0
 GG=G.tensor_product(G);assert GG.det().lower()>0
 rows.append({'theta':str(theta),'one_leg_Gram':[[enc(x)for x in row]for row in G.rows()],'one_leg_det':enc(G.det()),'independent_two_leg_Gram_det':enc(GG.det())})
# Exact finite cylinders for four disjoint uniform bit streams.
from itertools import product
for depth in [1,2,3]:
 hist={}
 for bits in product([0,1],repeat=4*depth):
  z=tuple(sum(bits[4*k+j]*2**(depth-1-k)for k in range(depth))for j in range(4));hist[z]=hist.get(z,0)+1
 assert len(hist)==2**(4*depth) and set(hist.values())=={1}
out={'schema':'Theory398IndependentThorinProductChart-v1','tests':[14,28,29,41,49],'actual_probability_receiver':'Retained external diffuse Rprime, conditional uniform after the actual initialized finite native prefix. Split binary digits into four disjoint arithmetic subsequences. Their cylinder laws are exact products; dyadic ambiguity is null and assigned consistently.','product_witness':'U0,U1,U2,U3 independent uniforms by cylinder factorization and pi-lambda. X=F_time5^-1(U0), Y=F_time5^-1(U1), E=−logU2,Eprime=−logU3 are the actual independent original-law pair and independent source exponentials. F inverse is the generalized quantile of the established Thorin law; this is a measurable construction, not a numerical or native quantile algorithm.','source_two_leg':'With these explicit independent inputs the source two-leg damping integrals factor and their Gram is G tensorG. Shared numerators instead give the actual earlier covariance and may not use this product rule.','joint_chart':'Xtheta=theta X, theta in[1/2,3/2], c_n=(n+1)^(-2/3), w_n²=(n+1)^(-3), h_n(theta,X)=w_n theta exp(-c_n theta X)(X-kappa(c_n theta)).','derivative_envelope':'For r<=4, |partial_theta^r h_n|<=C_r c_n^-1 w_n uniformly theta in[1/2,3/2], since sup_y y^j exp(-y)<=j! and |kappa^(j)(u)|<=j! M/u^(j+1), M=5/2. Squared derivative tails <=(3/2)C_r²(N+1)^(-2/3). Thus two independent legs admit dominated iterated integrals and parameter derivatives through4 on this actual chart.','changed_certified_Grams':rows,'hostiles':['Labels alone do not certify independence.','Undamped original mean stays infinite.','The measurable diffuse residual is not output of a finite native encoder.','Squared Laplace/Stein/Fisher objectives remain distinct even on this identified chart.'],'automatic_promotions':0,'native_composition':False}
(D/'product-law-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('two changed joint source Grams and4096bitcylinders')
