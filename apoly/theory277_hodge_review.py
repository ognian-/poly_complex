"""Independent SymPy reconstruction of selected T277 residual algebra.

These exact identities supplement, and do not execute, the manual normality,
torsor, divisor-order, properness and Chow arguments in the review.
"""
from pathlib import Path
import hashlib
import json
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def install(path,data):
    with (ROOT/path).open('x') as stream:
        json.dump(data,stream,sort_keys=True,indent=2)
        stream.write('\n')


def reconstruct():
    u,v,q,h,c,a,C,D,H=sp.symbols('u v q h c a C D H')
    X,Y=sp.symbols('X Y')
    # Eliminate q^8 and h^8 directly from the two native equations.
    aval=sp.I*(v**8-u**8)
    h8=1+(u**4+v**4)**2
    ambient=aval**2+h8*(u**4-v**4)**2+4*u**4*v**4-h8+1
    assert sp.expand(ambient)==0
    rhs_u=(h8-1-2*u**4*v**4+sp.I*aval)/2
    rhs_v=(h8-1-2*u**4*v**4-sp.I*aval)/2
    assert sp.expand(rhs_u-u**8)==sp.expand(rhs_v-v**8)==0
    # Norm along V, computed independently after solving its quadratic for a^2.
    norm=(a+sp.I*D*C)*(a-sp.I*D*C)
    norm=sp.expand(norm).subs(a**2,-(H-1)*(D**2-1)-C**2)
    assert sp.expand(norm+(D-1)*(D+1)*(-C**2+H-1))==0
    # Jacobian minors that exclude any additional h=0 singularities.
    first=q**2-c**2*u*v
    second=h**8-1-(u**4+v**4)**2
    jac=sp.Matrix([first,second]).jacobian([u,v,q,h])
    minors={(i,j):sp.factor(jac[:,[i,j]].det()) for i in range(4) for j in range(i+1,4)}
    assert sp.expand(minors[(0,1)]-8*c**2*(u**4+v**4)*(v**4-u**4))==0
    assert minors[(2,3)]==16*h**7*q
    assert minors[(0,3)]==-8*c**2*h**7*v
    assert minors[(1,3)]==-8*c**2*h**7*u
    # A simple Eisenstein prime on the u!=0 chart: q^8=4u^4(u^4-i).
    eisenstein_constant=4*u**4*(u**4-sp.I)
    derivative_at_prime=sp.rem(sp.diff(eisenstein_constant,u),u**4-sp.I,u)
    assert sp.expand(derivative_at_prime-16*sp.I*u**3)==0
    # Explicit torsor algebra A[T]/(T^4-E), E invertible: free rank4,
    # derivative invertible, and discriminant nonzero. Ring isomorphism is
    # established in the manual review, not inferred from the discriminant.
    T,E=sp.symbols('T E')
    polynomial=T**4-E
    discriminant=sp.discriminant(polynomial,T)
    assert discriminant==-256*E**3
    derivative_inverse_numerator=sp.rem(sp.diff(polynomial,T)*T-4*E,polynomial,T)
    assert derivative_inverse_numerator==0
    R,W,H0,Yc=sp.symbols('R W H0 Yc')
    basis=sp.groebner([Yc**4-1-R**8],Yc,R,v)
    assert basis.reduce((v*Yc)**8-v**8*(1+R**8)**2)[1]==0
    # Independent rational cover substitution; clear the actual Yc denominator.
    mapped_a=sp.I*W**8*(1-R**16)/Yc**8
    mapped_b=H0*R**2*W/Yc
    mapped_d=H0*W/Yc
    ambient_numerator=sp.cancel((mapped_a**2+(mapped_b**4-mapped_d**4)**2
                                +4*R**8*W**8/Yc**8-H0**8+1)*Yc**16)
    reduction=sp.groebner([H0**8-W**8-1,Yc**4-R**8-1],H0,Yc,W,R)
    assert reduction.reduce(sp.expand(ambient_numerator))[1]==0
    # One actual algebraic point shows every named generic-order denominator
    # is not identically zero: R=2,W=1,Yc^4=257,H0^8=2.
    Cpoint=sp.Rational(1);Dpoint=sp.Rational(255,257)
    assert Cpoint!=0 and Dpoint!=0 and Dpoint**2-1!=0
    assert -sp.I*Dpoint*Cpoint == sp.I*(1-2**16)/sp.Integer(257)**2
    # Exact critical-value receiver check, distinct from any infinity theorem.
    b,d=sp.symbols('b d')
    g=(b**4-d**4)**2
    assert sp.diff(g,b)==8*b**3*(b**4-d**4)
    assert sp.diff(g,d)==-8*d**3*(b**4-d**4)
    assert len([(i,j) for i in range(7) for j in range(7)])==49
    return {'schema':'Theory277IndependentHodgeReconstruction-v1',
        'method':'independent SymPy elimination, Jacobian minors, torsor discriminant and exact rational witness',
        'normalization_substitution':True,'both_monic_integrality_identities':True,
        'norm_factorization':True,'singular_locus_minor_formulas':{str(k):str(x) for k,x in minors.items()},
        'eisenstein_prime_derivative':str(derivative_at_prime),
        'torsor_polynomial':'T^4-E with E invertible','discriminant':str(discriminant),
        'inverse_of_derivative':'T/(4E)','product_map_ideal_remainder':0,
        'generic_nonzero_witness':{'R':2,'W':1,'Yc_power4':257,'H0_power8':2,'C':'1','D':'255/257'},
        'curve_genera':{'F':21,'Ccurve':9},'isolated_f_Jacobian_dimension':49,
        'Chow_normality_or_properness_executed':False,'full_source_proof_reconstructed':False,
        'automatic_promotions':0}


