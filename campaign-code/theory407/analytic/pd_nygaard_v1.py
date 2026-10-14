"""Actual root quotient PD normal forms and divided Frobenius coefficients."""
from fractions import Fraction as Q
from math import factorial,comb
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
def vp(n):
    v=0
    while n and n%3==0:n//=3;v+=1
    return v
def digits(n):
    a=[]
    while n:a.append(n%3);n//=3
    return a or [0]
def dp(n):
    ds=digits(n);c=1
    for d in ds:c=c*pow(factorial(d),-1,3)%3
    return c,tuple(ds)
def mul(a,b):
    c,x=a;d,y=b;n=max(len(x),len(y));z=tuple((x[i]if i<len(x)else 0)+(y[i]if i<len(y)else 0)for i in range(n))
    if max(z,default=0)>=3:return 0,()
    while len(z)>1 and z[-1]==0:z=z[:-1]
    return c*d%3,z
rows=[]
for n in [1,2,3,4,5,8,9,10,26,27,31,81]:
    u=factorial(3*n)//(3**n*factorial(n));assert vp(u)==0
    rows.append({'n':n,'v3_factorial_ratio':vp(factorial(3*n)//factorial(n)),'unit_mod243':u%243,'phi_n_gamma_n_coefficient':str(u),'gamma_n_digits':list(dp(n)[1]),'gamma_n_unit_mod3':dp(n)[0]})
checks=0
for m in range(64):
    for n in range(64):
        left=mul(dp(m),dp(n));c=comb(m+n,m)%3;r=dp(m+n)
        right=(c*r[0]%3,r[1])if c else(0,())
        assert left==right,(m,n,left,right);checks+=1
# Conjugate embedding A -> D multiplies the rational root exponent by3.
roots=[]
for h in [0,1,2,3]:
    q=Q(29,3**(h+1));assert q<10 and 3*q<30
    roots.append({'h':h,'A_exponent':str(q),'D_conjugate_exponent':str(3*q),'nonzero_in_D':True,'Hodge_composite':'Frobenius on A, not the identity'})
source=Path('../poly-assist/sources/arxiv/1802.03261v2/source/bms2.tex')
out={'schema':'Theory407ActualRootPDNygaard-v1','automatic_promotions':0,'multiplication_checks':checks,'divided_Frobenius_checks':rows,'root_checks':roots,
 'actual_presentation':'P=F3[x^(1/3^infinity)], A=P/(x^10); x^(1/3^h)=e_h. P is perfect and x^10 is a nonzero divisor. This is the actual root colimit, not a replacement coefficient ring.',
 'PD_mod3_normal_form':'D=P[t1,t2,...]/(x^30,t1^3,t2^3,...), ti=gamma_(3^i)(x^10), t0=x^10. For n=sum n_i3^i, gamma_n(x^10)=product ti^n_i/(n_i!). Each polynomial involves finitely many ti; a filtration completion must be declared separately.',
 'conjugate_and_Hodge':'Conjugate Fil0 copy A -> D sends x^q to x^(3q). Hodge augmentation D -> A sends ti to0 and P to P/(x^10). Their composite is Frobenius. The linear-looking quotient section x^q->x^q fails because x^10 is nonzero in D.',
 'mixed_PD_formula':'In the3-adically completed PD envelope of W(P)->A put z=[x^10]. phi(gamma_n(z))=((3n)!/n!)gamma_(3n)(z)=3^n u_n gamma_(3n)(z), u_n=(3n)!/(3^n n!). Legendre gives v3(u_n)=0. Hence gamma_n(z) is in Nygaard N>=n and phi_n sends it to u_n gamma_(3n)(z). This constructs explicit divided maps on these PD generators; it does not list every element of each Nygaard stage.',
 'source_comparison_authority':'Source-dependent regular-perfect-presentation crystalline/derived-de-Rham comparison, using BMS2 Proposition Acrysmodp and Theorem structure_Acrys. The displayed algebra, units and maps are independently reconstructed; the full imported comparison theorem is not newly proved here.',
 'source':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'lines':[2120,2265]},
 'ordinary_Witt_guard':'W(A) retains its nonzero3-torsion[e0^4] and derived-reduction H1. The PD crystalline ring is a different receiver; its source-guaranteed3-torsion-freeness cannot repair division in W(A).',
 'original_comparison_obstruction':'No actual original Galois generators or K_n differential are attached to the root-tower input. The present sign x->-x fixes x^10 and every ti and commutes with Frobenius. Full Galois equivariance and solid completed tensor remain registered producer obligations.',
 'completion_guard':'3-adic, Hodge/divided-power and Nygaard completions are distinct. No equality of these completions is inferred from finite normal forms.', 'native_composable':False}
(D/'pd-nygaard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',checks,'PD products,12 divided-Frobenius units, actual root embedding')
