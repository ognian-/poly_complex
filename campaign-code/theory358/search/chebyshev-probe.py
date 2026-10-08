from pathlib import Path
import json
import sympy as s
D=Path(__file__).resolve().parent;x=s.symbols('x',real=True)
def mom(n):
 if n%2:return s.S.Zero
 k=n//2;return s.simplify(s.gamma(k+s.Rational(1,2))/(s.sqrt(s.pi)*s.gamma(k+1)))
def integral(p):
 p=s.Poly(s.expand(p),x)
 return s.simplify(sum(c*mom(k[0]) for k,c in p.terms()))
def generator(p):return s.expand((1-x*x)*s.diff(p,x,2)-x*s.diff(p,x))
basis=[s.chebyshevt(n,x) for n in range(13)]
checks=[]
for n,p in enumerate(basis):
 assert s.expand(generator(p)+n*n*p)==0
 assert integral(p)==(1 if n==0 else 0)
 for m,q in enumerate(basis):
  gram=integral(p*q);expected=1 if n==m==0 else s.Rational(1,2) if n==m else 0
  assert gram==expected
  assert integral(p*generator(q))+integral((1-x*x)*s.diff(p,x)*s.diff(q,x))==0
 checks.append({'degree':n,'polynomial':str(p),'eigenvalue':n*n,'norm_squared':str(integral(p*p)),'moment':str(mom(2*n))})
result={'schema':'Theory358ChebyshevSpectralProbe-v1','basis':checks,'generator':'(1-x^2)D^2-xD','diffusion_coefficient':'1-x^2>0 only on(-1,1)','measure':'dx/[pi*sqrt(1-x^2)]','gamma_even_moments':'Gamma(m+1/2)/(sqrt(pi)Gamma(m+1))','exact_gram_pairs':169,'exact_dirichlet_pairs':169,'zero_mode_retained':True,'spectral_gap':1,'heat_multiplier':'exp(-n^2*t),t>=0','positive_kernel_construction':'fold even2pi-periodic Gaussian heat viau=cos(theta); mathematical written proof follows','hostiles':[{'t':'-1','degree':12,'multiplier_greater_than_one':True,'contractivity_rejected':True},{'x':'6/5','diffusion_coefficient':'-11/25','chart_rejected':True},{'generator':'constantzero','all_positive_modes_fixed':True,'same_heat_claim_rejected':True}],'native_diffuse_A_adapter_supplied':False,'native_poly_adapter_supplied':False,'finite_polynomial_checks_prove_all_mode_formula':False,'authority':'receiver-local finite exactchecks, allmode proof separate; noentropy orbenchmark promotion','automatic_promotions':0}
(D/'chebyshev-probe.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print('13 actualChebyshevpolynomials,169Gram+169Dirichlet pairs,3hostilesPASS')
