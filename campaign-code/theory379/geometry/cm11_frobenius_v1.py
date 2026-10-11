from sage.all import *
import pathlib,json
P=pathlib.Path(__file__).parent;K=CyclotomicField(11);z=K.gen();R=PolynomialRing(QQ,'T');T=R.gen();rows=[]
for p in (23,67):
 Rf=PolynomialRing(GF(p),'x');x=Rf.gen();C=HyperellipticCurve(x**11-1);f=R(C.frobenius_polynomial());roots=f.change_ring(K).roots(multiplicities=False)
 assert f.is_irreducible() and len(roots)==10
 F=GF(p); gen=F.multiplicative_generator(); logs={gen**j:j for j in range(p-1)}
 jacobi=[sum(z**((k*logs[t])%11)*kronecker(int(1-t),p) for t in F if t!=0) for k in range(1,11)]
 RK=PolynomialRing(K,'T');Tk=RK.gen();assert prod(Tk-v for v in jacobi)==RK(f)
 pi=roots[0]; ratios=[]
 for a in range(1,11):
  sig=K.hom([z**a],K);rho=sig(pi)/pi
  ratios.append(dict(a=a,root_of_unity=(rho**22==1),is_one=(rho==1)))
 assert [r['a'] for r in ratios if r['root_of_unity']]==[1]
 assert pi*pi.conjugate()==p
 # Exact p-adic valuations at all completely split primes.
 primes=K.primes_above(p); vals=[int(pi.valuation(pr)) for pr in primes]
 assert sorted(vals)==[0]*5+[1]*5
 rows.append(dict(p=p,frobenius_polynomial=str(f),coefficients_ascending=[int(c) for c in f.list()],irreducible=True,split_in_Q_zeta11=True,jacobi_sum_product_matches=True,chosen_root_power_basis=[str(c) for c in pi.list()],weil_product_p=True,valuation_multiset=sorted(vals),conjugate_root_of_unity_tests=ratios,all_power_fields='Q(pi^r)=Q(zeta11), every positive r',geometric_endomorphism_algebra='Q(zeta11), using ordinary Honda-Tate and finite-extension endomorphism descent'))
(P/'cm11-frobenius-fatness-v1.json').write_text(json.dumps(dict(schema='Theory379CM11FrobeniusFatness-v1',rows=rows,computer_algebra='Sage HyperellipticCurve.frobenius_polynomial; exact number field factorization',source_imports=['Weil Frobenius theorem','ordinary Honda-Tate commutativity','all geometric endomorphisms descend to a finite field extension','good-reduction injectivity on geometric endomorphism algebras'],automatic_promotions=0),indent=2)+'\n')
print('PASS two full Frobenius polynomials, irreducibility, splitting, all 20 roots-of-unity tests and ordinary valuations')