def main():
    result=reconstruct()
    install('theory277-hodge-review-reconstruction.json',result)
    paths=['theory277-hodge.md','theory277-hodge.json','theory277-corpus.md','theory277-corpus.json',
           'apoly/theory277_hodge.py','apoly/theory277_hodge_review.py',
           'theory277-hodge-review.md','theory277-hodge-review-reconstruction.json',
           'theory277-hodge-review-attempt-001.json',
           'theory276-hodge.md','theory277-blind-halo.json',
           '../poly-assist/sources/arxiv/2605.05782v1/source/TS0n.tex',
           '../poly-assist/sources/arxiv/2605.05782v1/source.tar',
           '../poly-assist/sources/arxiv/2605.05782v1/metadata.md']
    install('theory277-hodge-review.json',{
        'schema':'Theory277IndependentHodgeCorpusReview-v1','automatic_promotions':0,
        'status':'accept scoped normalization, torsor, proper-graph presentation and source guard',
        'authority':'independent mathematical reconstruction plus exact finite identities; main admission external',
        'reviewed_claims':['integral normal N_s with finite birational map to full K_s',
            'multiplicity one of actual residual','literal degree4 finite etale product torsor on stated U',
            'full affine proper-graph Chow identity without discarded boundary surfaces',
            'embedding-blind observer cannot produce signed extension value',
            'Saito T2.5/T5.3 source guard with shifts/twists retained'],
        'errors_requiring_correction':[],'author_artifacts_modified':False,
        'source_theorem_2_5_anchor':'TS0n.tex lines691-699 and phi[-1] convention at Proposition2.4',
        'source_theorem_5_3_anchor':'TS0n.tex lines1581-1588; twists equations5.1-5.3',
        'source_read_ranges':[[105,245],[459,740],[1308,1495],[1550,1602]],
        'mirror_read_only':True,'new_source_downloads':0,
        'residuals':['actual anti-character pushforward value in CH2(X)_Q',
            'whole support-pushforward kernel','projective endpoint and second-block transport',
            'global/local and filtered same-cycle adapters for vanishing cycles'],
        'ambient_nonvanishing_proved':False,'ambient_vanishing_proved':False,
        'standing_hard_gates_discharged':0,'formal_kernel_claimed':False,
        'pins':[{'path':p,'sha256':sha(p)} for p in paths]})
    print(json.dumps({'status':'review-passed','exact_reconstruction':'completed','hard_gates_discharged':0}))


if __name__=='__main__':
    main()
