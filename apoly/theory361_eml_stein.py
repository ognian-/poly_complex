"""Algebraic EML primitive and an actual Schwartz pointwise Stein hostile."""
from fractions import Fraction as Q
from sage.all import QQ, PolynomialRing
from theory358_thorin import exp_negative

EML_INPUT='ActualAlgebraicEMLPairInput361'
EML_OUTPUT='ActualAlgebraicEMLPairConstruction361'
STEIN_INPUT='ActualSchwartzSteinPointInput361'
STEIN_OUTPUT='ActualSchwartzSteinPointConstruction361'


def eml_fixture():
    return dict(input_sort=EML_INPUT, automatic_promotions=0, a='1', b='1', c='0',
                carrier='R', primitive='M(x,y)=x-y; S(x,y)=f(x)-real_cubic_inverse(y)',
                inverse_branch='unique real branch',
                operation_set='rational arithmetic with fixed constants; finite composition; derivatives; noncritical algebraic inverse branches',
                extra_transcendental_primitive=False, unrestricted_limits=False,
                source_card_cast=False)


def rational(text):
    if type(text) is not str or len(text)>40:
        raise ValueError('literal bounded canonical rational')
    value=Q(text)
    if str(value)!=text or max(abs(value.numerator),value.denominator)>10**6:
        raise ValueError('bounded canonical rational')
    return value


def eml(packet):
    fixed=eml_fixture()
    if type(packet) is not dict or set(packet)!=set(fixed):
        raise ValueError('actual algebraic primitive fields required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0:
        raise ValueError('strict zero authority')
    for key in ('input_sort','carrier','primitive','inverse_branch','operation_set',
                'extra_transcendental_primitive','unrestricted_limits','source_card_cast'):
        if type(packet[key]) is not type(fixed[key]) or packet[key]!=fixed[key]:
            raise ValueError('actual operation/carrier guard: '+key)
    a,b,c=[QQ(rational(packet[key])) for key in ('a','b','c')]
    if a<=0 or b<=0:
        raise ValueError('genuinely nonlinear increasing cubic: a,b>0')
    ring=PolynomialRing(QQ,'t');t=ring.gen()
    inverse=t/b-a*t**3/b**4+3*a*a*t**5/b**7-12*a**3*t**7/b**10
    composition=a*inverse**3+b*inverse-t
    assert all(composition[i]==0 for i in range(8))
    identities=PolynomialRing(QQ,names=('x','y','z'));x,y,z=identities.gens()
    assert x-(y-z)==z-(y-x)
    return dict(accepted=True,input_sort=EML_INPUT,output_sort=EML_OUTPUT,
                automatic_promotions=0,coefficients=dict(a=str(a),b=str(b),c=str(c)),
                polynomial='a*x^3+b*x+c',derivative='3a*x^2+b>0 onR',
                inverse_polynomial='a*r^3+b*r+c-y=0, unique real branch',
                inverse_series_variable='t=y-c',
                inverse_series_through7=[str(inverse[i]) for i in range(8)],
                exact_composition_vanishes_through7=True,
                source_structural_identities_exact=True,
                genuinely_nonlinear=True, global_real_bijection=True,
                invariant='algebraic analytic germs overC(x); arbitrary fixed constants allowed',
                rational_division_hostile='x/x=1 onx!=0, stillalgebraic',
                zero_fixing_invariant_used_for_active_grammar=False,
                exp_log_generation_by_this_language=False,
                extra_exp_log_primitive_allowed=False,
                authority='exact algebraic identity/series; written analytic bijection and closure/transcendence proof',
                guards=['real cubic inverse branch retained',
                        'rational arithmetic/localcharts are included',
                        'finite primitive language; no hidden transcendental function or unrestricted limit'],
                residuals=['classification of genuinely generating primitive pairs',
                           'all original EML/carrier/complexbranch law obligations'],
                native_benchmark_output=False)


def stein_fixture():
    return dict(input_sort=STEIN_INPUT,automatic_promotions=0,
                dimension=1,atoms=1,alpha='1',direction='1',point='0',
                test='exp(-1/x^2-x^2) forx>0;0 forx<=0',
                test_class='Schwartz(R)',claimed_comparison='literal pointwise equality',
                source_card_cast=False)


def stein(packet):
    fixed=stein_fixture()
    if type(packet) is not dict or set(packet)!=set(fixed):
        raise ValueError('literal source pointwise hostile fields')
    for key in fixed:
        if type(packet[key]) is not type(fixed[key]) or packet[key]!=fixed[key]:
            raise ValueError('actual point/test/source domain required: '+key)
    positive_lower,_=exp_negative(Q(7))
    assert positive_lower>0
    return dict(accepted=True,input_sort=STEIN_INPUT,output_sort=STEIN_OUTPUT,
                automatic_promotions=0,actual_test=fixed['test'],test_is_Schwartz=True,
                point=0,all_derivatives_at0=0,Arras_value='0',
                GGC_value='-integral_0^infinity exp(-z-1/z^2-z^2)dz',
                GGC_value_interval=['-1',str(-positive_lower)],
                pointwise_operators_equal=False,
                proof_of_strict_negativity='on[1,2],z+z^-2+z^2<=7;integral>=exp(-7)>0',
                Stein_expectation_characterization_refuted=False,
                original_Gamma_clock_refuted=False,
                authority='exact outward strictlynegative bound; written Schwartz flatness and source specialization',
                guards=['actual printed pointwise proposition, d=n=alpha=s=1',
                        'Schwartz test includesrapiddecay, unlikeboundedflat test',
                        'corrected precomposition/Stein expectation identities remain separate'],
                residuals=['receiver-local common Stein testdomain and fullchart inverse'],
                native_benchmark_output=False)
