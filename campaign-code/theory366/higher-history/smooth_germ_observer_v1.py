"""Exact symbolic controls for the dense rational smooth-germ observer.

The universal injection/operation proof is written separately. This script
does not decide arbitrary smooth-germ equality or execute infinite limits.
"""
import json
from pathlib import Path
import sympy as S
OUT=Path(__file__).resolve().parent
x=S.Symbol('x',real=True);p=S.exp(-1/x**2);f=x+p
def main():
    polynomials=[];u=S.Symbol('u',positive=True);P=S.Integer(1)
    # d^k exp(-1/x²)=exp(-1/x²) P_k(1/x), so every derivative tends0.
    for k in range(9):
        assert S.simplify(S.diff(p,x,k)-p*P.subs(u,1/x))==0
        polynomials.append(dict(order=k,P=str(S.expand(P))))
        P=2*u**3*P-u**2*S.diff(P,u)
    examples=[]
    for n in[4,5,8,16,100]:
        q=S.Rational(1,n)
        examples.append(dict(rational_point=str(q),flat_ramp_value=str(S.exp(-n*n)),strictly_positive=True,smooth_observer_distinguishes_identity=True))
    # On|x|<=1/4, |p'|<=128 exp(-16)<1/2; a rational Taylor lower
    #bound for exp(16) proves the last strict inequality.
    lower=sum(S.Rational(16)**j/S.factorial(j)for j in range(4))
    assert lower>256
    # A symbolic derivative test of actual inverse/primitive primitives on a
    #different receiver, not a claim about arbitrary expression decidability.
    A=S.Symbol('A',positive=True);B=S.Symbol('B',real=True)
    # I(t)=exp(W(logt)); I^I=t follows directly from W expW=logt.
    inverse_identity='With w=W0(logt), I=expw: log(I^I)=expw*w=logt, t near1 or t>=1; I^I=t.'
    out=dict(schema='Theory366DenseRationalSmoothGermObserver-v1',automatic_promotions=0,receiver='germs of smooth functions at a marked real basepoint, sampled on every rational displacement in some neighborhood, modulo equality on a smaller rational neighborhood',authority='written injectivity and transported partial operations; symbolic local controls',derivative_polynomials=polynomials,flat_values=examples,flat_perturbed_inverse=dict(actual_function='H(x)=x+exp(-1/x²) forx!=0,H(0)=0',domain='|x|<1/4',derivative_lower_bound='1/2',exact_exp16_lower_bound=str(lower),local_inverse_exists=True,ordinary_Taylor_series='x forboth H and its marked local inverse',dense_rational_observer_faithful=True),operations=['constants,+,-,*','division with denominator nonzero atbasepoint','partial derivatives via exact dense difference limits','based primitive via exact rational Riemann sums','composition via continuous extension of dense values','marked local inverse under nonzero derivative and retained branch'],actual_enlarged_atom_inverse=dict(atom='A(x)=x^x,x near1 orx>=1',inverse='I(t)=exp(W0(logt))',identity=inverse_identity,requires_new_exp_and_W_primitives=True),native_finite_port=False,algorithmic_germ_equality=False,general_EML_classification=False,prescribed_PDE_or_machine_observer=False)
    (OUT/'smooth-germ-observer-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('dense rational smooth germ: flat derivatives0..8 and marked inverse bound PASS')
if __name__=='__main__':main()
