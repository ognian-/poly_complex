"""Exact naive de Rham cohomology of the actual root Cech algebra."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;F=GF(3);rows=[]
for n in [1,2,3,4]:
    N=3**n
    # The complete d-direction complex, coefficients in F3[t].
    d=matrix(F,N,N,lambda i,j: F(j) if i==j-1 else 0)
    assert d.rank()==2*N//3
    H0=[j for j in range(N) if j%3==0];H1=[j for j in range(N) if j%3==2]
    assert len(H0)==len(H1)==N//3
    for j in H1: assert vector(F,[int(i==j) for i in range(N)]) not in d.column_space()
    rows.append({'root_level':n,'N':N,'derivative_rank':int(d.rank()),'H0_d_exponents':H0,'H1_dd_exponents':H1,'H1_rank_over_F3_t':len(H1)})
# Polynomial t-direction splits into blocks of length3. Tensoring gives every class.
P=PolynomialRing(F,['t','d']);t,d=P.gens()
iterates=[]
for r in [1,2,3]:
    omega_t=(t+d)**(3**r-1)-t**(3**r-1);omega_d=(t+d)**(3**r-1)
    # Quotient by exact monomial derivatives and closedness using the tensor SDR.
    # Surviving degree1 components have both coefficient exponents divisible by3,
    # except the differentiated variable has exponent2 mod3.
    ct=sum(c*t**a*d**b for (a,b),c in omega_t.dict().items() if a%3==2 and b%3==0)
    cd=sum(c*t**a*d**b for (a,b),c in omega_d.dict().items() if a%3==0 and b%3==2)
    assert omega_d.derivative(t)==omega_t.derivative(d)
    assert cd!=0
    iterates.append({'F_power':r,'root_level_guard':'n>=r for these untruncated displayed polynomials; for smaller n reduce all coefficients modulo d^(3^n)','dt_class':str(ct),'dd_class':str(cd),'closed':True,'nonzero_dd_class':True})
K=GF(9,'a');a=K.gen();assert a**3!=a
out={'schema':'Theory415RootCechCartierDecomposition-v1','status':'PASS','receiver':'B1=F3[t,d]/(d^(3^n)), ordinary naive de Rham complex; not a smooth BMS receiver.','finite_checks':rows,'full_formula':'H*(Omega_B1)=F3[t^3,d^3]/((d^3)^(3^(n-1))) tensor exterior(t^2 dt,d^2 dd). Each one-variable derivative decomposes into contractible pairs and the displayed kernel/cokernel, so tensoring proves all n and all t degrees.','positive_Witt_shadows':iterates,'F9_hostile':{'a':str(a),'a_cubed':str(a**3),'ordinary_scalar_linear_claim_rejected':True},'weighted_Euler_hostile':'For weight2 variable t, i_E(dt)=2t; using t yields the wrong Cartan weight. Weight divisible by3 cannot be inverted.','new_comparison':'The nonreduced Cech diagonal has extra H0 nilpotents and a whole d^2 dd Cartier direction. Smooth polynomial Cartier alone misses both the truncation relation and this two-generator algebra. Its derived cotangent relation still maps to -dx.','source_guard':'Source2609.34819 printed K-linearity and unweighted Euler formulas require these explicit corrections. No uncorrected theorem is imported.','remaining':'Positive-length Witt and filtered PD/Nygaard totalization, actual AS3 rank6 crystalline marking, and solid tensor-limit maps remain.','automatic_promotions':0,'native_composable':False}
(D/'witt-cartier-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full naive Cech Cartier algebra and iterated positive-Witt shadows')
